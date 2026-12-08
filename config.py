from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

# <checkout>/lltai/data — only exists in a source/editable checkout. The wheel ships src/lltai only,
# so an installed package must point LLTAI_DATASET_DIR at the CSVs (the pipeline warns once otherwise).
DEFAULT_DATASET_DIR = Path(__file__).resolve().parents[2] / "data"


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    gemini_api_key: str = Field(default="", alias="GEMINI_API_KEY")
    gemini_model: str = Field(default="gemini-3.8-flash", alias="LLTAI_GEMINI_MODEL")
    gemini_fallback_models: str = Field(default="gemini-3.6-flash", alias="LLTAI_GEMINI_FALLBACK_MODELS")
    gemini_thinking_budget: int = Field(default=0, alias="LLTAI_GEMINI_THINKING_BUDGET")

    @property
    def gemini_models(self) -> list[str]:
        extra = [m.strip() for m in self.gemini_fallback_models.split(",") if m.strip()]
        return [self.gemini_model] + [m for m in extra if m != self.gemini_model]

    stt_model: str = Field(default="small", alias="LLTAI_STT_MODEL")
    stt_device: Literal["auto", "cpu", "cuda"] = Field(default="auto", alias="LLTAI_STT_DEVICE")
    stt_compute: str = Field(default="int8", alias="LLTAI_STT_COMPUTE")
    no_speech_threshold: float = Field(default=0.6, alias="LLTAI_NO_SPEECH_THRESHOLD")

    tts_provider: Literal["edge", "gtts"] = Field(default="edge", alias="LLTAI_TTS_PROVIDER")
    tts_voice_en: str = Field(default="en-US-JennyNeural", alias="LLTAI_TTS_VOICE_EN")
    tts_voice_ar: str = Field(default="ar-SA-ZariyahNeural", alias="LLTAI_TTS_VOICE_AR")

    domain: Literal["general", "medical", "security"] = Field(default="general", alias="LLTAI_DOMAIN")
    timeout_s: float = Field(default=20.0, alias="LLTAI_TIMEOUT_S")

    # dataset grounding: similar dataset pairs + glossary terms are injected into the Gemini prompt
    use_dataset: bool = Field(default=True, alias="LLTAI_USE_DATASET")
    dataset_dir: str = Field(default=str(DEFAULT_DATASET_DIR), alias="LLTAI_DATASET_DIR")
    rag_k: int = Field(default=5, alias="LLTAI_RAG_K")
    glossary_max: int = Field(default=40, alias="LLTAI_GLOSSARY_MAX")

    # what Gemini receives for audio input: the Whisper transcript, the raw audio, or both
    speech_input: Literal["text", "audio", "text+audio"] = Field(default="text+audio", alias="LLTAI_SPEECH_INPUT")

    # live mode (Phase 2): voice-activity detection, utterance segmentation, conversation context
    vad_backend: Literal["silero", "energy"] = Field(default="silero", alias="LLTAI_VAD_BACKEND")
    vad_threshold: float = Field(default=0.5, alias="LLTAI_VAD_THRESHOLD")
    vad_energy_dbfs: float = Field(default=-40.0, alias="LLTAI_VAD_ENERGY_DBFS")
    vad_min_speech_ms: int = Field(default=250, alias="LLTAI_VAD_MIN_SPEECH_MS")
    vad_min_silence_ms: int = Field(default=500, alias="LLTAI_VAD_MIN_SILENCE_MS")
    vad_max_utterance_s: float = Field(default=15.0, alias="LLTAI_VAD_MAX_UTTERANCE_S")
    vad_pad_ms: int = Field(default=200, alias="LLTAI_VAD_PAD_MS")
    live_context_turns: int = Field(default=6, alias="LLTAI_LIVE_CONTEXT_TURNS")
    live_partial_interval_s: float = Field(default=1.0, alias="LLTAI_LIVE_PARTIAL_INTERVAL_S")
    mic_device: int | str | None = Field(default=None, alias="LLTAI_MIC_DEVICE")

    @field_validator("mic_device", mode="before")
    @classmethod
    def _empty_device_is_default(cls, v):
        return None if v == "" else v

    @field_validator("dataset_dir", mode="before")
    @classmethod
    def _default_dataset_dir(cls, v):
        return v or str(DEFAULT_DATASET_DIR)


@lru_cache
def get_settings() -> Settings:
    return Settings()
