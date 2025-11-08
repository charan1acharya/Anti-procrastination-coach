import os
import sys
import sqlite3
from contextlib import closing
from typing import Iterable, Tuple, Dict, List
from datetime import datetime, timedelta

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from utils.constants import (
        ACHIEVEMENT_STREAK_MASTER, ACHIEVEMENT_CONSISTENCY_KING, ACHIEVEMENT_FOCUS_LEGEND,
        ACHIEVEMENT_PRODUCTIVITY_PRO, ACHIEVEMENT_WEEK_WARRIOR, ACHIEVEMENT_DEEP_WORKER,
        ACHIEVEMENT_NIGHT_OWL_HOUR, ACHIEVEMENT_EARLY_BIRD_HOUR, ACHIEVEMENT_DISTRACTION_FREE_HOURS,
        MIN_SESSION_DURATION_FOR_ACHIEVEMENT
    )
except ImportError:
    # Fallback values if constants can't be imported
    ACHIEVEMENT_STREAK_MASTER = 3
    ACHIEVEMENT_CONSISTENCY_KING = 7
    ACHIEVEMENT_FOCUS_LEGEND = 30
    ACHIEVEMENT_PRODUCTIVITY_PRO = 3000
    ACHIEVEMENT_WEEK_WARRIOR = 7
    ACHIEVEMENT_DEEP_WORKER = 120
    ACHIEVEMENT_NIGHT_OWL_HOUR = 22
    ACHIEVEMENT_EARLY_BIRD_HOUR = 8
    ACHIEVEMENT_DISTRACTION_FREE_HOURS = 24
    MIN_SESSION_DURATION_FOR_ACHIEVEMENT = 60


DB_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "apc.db")


def _ensure_db() -> None:
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True)
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS activity (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              ts INTEGER NOT NULL,
              app TEXT,
              productive INTEGER NOT NULL,
              session_duration INTEGER DEFAULT 0
            );
            """
        )
        # Add indexes for performance
        cur.execute("CREATE INDEX IF NOT EXISTS idx_activity_ts ON activity(ts)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_activity_productive ON activity(productive)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_activity_app ON activity(app)")
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS streaks (
              id INTEGER PRIMARY KEY CHECK (id=1),
              current_streak INTEGER NOT NULL DEFAULT 0,
              best_streak INTEGER NOT NULL DEFAULT 0,
              last_productive_date TEXT,
              total_focus_time INTEGER DEFAULT 0,
              total_sessions INTEGER DEFAULT 0
            );
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS achievements (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              name TEXT NOT NULL,
              description TEXT,
              unlocked_date TEXT,
              unlocked INTEGER DEFAULT 0
            );
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS focus_sessions (
              id INTEGER PRIMARY KEY AUTOINCREMENT,
              start_time INTEGER NOT NULL,
              end_time INTEGER,
              duration INTEGER,
              completed INTEGER DEFAULT 0
            );
            """
        )
        # Add indexes for performance
        cur.execute("CREATE INDEX IF NOT EXISTS idx_focus_sessions_start_time ON focus_sessions(start_time)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_focus_sessions_completed ON focus_sessions(completed)")
        
        # Initialize streaks table if empty
        cur.execute("SELECT COUNT(*) FROM streaks")
        if cur.fetchone()[0] == 0:
            cur.execute("INSERT INTO streaks (id, current_streak, best_streak) VALUES (1, 0, 0)")
        
        # Initialize achievements if empty
        cur.execute("SELECT COUNT(*) FROM achievements")
        if cur.fetchone()[0] == 0:
            achievements = [
                ("First Focus", "Complete your first focus session", 0),
                ("Streak Master", "Maintain a 3-day focus streak", 0),
                ("Week Warrior", "Complete 7 days of focus", 0),
                ("Deep Worker", "Complete a 2-hour focus session", 0),
                ("Night Owl", "Focus for 1 hour after 10 PM", 0),
                ("Early Bird", "Focus for 1 hour before 8 AM", 0),
                ("Consistency King", "Maintain a 7-day focus streak", 0),
                ("Productivity Pro", "Accumulate 50 hours of focus time", 0),
                ("Distraction Destroyer", "Go 24 hours without distractions", 0),
                ("Focus Legend", "Maintain a 30-day focus streak", 0)
            ]
            cur.executemany(
                "INSERT INTO achievements (name, description, unlocked) VALUES (?, ?, ?)",
                achievements
            )
        
        conn.commit()


def log_activity(timestamp: int, app: str, productive: bool, session_duration: int = 0) -> None:
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO activity (ts, app, productive, session_duration) VALUES (?, ?, ?, ?)", 
            (timestamp, app, 1 if productive else 0, session_duration)
        )
        conn.commit()


def log_focus_session(start_time: int, end_time: int = None, duration: int = None, completed: bool = False) -> None:
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO focus_sessions (start_time, end_time, duration, completed) VALUES (?, ?, ?, ?)",
            (start_time, end_time, duration, 1 if completed else 0)
        )
        conn.commit()


