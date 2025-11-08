"""Application-wide constants."""
from typing import Final

# Update intervals (milliseconds)
STATS_UPDATE_INTERVAL: Final[int] = 5000  # 5 seconds
APP_MONITOR_INTERVAL: Final[float] = 1.0  # 1 second
WEBCAM_CHECK_INTERVAL: Final[float] = 0.5  # 0.5 seconds

# Timer defaults (minutes)
DEFAULT_SESSION_DURATION: Final[int] = 25
DEFAULT_BREAK_DURATION: Final[int] = 5
MIN_SESSION_DURATION: Final[int] = 1
MAX_SESSION_DURATION: Final[int] = 180
MIN_BREAK_DURATION: Final[int] = 1
MAX_BREAK_DURATION: Final[int] = 60

# Achievement thresholds
ACHIEVEMENT_STREAK_MASTER: Final[int] = 3  # days
ACHIEVEMENT_CONSISTENCY_KING: Final[int] = 7  # days
ACHIEVEMENT_FOCUS_LEGEND: Final[int] = 30  # days
ACHIEVEMENT_PRODUCTIVITY_PRO: Final[int] = 3000  # minutes (50 hours)
ACHIEVEMENT_WEEK_WARRIOR: Final[int] = 7  # days
ACHIEVEMENT_DEEP_WORKER: Final[int] = 120  # minutes (2 hours)
ACHIEVEMENT_NIGHT_OWL_HOUR: Final[int] = 22  # 10 PM
ACHIEVEMENT_EARLY_BIRD_HOUR: Final[int] = 8  # 8 AM
ACHIEVEMENT_DISTRACTION_FREE_HOURS: Final[int] = 24  # hours

# File paths
HOSTS_FILE: Final[str] = r"C:\Windows\System32\drivers\etc\hosts"
BACKUP_KEEP_COUNT: Final[int] = 5

# Database
DB_MAX_BACKUP_SIZE: Final[int] = 5 * 1024 * 1024  # 5MB
LOG_MAX_BACKUP_COUNT: Final[int] = 3

# UI
WINDOW_WIDTH: Final[int] = 1200
WINDOW_HEIGHT: Final[int] = 800
SIDEBAR_WIDTH: Final[int] = 220

# Productivity thresholds
MIN_PRODUCTIVE_MINUTES_FOR_STREAK: Final[int] = 30  # minutes per day
MIN_SESSION_DURATION_FOR_ACHIEVEMENT: Final[int] = 60  # 1 hour for Night Owl/Early Bird

