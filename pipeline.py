from __future__ import annotations

import logging
import time
from pathlib import Path

import numpy as np

from lltai.audio.io import coerce
from lltai.config import Settings, get_settings
from lltai.errors import TTSError
from lltai.llm.base import SpeechTranslator, Translator
from lltai.llm.checks import missing_numbers
from lltai.stt.base import STTProvider
from lltai.tts.base import TTSProvider
from lltai.types import (
    AudioInput,
    AudioOutput,
    Lang,
    Timings,
    Transcript,
    Translation,
    TranslationResult,
    other_lang,
)

log = logging.getLogger("lltai")


def _ms(t0: float) -> int:
    return int((time.perf_counter() - t0) * 1000)


class TranslationPipeline:
    def __init__(
        self,
        settings: Settings | None = None,
        stt: STTProvider | None = None,
        translator: Translator | None = None,
        tts: TTSProvider | None = None,
        tts_fallback: TTSProvider | None = None,
    ):
        self.settings = settings or get_settings()
        if stt is None:
            from lltai.stt.faster_whisper import FasterWhisperSTT

            stt = FasterWhisperSTT(self.settings)
        if translator is None:
            from lltai.llm.gemini import GeminiTranslator

            retrievers = None
            if self.settings.use_dataset:
                from lltai.dataset import dataset_retrievers
                from lltai.dataset.corpus import FILES

                data_dir = Path(self.settings.dataset_dir)
                if all((data_dir / name).is_file() for name in FILES.values()):
                    retrievers = dataset_retrievers(data_dir)
                else:
                    log.warning(
                        "dataset not found in %s; translations will not be dataset-grounded "
                        "(set LLTAI_DATASET_DIR or run scripts/generate_dataset.py)", data_dir,
                    )
            translator = GeminiTranslator(self.settings, retrievers=retrievers)
        if tts is None:
            from lltai.tts.edge import EdgeTTS
            from lltai.tts.gtts import GTTS

            if self.settings.tts_provider == "gtts":
                tts, tts_fallback = GTTS(self.settings), None
            else:
                tts, tts_fallback = EdgeTTS(self.settings), tts_fallback or GTTS(self.settings)
        self.stt = stt
        self.translator = translator
        self.tts = tts
        self.tts_fallback = tts_fallback

    def warmup(self) -> None:
        w = getattr(self.stt, "warmup", None)
        if w:
            w()
        for retriever in getattr(self.translator, "retrievers", {}).values():
            try:
                retriever.examples("warmup", k=1)  # builds the dataset index
            except Exception as e:  # dataset problems must never block the pipeline (same as grounding)
                log.warning("dataset index unavailable: %s", e)

    def transcribe(self, audio: AudioInput | str | bytes | np.ndarray, language: Lang | None = None) -> Transcript:
        return self.stt.transcribe(coerce(audio), language)

    def translate(self, text: str, source_lang: Lang, target_lang: Lang) -> Translation:
        return self.translator.translate(text, source_lang, target_lang)

    def synthesize(self, text: str, lang: Lang) -> AudioOutput:
        try:
            return self.tts.synthesize(text, lang)
        except TTSError as e:
            if self.tts_fallback is None:
                raise
            log.warning("tts %s failed (%s); falling back to %s", self.tts.name, e.message, self.tts_fallback.name)
            return self.tts_fallback.synthesize(text, lang)

    def translate_audio(
        self,
        audio: AudioInput | str | bytes | np.ndarray,
        source_lang: Lang | None = None,
        target_lang: Lang | None = None,
        with_audio: bool = True,
        speech_input: str | None = None,
    ) -> TranslationResult:
        """Speech -> translation. `speech_input` (default: settings.speech_input) chooses what the model gets:

        - "text":       Whisper transcript only (classic cascade)
        - "audio":      the audio only; Gemini transcribes and translates in one call
        - "text+audio": Whisper transcript and the audio; Gemini corrects the transcript, then translates
        Translators without `translate_speech` always use "text".
        """
        mode = speech_input or self.settings.speech_input
        if mode != "text" and not isinstance(self.translator, SpeechTranslator):
            mode = "text"
        t_all = time.perf_counter()
        clip = coerce(audio)

        transcript = None
        stt_ms = 0
        if mode in ("text", "text+audio"):
            t0 = time.perf_counter()
            transcript = self.stt.transcribe(clip, source_lang)
            stt_ms = _ms(t0)
        if mode == "text":
            result = self._finish(transcript.text, transcript.lang, target_lang, with_audio, t_all, stt_ms)
            result.transcript = transcript
            return result

        src = transcript.lang if transcript else source_lang
        t0 = time.perf_counter()
        translation = self.translator.translate_speech(clip, transcript.text if transcript else None, src, target_lang)
        llm_ms = _ms(t0)
        if transcript and translation.heard_text:
            # heard_text and the translation come from the same model call, so the translator's own
            # number check cannot catch a number the model changed while "correcting" the transcript.
            # Only Whisper -> heard is checked: Whisper may spell numbers as words where Gemini uses digits.
            changed = missing_numbers(transcript.text, translation.heard_text)
            if changed:
                translation.needs_review = True
                note = f"stt/heard number mismatch: {', '.join(changed)}"
                translation.notes = f"{translation.notes} {note}".strip()
        heard = translation.heard_text or (transcript.text if transcript else "")
        result = self._finish(heard, translation.source_lang, translation.target_lang, with_audio, t_all, stt_ms,
                              translation=translation, llm_ms=llm_ms)
        result.transcript = transcript
        return result

    def translate_text(
        self,
        text: str,
        source_lang: Lang | None = None,
        target_lang: Lang | None = None,
        with_audio: bool = True,
    ) -> TranslationResult:
        from lltai.llm.checks import script_ratio

        if source_lang is None:
            source_lang = "ar" if script_ratio(text, "ar") >= 0.5 else "en"
        return self._finish(text, source_lang, target_lang, with_audio, time.perf_counter(), 0)

    def _finish(
        self,
        text: str,
        source_lang: Lang,
        target_lang: Lang | None,
        with_audio: bool,
        t_all: float,
        stt_ms: int,
        translation: Translation | None = None,
        llm_ms: int = 0,
    ) -> TranslationResult:
        target_lang = target_lang or other_lang(source_lang)
        warnings: list[str] = []

        if translation is None:
            t0 = time.perf_counter()
            translation = self.translate(text, source_lang, target_lang)
            llm_ms = _ms(t0)

        audio = None
        tts_ms = 0
        if with_audio:
            t0 = time.perf_counter()
            try:
                audio = self.synthesize(translation.text, target_lang)
            except TTSError as e:
                warnings.append(f"tts: {e.message}")
            tts_ms = _ms(t0)

        timings = Timings(stt_ms=stt_ms, llm_ms=llm_ms, tts_ms=tts_ms, total_ms=_ms(t_all))
        log.info(
            "translate %s->%s stt=%dms llm=%dms tts=%dms total=%dms examples=%d review=%s",
            source_lang, target_lang, stt_ms, llm_ms, tts_ms, timings.total_ms, translation.examples_used,
            translation.needs_review,
        )
        return TranslationResult(
            recognized_text=text,
            translated_text=translation.text,
            source_lang=source_lang,
            target_lang=target_lang,
            translation=translation,
            timings=timings,
            audio=audio,
            warnings=warnings,
        )