def get_daily_stats(day_start_ts: int, day_end_ts: int) -> Tuple[int, int]:
    """
    Get daily productivity statistics.
    
    Returns:
        Tuple of (productive_minutes, total_minutes)
        - productive_minutes: Total minutes spent on productive activities
        - total_minutes: Total minutes tracked (productive + distracted)
    """
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        # Calculate actual time from session_duration, not just count
        cur.execute(
            """
            SELECT 
                SUM(CASE WHEN productive=1 THEN COALESCE(session_duration, 0) ELSE 0 END) / 60,
                SUM(COALESCE(session_duration, 0)) / 60
            FROM activity 
            WHERE ts BETWEEN ? AND ?
            """,
            (day_start_ts, day_end_ts),
        )
        row = cur.fetchone() or (0, 0)
        productive_minutes = int(row[0] or 0)
        total_minutes = int(row[1] or 0)
        
        # Fallback: if no session_duration data, use count-based estimation
        # (1 activity = 1 minute estimate)
        if total_minutes == 0:
            cur.execute(
                "SELECT SUM(CASE WHEN productive=1 THEN 1 ELSE 0 END), COUNT(*) FROM activity WHERE ts BETWEEN ? AND ?",
                (day_start_ts, day_end_ts),
            )
            row = cur.fetchone() or (0, 0)
            productive_minutes = row[0] or 0
            total_minutes = row[1] or 0
        
        return productive_minutes, total_minutes


def get_streak_info() -> Dict[str, int]:
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT current_streak, best_streak, total_focus_time, total_sessions FROM streaks WHERE id=1")
        row = cur.fetchone() or (0, 0, 0, 0)
        return {
            'current_streak': row[0],
            'best_streak': row[1],
            'total_focus_time': row[2],
            'total_sessions': row[3]
        }


def update_streak(productive_minutes: int) -> None:
    """Update streak based on today's productivity."""
    _ensure_db()
    today = datetime.now().strftime('%Y-%m-%d')
    
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        
        # Get current streak info
        cur.execute("SELECT current_streak, best_streak, last_productive_date FROM streaks WHERE id=1")
        row = cur.fetchone() or (0, 0, None)
        current_streak, best_streak, last_date = row
        
        # Check if we had a productive day (at least 30 minutes)
        if productive_minutes >= 30:
            if last_date != today:
                # New productive day
                if last_date and (datetime.strptime(last_date, '%Y-%m-%d') + timedelta(days=1)).strftime('%Y-%m-%d') == today:
                    # Consecutive day
                    current_streak += 1
                else:
                    # Break in streak, start over
                    current_streak = 1
                
                # Update best streak if needed
                if current_streak > best_streak:
                    best_streak = current_streak
                
                # Update database
                cur.execute(
                    "UPDATE streaks SET current_streak=?, best_streak=?, last_productive_date=?, total_focus_time=total_focus_time+?, total_sessions=total_sessions+1 WHERE id=1",
                    (current_streak, best_streak, today, productive_minutes)
                )
        else:
            # Not productive enough, reset streak
            if last_date != today:
                cur.execute(
                    "UPDATE streaks SET current_streak=0, last_productive_date=? WHERE id=1",
                    (today,)
                )
        
        conn.commit()


def get_achievements() -> List[Dict[str, any]]:
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute("SELECT name, description, unlocked, unlocked_date FROM achievements ORDER BY id")
        rows = cur.fetchall()
        return [
            {
                'name': row[0],
                'description': row[1],
                'unlocked': bool(row[2]),
                'unlocked_date': row[3]
            }
            for row in rows
        ]


def unlock_achievement(achievement_name: str) -> bool:
    """Unlock an achievement if not already unlocked."""
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE achievements SET unlocked=1, unlocked_date=? WHERE name=? AND unlocked=0",
            (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), achievement_name)
        )
        conn.commit()
        return cur.rowcount > 0


def get_weekly_stats() -> Dict[str, int]:
    """Get productivity stats for the current week."""
    today = datetime.now()
    week_start = today - timedelta(days=today.weekday())
    week_start = week_start.replace(hour=0, minute=0, second=0, microsecond=0)
    week_end = week_start + timedelta(days=6, hours=23, minutes=59, seconds=59)
    
    start_ts = int(week_start.timestamp())
    end_ts = int(week_end.timestamp())
    
    productive, total = get_daily_stats(start_ts, end_ts)
    
    return {
        'productive_minutes': productive,
        'total_minutes': total,
        'productive_hours': productive / 60,
        'focus_percentage': (productive / total * 100) if total > 0 else 0
    }


