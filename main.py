import os
import sys

from PyQt5 import QtWidgets

from gui.main_window import MainWindow  # Only import MainWindow


def resource_path(relative_path: str) -> str:
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


def load_stylesheet(app: QtWidgets.QApplication) -> None:
    try:
        qss_path = resource_path(os.path.join("gui", "styles.qss"))
        with open(qss_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
    except Exception:
        # Safe to ignore if stylesheet missing
        pass


def ensure_data_files() -> None:
    """Ensure essential runtime directories exist when running from source."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    for rel in [
        "assets",
        os.path.join("assets", "icons"),
        "data",
    ]:
        os.makedirs(os.path.join(base_dir, rel), exist_ok=True)


def main() -> int:
    try:
        ensure_data_files()
        app = QtWidgets.QApplication(sys.argv)
        app.setApplicationName("APC - Anti-Procrastination Companion")
        load_stylesheet(app)

        window = MainWindow()
        window.show()
        # Remove FocusPage creation here; MainWindow should handle it internally
        return app.exec_()
    except Exception as e:
        print(f"❌ Critical application error: {e}")
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
        return 1


if __name__ == "__main__":
    sys.exit(main())


