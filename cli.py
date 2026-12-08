from __future__ import annotations

import argparse
import asyncio
import json
import logging
import sys

from lltai.config import Settings, get_settings
from lltai.errors import LLTAIError
from lltai.live import (
    AudioChunk,
    FinalTranscript,
    LiveEvent,
    LiveSession,
    PartialTranscript,
    SessionError,
    TranslationDelta,
    TranslationDone,
)
from lltai.pipeline import TranslationPipeline


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="lltai")
    sub = p.add_subparsers(dest="cmd", required=True)

    t = sub.add_parser("translate", help="translate one audio file or text")
    src = t.add_mutually_exclusive_group(required=True)
    src.add_argument("--audio")
    src.add_argument("--text")
    t.add_argument("--source", choices=["en", "ar"])
    t.add_argument("--target", choices=["en", "ar"])
    t.add_argument("--out")
    t.add_argument("--no-audio", action="store_true")
    t.add_argument("--json", action="store_true")
    t.add_argument(
        "--speech-input",
        choices=["text", "audio", "text+audio"],
        help="what Gemini receives for --audio (default: LLTAI_SPEECH_INPUT)",
    )
    t.add_argument("--no-dataset", action="store_true", help="do not ground the translation in the project dataset")
    t.add_argument("-v", "--verbose", action="store_true")

    live = sub.add_parser("live", help="live microphone translation (or a file fed as if it were a microphone)")
    live.add_argument(
        "--mode",
        choices=["auto", "en", "ar"],
        default="auto",
        help="language of the speech: auto-detect per utterance (default) or fixed",
    )
    live.add_argument("--wav", help="feed this audio file instead of the microphone")
    live.add_argument("--realtime", action="store_true", help="with --wav: feed at real-time speed")
    live.add_argument("--device", help="microphone device index or name (default: LLTAI_MIC_DEVICE / system default)")
    live.add_argument("--list-devices", action="store_true", help="list microphones and exit")
    live.add_argument("--no-play", action="store_true", help="do not play the translated audio")
    live.add_argument("--no-dataset", action="store_true", help="do not ground the translation in the project dataset")
    live.add_argument("--offline", action="store_true", help="translate with the dataset memory instead of Gemini")
    live.add_argument("-v", "--verbose", action="store_true")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO, format="%(levelname)s %(name)s: %(message)s"
    )
    if not args.verbose:
        logging.getLogger("faster_whisper").setLevel(logging.WARNING)
        logging.getLogger("httpx").setLevel(logging.WARNING)
    settings = get_settings()
    if args.no_dataset:
        settings = settings.model_copy(update={"use_dataset": False})
    try:
        if args.cmd == "live":
            return _cmd_live(args, settings)
        return _cmd_translate(args, settings)
    except LLTAIError as e:
        print(f"error [{e.stage}]: {e.message}", file=sys.stderr)
        return 1


def _cmd_translate(args: argparse.Namespace, settings: Settings) -> int:
    pipe = TranslationPipeline(settings)
    if args.audio:
        res = pipe.translate_audio(
            args.audio, args.source, args.target, with_audio=not args.no_audio, speech_input=args.speech_input
        )
    else:
        res = pipe.translate_text(args.text, args.source, args.target, with_audio=not args.no_audio)

    if res.audio and args.out:
        with open(args.out, "wb") as f:
            f.write(res.audio.data)

    if args.json:
        print(json.dumps(res.to_dict(), ensure_ascii=False, indent=2))
        return 0
    if res.transcript and res.transcript.text != res.recognized_text:
        print(f"[stt] {res.transcript.text}")
    print(f"[{res.source_lang}] {res.recognized_text}")
    print(f"[{res.target_lang}] {res.translated_text}")
    if res.translation.needs_review:
        print(f"needs review: {res.translation.notes}")
    for w in res.warnings:
        print(f"warning: {w}")
    if res.audio:
        print(
            f"audio: {res.audio.format} {res.audio.duration_s:.1f}s voice={res.audio.voice}"
            + (f" -> {args.out}" if args.out else "")
        )
    t = res.timings
    print(
        f"timings: stt={t.stt_ms}ms llm={t.llm_ms}ms tts={t.tts_ms}ms total={t.total_ms}ms"
        f" dataset_examples={res.translation.examples_used}"
    )
    return 0


def _cmd_live(args: argparse.Namespace, settings: Settings) -> int:
    from lltai.audio.mic import list_devices

    if args.list_devices:
        for d in list_devices():
            print(f"{d['index']:>3}  {d['name']}  ({d['channels']} ch, {d['default_samplerate']:.0f} Hz)")
        return 0
    sys.stdout.reconfigure(line_buffering=True)  # events appear as they happen, also when piped
    translator = None
    if args.offline:
        from lltai.dataset import TranslationMemory, dataset_retrievers

        translator = TranslationMemory(dataset_retrievers(settings.dataset_dir))
    pipe = TranslationPipeline(settings, translator=translator)
    pipe.warmup()
    try:
        asyncio.run(_run_live(args, settings, pipe))
    except KeyboardInterrupt:
        pass
    return 0


async def _run_live(args: argparse.Namespace, settings: Settings, pipe: TranslationPipeline) -> None:
    source = None
    if not args.wav:
        from lltai.audio.mic import MicrophoneSource

        device = args.device if args.device is not None else settings.mic_device
        source = MicrophoneSource(int(device) if str(device).isdigit() else device)
    player = None
    if not args.no_play:
        from lltai.audio.player import AudioPlayer

        player = AudioPlayer()

    try:
        async with LiveSession(pipe, mode=args.mode, source=source) as session:
            if args.wav:
                feeder = asyncio.create_task(session.feed_recording(args.wav, realtime=args.realtime))
            else:
                print("listening... (Ctrl+C to stop)")
            async for event in session.events():
                _print_event(event)
                if player is not None and isinstance(event, AudioChunk):
                    player.play(event.data)
            if args.wav:
                await feeder
    finally:
        if player is not None:
            player.close(wait=bool(args.wav))


def _print_event(event: LiveEvent) -> None:
    match event:
        case PartialTranscript(text=text, utterance_id=uid):
            print(f"#{uid} … {text}")
        case FinalTranscript(text=text, lang=lang, utterance_id=uid):
            print(f"#{uid} [{lang}] {text}")
        case TranslationDelta():
            pass  # TranslationDone prints the full text; deltas matter to UIs, not to a log
        case TranslationDone(translation=tr, utterance_id=uid):
            review = f"  (needs review: {tr.notes})" if tr.needs_review else ""
            print(f"#{uid} [{tr.target_lang}] {tr.text}{review}")
        case AudioChunk(utterance_id=uid, sentence_idx=idx, data=data, format=fmt):
            print(f"#{uid} audio {idx}: {len(data):,} bytes {fmt}")
        case SessionError(error=err, utterance_id=uid):
            print(f"#{uid} error [{err.stage}]: {err.message}", file=sys.stderr)


if __name__ == "__main__":
    sys.exit(main())
