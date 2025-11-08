import os
import sys

from PyQt5 import QtWidgets

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.main_window import MainWindow  # Only import MainWindow

# Initialize logger with fallback
try:
    from utils.logger import setup_logger
    logger = setup_logger("APC")
except ImportError:
    # Fallback to basic logging if utils not available
    import logging
    logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
    logger = logging.getLogger("APC")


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
    """Ensure essential runtime directories and files exist when running from source."""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Create directories
    for rel in [
        "assets",
        os.path.join("assets", "icons"),
        "data",
    ]:
        os.makedirs(os.path.join(base_dir, rel), exist_ok=True)
    
    # Ensure data files exist with default content
    data_dir = os.path.join(base_dir, "data")
    
    # Ensure quotes.txt exists
    quotes_file = os.path.join(data_dir, "quotes.txt")
    if not os.path.exists(quotes_file):
        default_quotes = [
            "Discipline equals freedom.",
            "Your future self is watching. Make them proud.",
            "Small progress is still progress.",
            "Win the morning, win the day.",
            "Focus is a superpower.",
            "Stop scrolling. Start building.",
            "Be stronger than your excuses.",
            "Dreams don't work unless you do.",
            "Done is better than perfect.",
            "Show up. Even when you don't feel like it."
        ]
        with open(quotes_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(default_quotes))
    
    # Ensure blocked_apps.txt exists
    apps_file = os.path.join(data_dir, "blocked_apps.txt")
    if not os.path.exists(apps_file):
        with open(apps_file, 'w', encoding='utf-8') as f:
            f.write("# Blocked Applications\n")
            f.write("# Add applications you want to block (one per line)\n")
            f.write("# Use the exact executable name (e.g., chrome.exe, firefox.exe)\n\n")
    
    # Ensure blocked_domains.txt exists
    domains_file = os.path.join(data_dir, "blocked_domains.txt")
    if not os.path.exists(domains_file):
        default_domains = [
            "facebook.com",
            "instagram.com",
            "youtube.com",
            "twitter.com",
            "x.com",
            "tiktok.com",
            "reddit.com"
        ]
        with open(domains_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(default_domains))


def main() -> int:
    try:
        logger.info("Starting APC - Anti-Procrastination Companion")
        ensure_data_files()
        app = QtWidgets.QApplication(sys.argv)
        app.setApplicationName("APC - Anti-Procrastination Companion")
        load_stylesheet(app)

        window = MainWindow()
        window.show()
        logger.info("Application started successfully")
        return app.exec_()
    except Exception as e:
        logger.critical(f"Critical application error: {e}", exc_info=True)
        import traceback
        traceback.print_exc()
        input("Press Enter to exit...")
        return 1


if __name__ == "__main__":
    sys.exit(main())


