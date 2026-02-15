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
        self._rate = rate
        self._volume = volume
        self._voice_name = voice_name
    def _create_engine(self):
        """Create a fresh engine instance for a single speak call."""
        if pyttsx3 is None:
            print("[TTS] pyttsx3 not available - cannot create engine")
            return None
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', self._rate)
            engine.setProperty('volume', self._volume)
            if self._voice_name:
                try:
                    for v in engine.getProperty('voices'):
                        if self._voice_name.lower() in v.name.lower():
                            engine.setProperty('voice', v.id)
                            break
                except Exception:
                    # If voice selection fails, fall back to default voice
                    pass
            return engine
        except Exception as e:
            # If initialization fails, avoid crashing caller
            print(f"[TTS] Failed to initialize engine: {e}")
            return None

    def say(self, text: str) -> None:
        """Speak text if voice is enabled."""
        print(f"[TTS] say() called. Enabled={self._voice_enabled}, Text='{text}'")
        if not text or not self._voice_enabled:
            if not text:
                print("[TTS] Skipping speak: empty text")
            else:
                print("[TTS] Skipping speak: voice disabled")
            return
        threading.Thread(target=self._speak_bg, args=(text,), daemon=True).start()

    def _speak_bg(self, text: str) -> None:
        with self._lock:
            try:
                print(f"[TTS] _speak_bg started for text: '{text}'")
                engine = self._create_engine()
                if engine is None:
                    print("[TTS] _speak_bg: engine creation failed")
                    return
                engine.say(text)
                engine.runAndWait()
                engine.stop()
                print("[TTS] _speak_bg completed")
            except Exception as e:
                # Swallow errors to avoid impacting the main UI thread
                print(f"[TTS] Error in _speak_bg: {e}")
                import traceback
                traceback.print_exc()


