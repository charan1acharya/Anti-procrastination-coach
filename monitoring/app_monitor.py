import threading
import time
from typing import Callable, List, Optional

try:
    import win32gui
    import win32process
    import psutil
except Exception:  # pragma: no cover
    win32gui = None  # type: ignore
    win32process = None  # type: ignore
    psutil = None  # type: ignore


class ActiveAppMonitor:
    """Polls the active window's process and reports executable name.

    Placeholder implementation; integrates with Windows via pywin32 when available.
    """

    def __init__(self, on_change: Callable[[str], None], interval_seconds: float = 1.0):
        self.on_change = on_change
        self.interval_seconds = interval_seconds
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._last: str = ""

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        
        # Check if required libraries are available
        if not (win32gui and win32process and psutil):
            print("⚠️ App monitoring disabled - required libraries not available")
            print("   Install: pip install pywin32 psutil")
            return
            
        self._stop.clear()
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()

    def _run(self) -> None:
        while not self._stop.is_set():
            try:
                name = self._get_active_process_name()
                if name and name != self._last:
                    self._last = name
                    try:
                        self.on_change(name)
                    except Exception as e:
                        print(f"⚠️ Error in app change callback: {e}")
                        import traceback
                        traceback.print_exc()
            except Exception as e:
                print(f"⚠️ Error in app monitor loop: {e}")
                import traceback
                traceback.print_exc()
            time.sleep(self.interval_seconds)

    def _get_active_process_name(self) -> str:
        if not (win32gui and win32process and psutil):
            return ""
        try:
            hwnd = win32gui.GetForegroundWindow()
            if not hwnd:
                return ""
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            proc = psutil.Process(pid)
            return proc.name() or ""
        except Exception:
            return ""


def is_disallowed(app_name: str, allowed_list: List[str]) -> bool:
    if not app_name:
        return False
    if not allowed_list:
        return False
    app = app_name.lower()
    return all(allowed.strip().lower() not in app for allowed in allowed_list)


