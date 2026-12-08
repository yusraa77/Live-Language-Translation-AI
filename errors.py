from typing import Literal

Stage = Literal["stt", "llm", "tts", "config"]


class LLTAIError(Exception):
    stage: Stage = "config"

    def __init__(self, message: str, stage: Stage | None = None):
        super().__init__(message)
        self.message = message
        if stage:
            self.stage = stage


class STTError(LLTAIError):
    stage = "stt"


class NoSpeechDetected(STTError):
    pass


class UnsupportedLanguage(STTError):
    def __init__(self, detected: str, probability: float = 0.0):
        super().__init__(f"unsupported language detected: {detected} ({probability:.2f})")
        self.detected = detected
        self.probability = probability


class TranslationError(LLTAIError):
    stage = "llm"


class TTSError(LLTAIError):
    stage = "tts"


class ProviderUnavailable(LLTAIError):
    pass
