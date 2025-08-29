import threading
import time
from typing import Callable, Optional

try:
    import cv2
except Exception:  # pragma: no cover
    cv2 = None  # type: ignore


class DrowsinessMonitor:
    """Placeholder webcam drowsiness detector using OpenCV.

    This is a lightweight stub. Real implementation would use eye aspect ratio (EAR)
    via facial landmarks. Here we simply keep a camera loop placeholder.
    """

    def __init__(self, on_sleep: Callable[[], None], check_seconds: float = 0.5):
        self.on_sleep = on_sleep
        self.check_seconds = check_seconds
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()

    def _run(self) -> None:
        if not cv2:
            return
        try:
            cap = cv2.VideoCapture(0)
            last_trigger = 0.0
            while not self._stop.is_set():
                ok, _ = cap.read()
                if not ok:
                    time.sleep(self.check_seconds)
                    continue
                # Placeholder: trigger very rarely (never, unless time threshold)
                if time.time() - last_trigger > 9999:  # effectively disabled
                    try:
                        self.on_sleep()
                    except Exception:
                        pass
                    last_trigger = time.time()
                time.sleep(self.check_seconds)
        except Exception:
            pass


