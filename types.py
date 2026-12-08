from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Literal

import numpy as np

Lang = Literal["en", "ar"]
LANG_NAMES = {"en": "English", "ar": "Arabic"}


def other_lang(lang: Lang) -> Lang:
    return "ar" if lang == "en" else "en"


@dataclass
class AudioInput:
    samples: np.ndarray
    sample_rate: int = 16000

    @property
    def duration_s(self) -> float:
        return len(self.samples) / self.sample_rate

    @classmethod
    def from_file(cls, path: str) -> AudioInput:
        from lltai.audio.io import load_file

        return load_file(path)

    @classmethod
    def from_bytes(cls, data: bytes) -> AudioInput:
        from lltai.audio.io import load_bytes

        return load_bytes(data)


@dataclass
class Segment:
    start: float
    end: float
    text: str


@dataclass
class Transcript:
    text: str
    lang: Lang
    confidence: float
    no_speech_prob: float
    segments: list[Segment] = field(default_factory=list)


@dataclass
class Translation:
    text: str
    source_lang: Lang
    target_lang: Lang
    preserved_entities: list[str]
    needs_review: bool
    notes: str
    model: str
    heard_text: str = ""  # speech path: what the model heard in the audio (corrected transcript)
    examples_used: int = 0  # dataset examples injected into the prompt


@dataclass
class Turn:
    """One utterance of a live conversation and its translation (context for the next translations)."""

    source_lang: Lang
    text: str
    translation: str


@dataclass
class AudioOutput:
    data: bytes
    format: Literal["mp3", "wav"]
    sample_rate: int | None
    duration_s: float
    voice: str


@dataclass
class Timings:
    stt_ms: int = 0
    llm_ms: int = 0
    tts_ms: int = 0
    total_ms: int = 0


@dataclass
class TranslationResult:
    recognized_text: str
    translated_text: str
    source_lang: Lang
    target_lang: Lang
    translation: Translation
    timings: Timings
    audio: AudioOutput | None = None
    transcript: Transcript | None = None
    warnings: list[str] = field(default_factory=list)

    def to_dict(self, include_audio: bool = False) -> dict:
        d = asdict(self)
        if d["audio"] is not None and not include_audio:
            d["audio"]["data"] = f"<{len(self.audio.data)} bytes>"
        return d
