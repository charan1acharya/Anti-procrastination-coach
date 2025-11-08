import threading
from typing import Optional

try:
    import pyttsx3
except Exception:  # pragma: no cover - optional at runtime
    pyttsx3 = None  # type: ignore


class SpeechService:
    """Simple thread-safe wrapper around pyttsx3 to avoid blocking UI."""

    def __init__(self, rate: int = 190, volume: float = 0.9, voice_name: Optional[str] = None):
        self._lock = threading.Lock()
        self._voice_enabled = True  # Default to enabled
        self._engine = pyttsx3.init() if pyttsx3 else None
        if self._engine:
            try:
                self._engine.setProperty('rate', rate)
                self._engine.setProperty('volume', volume)
                if voice_name:
                    for v in self._engine.getProperty('voices'):
                        if voice_name.lower() in v.name.lower():
                            self._engine.setProperty('voice', v.id)
                            break
            except Exception:
                pass

    def say(self, text: str) -> None:
        """Speak text if voice is enabled."""
        if not text or not self._engine or not self._voice_enabled:
            return
        threading.Thread(target=self._speak_bg, args=(text,), daemon=True).start()

    def _speak_bg(self, text: str) -> None:
        with self._lock:
            try:
                self._engine.stop()
                self._engine.say(text)
                self._engine.runAndWait()
            except Exception:
                pass