def get_app_usage_stats(days: int = 7) -> List[Tuple[str, int]]:
    """Get most used apps in the last N days."""
    _ensure_db()
    end_time = int(datetime.now().timestamp())
    start_time = int((datetime.now() - timedelta(days=days)).timestamp())
    
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT app, COUNT(*) as usage_count 
            FROM activity 
            WHERE ts BETWEEN ? AND ? AND app IS NOT NULL
            GROUP BY app 
            ORDER BY usage_count DESC 
            LIMIT 10
            """,
            (start_time, end_time)
        )
        return cur.fetchall()


def get_focus_sessions_with_duration(min_duration_minutes: int = 0) -> List[Dict]:
    """Get focus sessions with duration >= min_duration_minutes."""
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT start_time, end_time, duration, completed
            FROM focus_sessions
            WHERE completed = 1 AND duration >= ?
            ORDER BY start_time DESC
            """,
            (min_duration_minutes * 60,)  # Convert minutes to seconds
        )
        rows = cur.fetchall()
        return [
            {
                'start_time': row[0],
                'end_time': row[1],
                'duration': row[2],
                'completed': bool(row[3])
            }
            for row in rows
        ]


def get_productive_days_count() -> int:
    """Get count of days with productive activity."""
    _ensure_db()
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT COUNT(DISTINCT DATE(datetime(ts, 'unixepoch'))) as days
            FROM activity
            WHERE productive = 1
            """
        )
        result = cur.fetchone()
        return result[0] if result else 0


def has_distraction_free_period(hours: int = 24) -> bool:
    """Check if there was a period of specified hours without distractions."""
    _ensure_db()
    end_time = int(datetime.now().timestamp())
    start_time = end_time - (hours * 3600)  # hours to seconds
    
    with closing(sqlite3.connect(DB_FILE)) as conn:
        cur = conn.cursor()
        # Check if there are any non-productive activities in this period
        cur.execute(
            """
            SELECT COUNT(*) 
            FROM activity
            WHERE ts BETWEEN ? AND ? AND productive = 0
            """,
            (start_time, end_time)
        )
        count = cur.fetchone()[0]
        return count == 0


def check_achievements() -> List[str]:
    """Check and unlock achievements based on current stats."""
    unlocked = []
    streak_info = get_streak_info()
    weekly_stats = get_weekly_stats()
    
    # First Focus - Complete your first focus session
    if streak_info['total_sessions'] >= 1:
        if unlock_achievement("First Focus"):
            unlocked.append("First Focus")
    
    # Streak Master - Maintain a 3-day focus streak
    if streak_info['current_streak'] >= ACHIEVEMENT_STREAK_MASTER:
        if unlock_achievement("Streak Master"):
            unlocked.append("Streak Master")
    
    # Consistency King - Maintain a 7-day focus streak
    if streak_info['current_streak'] >= ACHIEVEMENT_CONSISTENCY_KING:
        if unlock_achievement("Consistency King"):
            unlocked.append("Consistency King")
    
    # Focus Legend - Maintain a 30-day focus streak
    if streak_info['current_streak'] >= ACHIEVEMENT_FOCUS_LEGEND:
        if unlock_achievement("Focus Legend"):
            unlocked.append("Focus Legend")
    
    # Productivity Pro - Accumulate 50 hours of focus time
    if streak_info['total_focus_time'] >= ACHIEVEMENT_PRODUCTIVITY_PRO:
        if unlock_achievement("Productivity Pro"):
            unlocked.append("Productivity Pro")
    
    # Week Warrior - Complete 7 days of focus
    productive_days = get_productive_days_count()
    if productive_days >= ACHIEVEMENT_WEEK_WARRIOR:
        if unlock_achievement("Week Warrior"):
            unlocked.append("Week Warrior")
    
    # Deep Worker - Complete a 2-hour focus session
    long_sessions = get_focus_sessions_with_duration(ACHIEVEMENT_DEEP_WORKER)
    if long_sessions:
        if unlock_achievement("Deep Worker"):
            unlocked.append("Deep Worker")
    
    # Night Owl - Focus for 1 hour after 10 PM
    try:
        night_sessions = get_focus_sessions_with_duration(MIN_SESSION_DURATION_FOR_ACHIEVEMENT)
        for session in night_sessions:
            session_time = datetime.fromtimestamp(session['start_time'])
            if session_time.hour >= ACHIEVEMENT_NIGHT_OWL_HOUR:
                if unlock_achievement("Night Owl"):
                    unlocked.append("Night Owl")
                    break
    except Exception:
        pass
    
    # Early Bird - Focus for 1 hour before 8 AM
    try:
        early_sessions = get_focus_sessions_with_duration(MIN_SESSION_DURATION_FOR_ACHIEVEMENT)
        for session in early_sessions:
            session_time = datetime.fromtimestamp(session['start_time'])
            if session_time.hour < ACHIEVEMENT_EARLY_BIRD_HOUR:
                if unlock_achievement("Early Bird"):
                    unlocked.append("Early Bird")
                    break
    except Exception:
        pass
    
    # Distraction Destroyer - Go 24 hours without distractions
    if has_distraction_free_period(ACHIEVEMENT_DISTRACTION_FREE_HOURS):
        if unlock_achievement("Distraction Destroyer"):
            unlocked.append("Distraction Destroyer")
    
    return unlocked


