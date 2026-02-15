import sys
import os
import time
import random
from datetime import datetime
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from PyQt5 import QtCore, QtGui, QtWidgets
from voice.tts import SpeechService
from monitoring.web_blocker import WebBlocker
from gui.blocking_config import BlockingConfigPage
from gui.config_manager import ConfigManager
from monitoring.app_monitor import ActiveAppMonitor, is_disallowed
from monitoring.webcam_monitor import DrowsinessMonitor
from analytics.logger import log_activity, log_focus_session, update_streak, get_achievements, check_achievements, get_streak_info, get_daily_stats

# Import constants with fallback
try:
    from utils.constants import (
        STATS_UPDATE_INTERVAL, DEFAULT_SESSION_DURATION, DEFAULT_BREAK_DURATION,
        MIN_SESSION_DURATION, MAX_SESSION_DURATION, MIN_BREAK_DURATION, MAX_BREAK_DURATION,
        WINDOW_WIDTH, WINDOW_HEIGHT, SIDEBAR_WIDTH
    )
except ImportError:
    # Fallback values if constants can't be imported
    STATS_UPDATE_INTERVAL = 5000
    DEFAULT_SESSION_DURATION = 25
    DEFAULT_BREAK_DURATION = 5
    MIN_SESSION_DURATION = 1
    MAX_SESSION_DURATION = 180
    MIN_BREAK_DURATION = 1
    MAX_BREAK_DURATION = 60
    WINDOW_WIDTH = 1200
    WINDOW_HEIGHT = 800
    SIDEBAR_WIDTH = 220
from analytics.charts import ProductivityChart
from typing import List

class CardWidget(QtWidgets.QFrame):
    """Reusable card widget with clean flat design."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("CardWidget")

class SidebarButton(QtWidgets.QPushButton):
    def __init__(self, text: str, icon: QtGui.QIcon = None, parent=None):
        super().__init__(text, parent)
        if icon:
            self.setIcon(icon)
            self.setIconSize(QtCore.QSize(20, 20))
        self.setCursor(QtGui.QCursor(QtCore.Qt.PointingHandCursor))
        self.setCheckable(True)


class PomodoroController(QtCore.QObject):
    tick = QtCore.pyqtSignal(int)
    phase_changed = QtCore.pyqtSignal(str)
    completed = QtCore.pyqtSignal(str)
    blocking_started = QtCore.pyqtSignal()  # New signal for blocking
    blocking_stopped = QtCore.pyqtSignal()  # New signal for stopping blocking

    def __init__(self, speech: SpeechService, web_blocker=None, blocking_config=None, home_page=None):
        super().__init__()
        self._timer = QtCore.QTimer(self)
        self._timer.setInterval(1000)
        self._timer.timeout.connect(self._on_tick)
        self.remaining_seconds = 0
        self.session_seconds = 25 * 60
        self.break_seconds = 5 * 60
        self.in_break = False
        self.running = False
        self.speech = speech
        self.session_start_time = None
        self.web_blocker = web_blocker
        self.blocking_config = blocking_config
        self.home_page = home_page  # Reference to HomePage for app blocking
        self.blocking_enabled = False

    def set_durations(self, session_minutes: int, break_minutes: int) -> None:
        self.session_seconds = max(1, session_minutes) * 60
        self.break_seconds = max(1, break_minutes) * 60
        if not self.running:
            self.remaining_seconds = self.session_seconds

    def start(self) -> None:
        if self.running:
            return
        if self.remaining_seconds <= 0:
            self.remaining_seconds = self.session_seconds if not self.in_break else self.break_seconds
        self.running = True
        self.session_start_time = time.time()
        self._timer.start()
        
        # Start blocking when focus session starts (not during breaks)
        if not self.in_break and self.web_blocker and self.blocking_config:
            self._start_blocking()
        
        self.phase_changed.emit("Break" if self.in_break else "Focus")

    def pause(self) -> None:
        if not self.running:
            return
        self._timer.stop()
        self.running = False
        
        # Stop blocking when timer is paused
        if self.blocking_enabled:
            self._stop_blocking()

    def reset(self) -> None:
        self._timer.stop()
        self.running = False
        self.in_break = False
        self.remaining_seconds = self.session_seconds
        self.session_start_time = None
        
        # Stop blocking when timer is reset
        if self.blocking_enabled:
            self._stop_blocking()
        
        self.tick.emit(self.remaining_seconds)
        self.phase_changed.emit("Focus")

    def _on_tick(self) -> None:
        self.remaining_seconds -= 1
        self.tick.emit(self.remaining_seconds)
        if self.remaining_seconds <= 0:
            self._timer.stop()
            self.running = False
            # Log completed session
            if self.session_start_time and not self.in_break:
                session_duration = int(time.time() - self.session_start_time)
                log_activity(int(time.time()), "pomodoro_session", True, session_duration)
                update_streak(session_duration // 60)
                # Log focus session for achievement tracking
                log_focus_session(
                    self.session_start_time,
                    int(time.time()),
                    session_duration,
                    completed=True
                )
            # Switch phase
            self.in_break = not self.in_break
            next_phase = "Break" if self.in_break else "Focus"
            self.remaining_seconds = self.break_seconds if next_phase == "Break" else self.session_seconds
            self.completed.emit(next_phase)
            self.phase_changed.emit(next_phase)
            # Speak on transition
            self._speak_transition(next_phase)

    def _speak_transition(self, next_phase: str) -> None:
        if next_phase == "Break":
            # Stop blocking during breaks
            if self.blocking_enabled:
                self._stop_blocking()
            
            self.speech.say(random.choice([
                "Focus session complete. Take a short break.",
                "Nice work. Time for a breather.",
                "You earned a break. Stretch and hydrate."
            ]))
        else:
            # Start blocking when focus resumes
            if self.web_blocker and self.blocking_config:
                self._start_blocking()
            
            self.speech.say(random.choice([
                "Break over. Back to focus.",
                "Let's get back to it. Focus mode.",
                "Ready? Deep work starts now."
            ]))
    
    def _start_blocking(self) -> None:
        """Start blocking when focus session begins."""
        try:
            print("🚀 Starting blocking system...")
            if not self.blocking_enabled and self.web_blocker and self.blocking_config:
                print("✅ Blocking components available")
                
                blocking_activated = False
                
                # Start website blocking if enabled
                if self.blocking_config.is_web_blocking_enabled():
                    print("🌐 Website blocking enabled")
                    # Fix the path to be relative to the current file
                    current_dir = os.path.dirname(os.path.abspath(__file__))
                    domains_file = os.path.join(current_dir, "..", "data", "blocked_domains.txt")
                    
                    if self.web_blocker.load_blocked_domains(domains_file):
                        if self.web_blocker.start_blocking():
                            blocking_activated = True
                            print("🚫 Website blocking started with focus timer")
                        else:
                            print("⚠️ Failed to start website blocking")
                    else:
                        print("⚠️ Failed to load blocked domains")
                else:
                    print("🌐 Website blocking disabled")
                
                # Enable app blocking in HomePage
                if self.home_page:
                    print("🎯 Enabling app blocking in HomePage...")
                    self.home_page.set_focus_mode_active(True)
                    blocking_activated = True
                else:
                    print("⚠️ HomePage reference not available!")
                
                # Set blocking enabled and emit signal if any blocking was activated
                if blocking_activated:
                    self.blocking_enabled = True
                    self.blocking_started.emit()
                    self.speech.say("Blocking activated. Stay focused!")
                    print("✅ Blocking system fully activated")
                else:
                    print("⚠️ No blocking features were activated")
            else:
                print("⚠️ Blocking components not available")
                
        except Exception as e:
            print(f"❌ Error starting blocking: {e}")
    
    def _stop_blocking(self) -> None:
        """Stop blocking when focus session ends."""
        try:
            if self.blocking_enabled and self.web_blocker:
                # Stop website blocking
                if self.web_blocker.stop_blocking():
                    self.blocking_enabled = False
                    self.blocking_stopped.emit()
                    self.speech.say("Blocking deactivated. Take a break!")
                    print("✅ Blocking stopped with focus timer")
                
                # Disable app blocking in HomePage
                if self.home_page:
                    self.home_page.set_focus_mode_active(False)
                
        except Exception as e:
            print(f"Error stopping blocking: {e}")


class HomePage(QtWidgets.QWidget):
    # Signal for thread-safe UI updates
    app_changed_signal = QtCore.pyqtSignal(str)
    
    def __init__(self, speech: SpeechService, app_monitor: ActiveAppMonitor, web_blocker: WebBlocker, parent=None):
        super().__init__(parent)
        self.speech = speech
        self.app_monitor = app_monitor
        self.web_blocker = web_blocker
        self.current_app = ""
        self.allowed_apps = []
        self.blocked_apps = []
        self.blocking_config_page = None  # Will be set by MainWindow
        self.focus_mode_active = False  # Track if focus mode is active
        
        # Connect signal to slot for thread-safe UI updates
        self.app_changed_signal.connect(self._on_app_change_safe)
        
        # Helper function to load icons
        def load_icon(icon_name: str) -> QtGui.QIcon:
            """Load icon from assets/icons folder with fallback."""
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
            if os.path.exists(icon_path):
                icon = QtGui.QIcon(icon_path)
                if not icon.isNull():
                    return icon
            return QtGui.QIcon()
        
        # Helper function to create title with icon
        def create_title_with_icon(text: str, icon_name: str, object_name: str = "H2"):
            """Create a horizontal layout with icon and title."""
            title_layout = QtWidgets.QHBoxLayout()
            title_layout.setContentsMargins(0, 0, 0, 0)
            title_layout.setSpacing(10)
            
            icon_label = QtWidgets.QLabel()
            icon = load_icon(icon_name)
            if not icon.isNull():
                icon_label.setPixmap(icon.pixmap(24, 24))
            icon_label.setFixedSize(24, 24)
            title_layout.addWidget(icon_label)
            
            title = QtWidgets.QLabel(text)
            title.setObjectName(object_name)
            title_layout.addWidget(title)
            title_layout.addStretch()
            
            container = QtWidgets.QWidget()
            container.setLayout(title_layout)
            return container
        
        # Main layout with proper spacing
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)
        
        # Header section with icon
        header_container = create_title_with_icon("Dashboard", "home", "H1")
        sub = QtWidgets.QLabel("Anti-Procrastination Companion")
        sub.setObjectName("Subtitle")
        main_layout.addWidget(header_container)
        main_layout.addWidget(sub)

        # Short overview text
        overview = QtWidgets.QLabel("Live snapshot of your current app, streak, and focus for today.")
        overview.setObjectName("Microcopy")
        overview.setWordWrap(True)
        main_layout.addWidget(overview)

        # === HERO: Today's Stats (large card) ===
        hero_card = CardWidget()
        hero_layout = QtWidgets.QVBoxLayout(hero_card)
        hero_layout.setContentsMargins(24, 24, 24, 24)
        hero_layout.setSpacing(12)

        stats_title_container = create_title_with_icon("Today's Stats", "chart", "H2")
        hero_layout.addWidget(stats_title_container)

        self.quick_stats = QtWidgets.QLabel("Focused Today: 0m | Distractions: 0m")
        self.quick_stats.setObjectName("StatsLabel")
        self.streak_label = QtWidgets.QLabel("Current Streak: 0 days")
        self.streak_label.setObjectName("StatsLabel")
        hero_layout.addWidget(self.quick_stats)
        hero_layout.addWidget(self.streak_label)

        # Highlight line for quick feedback
        self.stats_highlight = QtWidgets.QLabel("Let's start your first focus block for today.")
        self.stats_highlight.setObjectName("Badge")
        hero_layout.addWidget(self.stats_highlight)

        # Small stat chips row
        chips_layout = QtWidgets.QHBoxLayout()
        chips_layout.setSpacing(8)
        self.focus_ratio_chip = QtWidgets.QLabel("Focus: 0%")
        self.focus_ratio_chip.setObjectName("StatsLabel")
        self.distraction_chip = QtWidgets.QLabel("Distractions: 0m")
        self.distraction_chip.setObjectName("StatsLabel")
        self.day_mood_chip = QtWidgets.QLabel("New day, new streak.")
        self.day_mood_chip.setObjectName("StatsLabel")
        chips_layout.addWidget(self.focus_ratio_chip)
        chips_layout.addWidget(self.distraction_chip)
        chips_layout.addWidget(self.day_mood_chip)
        chips_layout.addStretch()
        hero_layout.addLayout(chips_layout)

        # === LOWER ROW: Current App + Motivation ===
        bottom_container = QtWidgets.QWidget()
        bottom_layout = QtWidgets.QHBoxLayout(bottom_container)
        bottom_layout.setContentsMargins(0, 0, 0, 0)
        bottom_layout.setSpacing(24)

        # Current app card (left)
        app_card = CardWidget()
        app_card_layout = QtWidgets.QVBoxLayout(app_card)
        app_card_layout.setContentsMargins(20, 20, 20, 20)
        app_card_layout.setSpacing(8)
        app_title_container = create_title_with_icon("Current App", "monitor", "H2")
        app_card_layout.addWidget(app_title_container)
        self.current_app_label = QtWidgets.QLabel("-")
        self.current_app_label.setObjectName("StatusLabel")
        app_card_layout.addWidget(self.current_app_label)
        bottom_layout.addWidget(app_card, 1)

        # Motivation card (right)
        motivation_card = CardWidget()
        motivation_layout = QtWidgets.QVBoxLayout(motivation_card)
        motivation_layout.setContentsMargins(20, 20, 20, 20)
        motivation_layout.setSpacing(12)
        motivation_title_container = create_title_with_icon("Motivation", "sparkles", "H2")
        motivation_layout.addWidget(motivation_title_container)
        self.motivation = QtWidgets.QTextEdit()
        self.motivation.setReadOnly(True)
        self.motivation.setPlaceholderText("Motivation messages will appear here...")
        self.motivation.setMaximumHeight(160)
        motivation_layout.addWidget(self.motivation)

        btn_layout = QtWidgets.QHBoxLayout()
        btn_layout.setSpacing(12)
        inspire_btn = QtWidgets.QPushButton("Inspire Me")
        inspire_icon = load_icon("lightbulb")
        if not inspire_icon.isNull():
            inspire_btn.setIcon(inspire_icon)
            inspire_btn.setIconSize(QtCore.QSize(20, 20))
        inspire_btn.clicked.connect(self._inspire)
        roast_btn = QtWidgets.QPushButton("Roast Me")
        roast_icon = load_icon("flame")
        if not roast_icon.isNull():
            roast_btn.setIcon(roast_icon)
            roast_btn.setIconSize(QtCore.QSize(20, 20))
        roast_btn.clicked.connect(self._roast)
        btn_layout.addWidget(inspire_btn)
        btn_layout.addWidget(roast_btn)
        btn_layout.addStretch()
        motivation_layout.addLayout(btn_layout)

        bottom_layout.addWidget(motivation_card, 2)

        # Add sections in order: top row then hero stats
        main_layout.addWidget(bottom_container)
        main_layout.addWidget(hero_card)

        # Web blocking card
        web_blocking_card = CardWidget()
        web_blocking_layout = QtWidgets.QVBoxLayout(web_blocking_card)
        web_blocking_layout.setContentsMargins(20, 20, 20, 20)
        web_blocking_layout.setSpacing(12)
        
        web_blocking_title_container = create_title_with_icon("Website Blocking", "blocking", "H2")
        web_blocking_layout.addWidget(web_blocking_title_container)
        
        self.web_blocking_status = QtWidgets.QLabel("Status: Not Blocking")
        self.web_blocking_status.setObjectName("StatusLabel")
        web_blocking_layout.addWidget(self.web_blocking_status)
        
        web_btn_layout = QtWidgets.QHBoxLayout()
        web_btn_layout.setSpacing(12)
        self.start_blocking_btn = QtWidgets.QPushButton("Start Blocking")
        self.start_blocking_btn.clicked.connect(self._start_web_blocking)
        self.stop_blocking_btn = QtWidgets.QPushButton("Stop Blocking")
        self.stop_blocking_btn.clicked.connect(self._stop_web_blocking)
        self.stop_blocking_btn.setEnabled(False)
        web_btn_layout.addWidget(self.start_blocking_btn)
        web_btn_layout.addWidget(self.stop_blocking_btn)
        web_blocking_layout.addLayout(web_btn_layout)
        
        main_layout.addStretch()

        # Start monitoring
        self.app_monitor.on_change = self._on_app_change_thread_safe
        self.app_monitor.start()
        
        # Update stats periodically
        self._update_timer = QtCore.QTimer(self)
        self._update_timer.timeout.connect(self._update_stats)
        self._update_timer.start(STATS_UPDATE_INTERVAL)  # Update every 5 seconds
        
        self._update_stats()

    def _on_app_change_thread_safe(self, app_name: str) -> None:
        """Thread-safe callback that emits signal to main thread."""
        try:
            # Emit signal to update UI in main thread
            self.app_changed_signal.emit(app_name)
        except Exception as e:
            print(f"❌ Error in thread-safe app change callback: {e}")
    
    def _on_app_change_safe(self, app_name: str) -> None:
        """Main thread callback for app changes - safe to update UI."""
        try:
            self.current_app = app_name
            self.current_app_label.setText(f"Current App: {app_name}")
            
            # Update blocked apps from configuration if available
            if self.blocking_config_page:
                try:
                    self.blocked_apps = self.blocking_config_page.get_blocked_apps()
                except Exception as e:
                    print(f"⚠️ Error getting blocked apps: {e}")
                    self.blocked_apps = []
            
            # Debug output
            print(f"🔍 App changed to: {app_name}")
            print(f"🎯 Focus mode active: {self.focus_mode_active}")
            print(f"📋 Blocked apps: {len(self.blocked_apps)} loaded")
            
            # Only trigger alerts if focus mode is active
            if self.focus_mode_active:
                print(f"🎯 Focus mode is ACTIVE - checking for blocked apps...")
                try:
                    # Check if app is blocked (new blocking system)
                    if self.blocked_apps and app_name.lower() in [app.lower() for app in self.blocked_apps]:
                        print(f"🚫 {app_name} is BLOCKED - triggering roast!")
                        self._trigger_distraction_alert(app_name)
                    # Fallback to old allowed apps system
                    elif self.allowed_apps and is_disallowed(app_name, self.allowed_apps):
                        print(f"🚫 {app_name} is DISALLOWED - triggering roast!")
                        self._trigger_distraction_alert(app_name)
                    else:
                        print(f"✅ {app_name} is allowed")
                except Exception as e:
                    print(f"⚠️ Error checking app blocking: {e}")
            else:
                print(f"😌 Focus mode is INACTIVE - no alerts triggered")
            
            # Log activity
            try:
                is_blocked = (self.blocked_apps and app_name.lower() in [app.lower() for app in self.blocked_apps])
                is_disallowed_old = self.allowed_apps and is_disallowed(app_name, self.allowed_apps)
                is_productive = not (is_blocked or is_disallowed_old)
                log_activity(int(time.time()), app_name, is_productive)
            except Exception as e:
                print(f"⚠️ Error logging activity: {e}")
                
        except Exception as e:
            print(f"❌ Critical error in app change handler: {e}")
            # Don't let this crash the application

    def _trigger_distraction_alert(self, app_name: str) -> None:
        try:
            roasts = [
                f"Really? {app_name}? You're better than this.",
                "Back to work, procrastinator!",
                "Your future self is disappointed right now.",
                "Focus! You have goals to achieve.",
                "Stop the scroll, start the grind.",
                "Time to get back to what matters.",
                "Your dreams don't work unless you do.",
                "Discipline equals freedom. Choose wisely."
            ]
            roast = random.choice(roasts)
            self.motivation.setPlainText(roast)
            try:
                parent_window = self.window()
                if parent_window is not None:
                    parent_window.raise_()
                    parent_window.activateWindow()
                else:
                    parent_window = self
                msg = QtWidgets.QMessageBox(parent_window)
                msg.setIcon(QtWidgets.QMessageBox.Warning)
                msg.setWindowTitle("Procrastination Alert")
                msg.setText(f"{roast}\n\nYou just opened: {app_name}")
                msg.setStandardButtons(QtWidgets.QMessageBox.Ok)
                msg.setWindowModality(QtCore.Qt.ApplicationModal)
                msg.setWindowFlags(msg.windowFlags() | QtCore.Qt.WindowStaysOnTopHint)
                msg.raise_()
                msg.activateWindow()
                msg.exec_()
            except Exception as e:
                print(f"⚠️ Error showing procrastination popup: {e}")
            try:
                self.speech.say(roast)
            except Exception as e:
                print(f"⚠️ Error with speech: {e}")
        except Exception as e:
            print(f"⚠️ Error triggering distraction alert: {e}")
    def _update_stats(self) -> None:
        """Update statistics displayed on home page."""
        try:
            # Update streak info
            streak_info = get_streak_info()
            self.streak_label.setText(
                f"Current Streak: {streak_info['current_streak']} days | "
                f"Best: {streak_info['best_streak']} days | "
                f"Total Focus: {streak_info['total_focus_time'] // 60}h"
            )
            
            # Update today's stats
            today = time.time()
            today_start = int(today - (24 * 60 * 60))
            today_end = int(today)
            
            productive_minutes, total_minutes = get_daily_stats(today_start, today_end)
            distracted_minutes = max(0, total_minutes - productive_minutes)
            
            # Format time display
            if productive_minutes >= 60:
                focused_display = f"{productive_minutes // 60}h {productive_minutes % 60}m"
            else:
                focused_display = f"{productive_minutes}m"
            
            self.quick_stats.setText(
                f"Focused Today: {focused_display} | Distractions: {distracted_minutes}m"
            )

            # Update visual highlight + chips
            total_for_ratio = max(total_minutes, productive_minutes, 0)
            if total_for_ratio > 0:
                focus_ratio = int((productive_minutes / total_for_ratio) * 100)
            else:
                focus_ratio = 0
            self.focus_ratio_chip.setText(f"Focus: {focus_ratio}%")
            self.distraction_chip.setText(f"Distractions: {distracted_minutes}m")

            # Mood / highlight based on focus and streak
            if productive_minutes == 0:
                highlight_text = "Let's start your first focus block for today."
            elif focus_ratio >= 70:
                highlight_text = "Strong focus streak today. Keep going!"
            elif focus_ratio >= 40:
                highlight_text = "Decent focus so far, push a little more."
            else:
                highlight_text = "Rough day, but there's still time to turn it around."
            self.stats_highlight.setText(highlight_text)

            if streak_info["current_streak"] > 0:
                self.day_mood_chip.setText(
                    f"Streak: {streak_info['current_streak']} day(s) running"
                )
            else:
                self.day_mood_chip.setText("New day, new streak.")
        except Exception as e:
            print(f"⚠️ Error updating stats: {e}")
            # Fallback display
            self.quick_stats.setText("Focused Today: 0m | Distractions: 0m")
            self.focus_ratio_chip.setText("Focus: 0%")
            self.distraction_chip.setText("Distractions: 0m")
            self.stats_highlight.setText("Stats temporarily unavailable.")
            self.day_mood_chip.setText("Check back in a moment.")

    def _inspire(self):
        quotes = self._load_quotes()
        if quotes:
            text = random.choice(quotes).strip()
            self.motivation.setPlainText(text)
            self.speech.say(text)

    def _roast(self):
        roasts = [
            "Stop asking for roasts and start working!",
            "You want motivation? How about you motivate yourself!",
            "The only person stopping you is you. Get over it.",
            "Your excuses are getting old. Time for action.",
            "Stop being your own worst enemy.",
            "You have the power. Use it wisely.",
            "No more procrastination. No more excuses.",
            "Your potential is wasted on procrastination."
        ]
        roast = random.choice(roasts)
        self.motivation.setPlainText(roast)
        self.speech.say(roast)

    def _load_quotes(self) -> List[str]:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        path = os.path.join(base_dir, "data", "quotes.txt")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                return [l for l in f.readlines() if l.strip()]
        # Fallback dummy quotes
        return [
            "Discipline equals freedom.",
            "Future you is cheering for present you.",
            "Small steps beat no steps.",
        ]

    def set_allowed_apps(self, apps: List[str]) -> None:
        self.allowed_apps = [app.strip() for app in apps if app.strip()]
    
    def set_blocked_apps(self, apps: List[str]) -> None:
        """Set the list of blocked applications."""
        self.blocked_apps = [app.strip() for app in apps if app.strip()]
    
    def set_blocking_config_page(self, config_page) -> None:
        """Set reference to the blocking configuration page."""
        self.blocking_config_page = config_page
        # Load blocked apps from the configuration
        if config_page:
            self.blocked_apps = config_page.get_blocked_apps()
    
    def set_focus_mode_active(self, active: bool) -> None:
        """Enable or disable focus mode for app blocking."""
        self.focus_mode_active = active
        if active:
            print("🎯 Focus mode activated - app blocking enabled")
            print(f"📋 Blocked apps loaded: {len(self.blocked_apps)}")
            self.speech.say("Focus mode activated. Stay on task!")
        else:
            print("😌 Focus mode deactivated - app blocking disabled")
            self.speech.say("Focus mode deactivated. Take a break!")
    
    def _start_web_blocking(self):
        """Start blocking websites."""
        try:
            # Load blocked domains
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
            
            if not self.web_blocker.load_blocked_domains(domains_file):
                QtWidgets.QMessageBox.warning(self, "Web Blocking Error", 
                    "Failed to load blocked domains. Check if blocked_domains.txt exists.")
                return
            
            # Start blocking
            if self.web_blocker.start_blocking():
                self.web_blocking_status.setText("Status: Blocking Active")
                self.start_blocking_btn.setEnabled(False)
                self.stop_blocking_btn.setEnabled(True)
                self.speech.say("Website blocking activated. Stay focused!")
                
                # Show blocked domains
                status = self.web_blocker.get_status()
                QtWidgets.QMessageBox.information(self, "Web Blocking Started", 
                    f"Started blocking {status['blocked_domains_count']} domains:\n" +
                    "\n".join(status['blocked_domains'][:5]) + 
                    ("\n..." if len(status['blocked_domains']) > 5 else ""))
            else:
                QtWidgets.QMessageBox.warning(self, "Web Blocking Error", 
                    "Failed to start web blocking. Make sure you're running as administrator.")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Web Blocking Error", 
                f"Error starting web blocking: {str(e)}")
    
    def _stop_web_blocking(self):
        """Stop blocking websites."""
        try:
            if self.web_blocker.stop_blocking():
                self.web_blocking_status.setText("Status: Not Blocking")
                self.start_blocking_btn.setEnabled(True)
                self.stop_blocking_btn.setEnabled(False)
                self.speech.say("Website blocking deactivated.")
                QtWidgets.QMessageBox.information(self, "Web Blocking Stopped", 
                    "Website blocking has been stopped.")
            else:
                QtWidgets.QMessageBox.warning(self, "Web Blocking Error", 
                    "Failed to stop web blocking.")
        except Exception as e:
            QtWidgets.QMessageBox.critical(self, "Web Blocking Error", 
                f"Error stopping web blocking: {str(e)}")


class FocusPage(QtWidgets.QWidget):
    def __init__(self, pomodoro: PomodoroController, parent=None):
        super().__init__(parent)
        self.pomodoro = pomodoro
        
        # Helper function to load icons
        def load_icon(icon_name: str) -> QtGui.QIcon:
            """Load icon from assets/icons folder with fallback."""
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
            if os.path.exists(icon_path):
                icon = QtGui.QIcon(icon_path)
                if not icon.isNull():
                    return icon
            return QtGui.QIcon()
        
        # Helper function to create title with icon
        def create_title_with_icon(text: str, icon_name: str, object_name: str = "H1"):
            """Create a horizontal layout with icon and title."""
            title_layout = QtWidgets.QHBoxLayout()
            title_layout.setContentsMargins(0, 0, 0, 0)
            title_layout.setSpacing(12)
            
            icon_label = QtWidgets.QLabel()
            icon = load_icon(icon_name)
            if not icon.isNull():
                icon_label.setPixmap(icon.pixmap(28, 28))
            icon_label.setFixedSize(28, 28)
            title_layout.addWidget(icon_label)
            
            title = QtWidgets.QLabel(text)
            title.setObjectName(object_name)
            title_layout.addWidget(title)
            title_layout.addStretch()
            
            container = QtWidgets.QWidget()
            container.setLayout(title_layout)
            return container
        
        # Main layout with proper spacing
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)

        title_container = create_title_with_icon("Focus Mode", "focus", "H1")
        main_layout.addWidget(title_container)

        # Timer controls - clean horizontal layout
        controls_card = CardWidget()
        controls_layout = QtWidgets.QHBoxLayout(controls_card)
        controls_layout.setContentsMargins(20, 20, 20, 20)
        controls_layout.setSpacing(16)
        
        session_label = QtWidgets.QLabel("Session:")
        session_label.setObjectName("StatsLabel")
        self.session_spin = QtWidgets.QSpinBox()
        self.session_spin.setRange(MIN_SESSION_DURATION, MAX_SESSION_DURATION)
        self.session_spin.setValue(DEFAULT_SESSION_DURATION)
        self.session_spin.setSuffix(" min")
        self.session_spin.setMinimumWidth(100)
        
        break_label = QtWidgets.QLabel("Break:")
        break_label.setObjectName("StatsLabel")
        self.break_spin = QtWidgets.QSpinBox()
        self.break_spin.setRange(MIN_BREAK_DURATION, MAX_BREAK_DURATION)
        self.break_spin.setValue(DEFAULT_BREAK_DURATION)
        self.break_spin.setSuffix(" min")
        self.break_spin.setMinimumWidth(100)
        
        controls_layout.addWidget(session_label)
        controls_layout.addWidget(self.session_spin)
        controls_layout.addWidget(break_label)
        controls_layout.addWidget(self.break_spin)
        controls_layout.addStretch()
        
        main_layout.addWidget(controls_card)

        # Hero layout: timer + supporting insights
        hero_section = QtWidgets.QHBoxLayout()
        hero_section.setContentsMargins(0, 0, 0, 0)
        hero_section.setSpacing(24)
        
        # Timer display - elevated hero card
        timer_card = CardWidget()
        timer_card.setObjectName("FocusHeroCard")
        timer_layout = QtWidgets.QVBoxLayout(timer_card)
        timer_layout.setContentsMargins(40, 40, 40, 40)
        timer_layout.setSpacing(18)
        
        self.time_label = QtWidgets.QLabel("25:00")
        self.time_label.setObjectName("Timer")
        self.time_label.setAlignment(QtCore.Qt.AlignCenter)
        
        self.phase_label = QtWidgets.QLabel("Focus")
        self.phase_label.setObjectName("Badge")
        self.phase_label.setAlignment(QtCore.Qt.AlignCenter)
        
        self.blocking_status = QtWidgets.QLabel("Blocking: Inactive")
        self.blocking_status.setObjectName("StatusLabel")
        self.blocking_status.setAlignment(QtCore.Qt.AlignCenter)
        
        self.session_context_label = QtWidgets.QLabel("Stay focused — next break in 5 min")
        self.session_context_label.setObjectName("Microcopy")
        self.session_context_label.setAlignment(QtCore.Qt.AlignCenter)
        
        timer_layout.addWidget(self.time_label)
        timer_layout.addWidget(self.phase_label)
        timer_layout.addWidget(self.blocking_status)
        timer_layout.addWidget(self.session_context_label)
        
        # Decorative progress dots
        progress_row = QtWidgets.QHBoxLayout()
        progress_row.setContentsMargins(0, 0, 0, 0)
        progress_row.setSpacing(10)
        self.progress_dots = []
        for _ in range(3):
            dot = QtWidgets.QFrame()
            dot.setObjectName("FocusProgressDot")
            dot.setFixedSize(18, 18)
            dot.setStyleSheet("background: #FFE5D4; border-radius: 9px; border: none;")
            self.progress_dots.append(dot)
            progress_row.addWidget(dot)
        progress_row.addStretch()
        timer_layout.addLayout(progress_row)
        
        hero_section.addWidget(timer_card, 2)
        
        # Insights column with stats + tips
        insights_column = QtWidgets.QVBoxLayout()
        insights_column.setContentsMargins(0, 0, 0, 0)
        insights_column.setSpacing(16)
        
        stats_card = CardWidget()
        stats_card.setObjectName("FocusStatsCard")
        stats_layout = QtWidgets.QGridLayout(stats_card)
        stats_layout.setContentsMargins(20, 20, 20, 20)
        stats_layout.setSpacing(12)
        
        self.metric_labels = {}
        metric_info = [
            ("Session Length", f"{DEFAULT_SESSION_DURATION} min", "session"),
            ("Break Length", f"{DEFAULT_BREAK_DURATION} min", "break"),
            ("Sessions Complete", "0", "completed")
        ]
        for row, (label, value, key) in enumerate(metric_info):
            caption = QtWidgets.QLabel(label)
            caption.setObjectName("StatsLabel")
            stats_layout.addWidget(caption, row, 0)
            
            value_label = QtWidgets.QLabel(value)
            value_label.setObjectName("MetricValue")
            stats_layout.addWidget(value_label, row, 1)
            self.metric_labels[key] = value_label
        
        insights_column.addWidget(stats_card)
        
        focus_tip_card = CardWidget()
        focus_tip_card.setObjectName("FocusSupportCard")
        tip_layout = QtWidgets.QVBoxLayout(focus_tip_card)
        tip_layout.setContentsMargins(20, 20, 20, 20)
        tip_layout.setSpacing(8)
        
        tip_title = QtWidgets.QLabel("Deep Work Reminder")
        tip_title.setObjectName("H2")
        tip_layout.addWidget(tip_title)
        
        self.focus_tip = QtWidgets.QLabel(
            "Silence notifications, sip some water, and use Inspire/ Roast buttons if you need a mood shift."
        )
        self.focus_tip.setWordWrap(True)
        self.focus_tip.setObjectName("Microcopy")
        tip_layout.addWidget(self.focus_tip)
        
        insights_column.addWidget(focus_tip_card)
        
        hero_section.addLayout(insights_column, 1)
        main_layout.addLayout(hero_section)
        
        self.completed_sessions = 0

        # Control buttons - clean and equally sized
        btn_container = QtWidgets.QWidget()
        btns = QtWidgets.QHBoxLayout(btn_container)
        btns.setContentsMargins(0, 0, 0, 0)
        btns.setSpacing(12)
        
        self.start_btn = QtWidgets.QPushButton("Start")
        self.start_btn.setMinimumWidth(120)
        self.pause_btn = QtWidgets.QPushButton("Pause")
        self.pause_btn.setMinimumWidth(120)
        self.reset_btn = QtWidgets.QPushButton("Reset")
        self.reset_btn.setMinimumWidth(120)
        
        btns.addWidget(self.start_btn)
        btns.addWidget(self.pause_btn)
        btns.addWidget(self.reset_btn)
        
        main_layout.addWidget(btn_container, alignment=QtCore.Qt.AlignCenter)
        main_layout.addStretch()

        # Connections
        self.start_btn.clicked.connect(self._start)
        self.pause_btn.clicked.connect(self.pomodoro.pause)
        self.reset_btn.clicked.connect(self._handle_reset)
        self.session_spin.valueChanged.connect(self._update_durations)
        self.break_spin.valueChanged.connect(self._update_durations)
        self.pomodoro.tick.connect(self._on_tick)
        self.pomodoro.phase_changed.connect(self._on_phase)
        self.pomodoro.completed.connect(self._on_completed)
        self.pomodoro.blocking_started.connect(self._on_blocking_started)
        self.pomodoro.blocking_stopped.connect(self._on_blocking_stopped)

        # Initialize
        self._update_durations()
        self._on_tick(self.pomodoro.session_seconds)
        self._refresh_metrics()
        self._update_progress_dots(1)

    def _format(self, seconds: int) -> str:
        seconds = max(0, seconds)
        m, s = divmod(seconds, 60)
        return f"{m:02d}:{s:02d}"

    def _update_durations(self):
        self.pomodoro.set_durations(self.session_spin.value(), self.break_spin.value())
        self._on_tick(self.pomodoro.remaining_seconds or self.pomodoro.session_seconds)
        self._refresh_metrics()

    def _start(self):
        self.pomodoro.start()

    def _handle_reset(self):
        self.pomodoro.reset()
        self.completed_sessions = 0
        self._refresh_metrics()
        self._update_progress_dots(1)
        self.session_context_label.setText("Ready for a fresh focus session.")

    def _on_tick(self, remaining: int):
        self.time_label.setText(self._format(remaining))
        minutes = max(0, remaining // 60)
        seconds = max(0, remaining % 60)
        self.session_context_label.setText(f"{minutes:02d}:{seconds:02d} remaining in this phase")

    def _on_phase(self, phase: str):
        self.phase_label.setText(phase)
        helper_text = "Stretch and hydrate during breaks." if phase == "Break" else "Silence distractions for deep focus."
        self.session_context_label.setText(helper_text)

    def _on_completed(self, next_phase: str):
        # Check for achievements
        unlocked = check_achievements()
        if unlocked:
            # Show achievement notifications
            self._show_achievement_notifications(unlocked)
        if next_phase == "Break":
            self.completed_sessions += 1
            self._refresh_metrics()
            active = min(len(self.progress_dots), (self.completed_sessions % (len(self.progress_dots) or 1)) + 1)
            self._update_progress_dots(active)
    
    def _on_blocking_started(self):
        """Update UI when blocking starts."""
        # Check what's actually working
        status_parts = []
        
        # Check if website blocking is working
        if self.pomodoro.web_blocker and self.pomodoro.web_blocker._is_admin():
            status_parts.append("Web")
        else:
            status_parts.append("Web(Admin)")
        
        # App blocking should always work
        status_parts.append("App")
        
        status_text = f"Blocking: {'+'.join(status_parts)}"
        self.blocking_status.setText(status_text)
        self.blocking_status.setStyleSheet("color: #2B8BFF; font-weight: 600;")
    
    def _on_blocking_stopped(self):
        """Update UI when blocking stops."""
        self.blocking_status.setText("Blocking: Inactive")
        self.blocking_status.setStyleSheet("color: #9CA3AF; font-weight: 500;")
    
    def _refresh_metrics(self):
        if not hasattr(self, "metric_labels"):
            return
        if "session" in self.metric_labels:
            self.metric_labels["session"].setText(f"{self.session_spin.value()} min")
        if "break" in self.metric_labels:
            self.metric_labels["break"].setText(f"{self.break_spin.value()} min")
        if "completed" in self.metric_labels:
            self.metric_labels["completed"].setText(str(self.completed_sessions))

    def _update_progress_dots(self, active_count: int):
        if not hasattr(self, "progress_dots"):
            return
        for index, dot in enumerate(self.progress_dots):
            if index < active_count:
                dot.setStyleSheet("background: #FF8C42; border-radius: 9px; border: none;")
            else:
                dot.setStyleSheet("background: #FFE5D4; border-radius: 9px; border: none;")

    def _show_achievement_notifications(self, achievements: List[str]):
        """Show notifications for unlocked achievements."""
        if not achievements:
            return
        
        # Get achievement descriptions
        all_achievements = get_achievements()
        achievement_dict = {a['name']: a['description'] for a in all_achievements}
        
        # Show notification for each achievement
        for achievement_name in achievements:
            description = achievement_dict.get(achievement_name, "Achievement unlocked!")
            
            # Create a custom notification dialog
            msg = QtWidgets.QMessageBox(self)
            msg.setWindowTitle("🏆 Achievement Unlocked!")
            msg.setText(f"<h2>🏆 {achievement_name}</h2>")
            msg.setInformativeText(f"<p>{description}</p>")
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.setStandardButtons(QtWidgets.QMessageBox.Ok)
            
            # Message box styling handled by QSS
            
            # Show notification (non-blocking after first one)
            if achievement_name == achievements[0]:
                msg.exec_()
            else:
                # For multiple achievements, show them sequentially
                QtCore.QTimer.singleShot(500, lambda a=achievement_name, d=description: 
                    self._show_single_achievement(a, d))
        
        # Also speak the achievement
        if self.pomodoro.speech:
            self.pomodoro.speech.say(f"Achievement unlocked: {achievements[0]}")
    
    def _show_single_achievement(self, name: str, description: str):
        """Show a single achievement notification."""
        msg = QtWidgets.QMessageBox(self)
        msg.setWindowTitle("🏆 Achievement Unlocked!")
        msg.setText(f"<h2>🏆 {name}</h2>")
        msg.setInformativeText(f"<p>{description}</p>")
        msg.setIcon(QtWidgets.QMessageBox.Information)
        # Message box styling handled by QSS
        msg.exec_()


class AnalyticsPage(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Helper function to load icons
        def load_icon(icon_name: str) -> QtGui.QIcon:
            """Load icon from assets/icons folder with fallback."""
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
            if os.path.exists(icon_path):
                icon = QtGui.QIcon(icon_path)
                if not icon.isNull():
                    return icon
            return QtGui.QIcon()
        
        # Helper function to create title with icon
        def create_title_with_icon(text: str, icon_name: str, object_name: str = "H1"):
            """Create a horizontal layout with icon and title."""
            title_layout = QtWidgets.QHBoxLayout()
            title_layout.setContentsMargins(0, 0, 0, 0)
            title_layout.setSpacing(12)
            
            icon_label = QtWidgets.QLabel()
            icon = load_icon(icon_name)
            if not icon.isNull():
                icon_label.setPixmap(icon.pixmap(28, 28))
            icon_label.setFixedSize(28, 28)
            title_layout.addWidget(icon_label)
            
            title = QtWidgets.QLabel(text)
            title.setObjectName(object_name)
            title_layout.addWidget(title)
            title_layout.addStretch()
            
            container = QtWidgets.QWidget()
            container.setLayout(title_layout)
            return container
        
        # Main layout with proper spacing
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)

        title_container = create_title_with_icon("Analytics", "analytics", "H1")
        main_layout.addWidget(title_container)

        # Summary highlights
        summary_container = QtWidgets.QWidget()
        summary_layout = QtWidgets.QHBoxLayout(summary_container)
        summary_layout.setContentsMargins(0, 0, 0, 0)
        summary_layout.setSpacing(16)
        
        self.summary_labels = {}
        summary_config = [
            ("Focus Minutes", "focus", "timer"),
            ("Distracted Minutes", "distracted", "flame"),
            ("Current Streak", "streak", "trending")
        ]
        for title, key, icon_name in summary_config:
            card = CardWidget()
            card.setObjectName("AnalyticsSummaryCard")
            card_layout = QtWidgets.QVBoxLayout(card)
            card_layout.setContentsMargins(20, 20, 20, 20)
            card_layout.setSpacing(6)
            
            header = QtWidgets.QHBoxLayout()
            header.setContentsMargins(0, 0, 0, 0)
            header.setSpacing(8)
            icon_label = QtWidgets.QLabel()
            icon = load_icon(icon_name)
            if not icon.isNull():
                icon_label.setPixmap(icon.pixmap(20, 20))
            icon_label.setFixedSize(20, 20)
            header.addWidget(icon_label)
            
            title_label = QtWidgets.QLabel(title)
            title_label.setObjectName("StatsLabel")
            header.addWidget(title_label)
            header.addStretch()
            card_layout.addLayout(header)
            
            value_label = QtWidgets.QLabel("--")
            value_label.setObjectName("MetricValue")
            card_layout.addWidget(value_label)
            
            self.summary_labels[key] = value_label
            summary_layout.addWidget(card)
        
        main_layout.addWidget(summary_container)

        # Chart container card
        chart_card = CardWidget()
        chart_card.setObjectName("AnalyticsChartCard")
        chart_layout = QtWidgets.QVBoxLayout(chart_card)
        chart_layout.setContentsMargins(20, 20, 20, 20)
        chart_layout.setSpacing(16)

        # Chart tabs - flat design
        self.tab_widget = QtWidgets.QTabWidget()
        chart_layout.addWidget(self.tab_widget)

        # Daily productivity chart
        self.daily_chart = ProductivityChart(self, width=8, height=4)
        daily_tab = QtWidgets.QWidget()
        daily_layout = QtWidgets.QVBoxLayout(daily_tab)
        daily_layout.setContentsMargins(0, 0, 0, 0)
        daily_layout.addWidget(self.daily_chart)
        self.tab_widget.addTab(daily_tab, "Daily Overview")

        # Weekly trend chart
        self.weekly_chart = ProductivityChart(self, width=8, height=4)
        weekly_tab = QtWidgets.QWidget()
        weekly_layout = QtWidgets.QVBoxLayout(weekly_tab)
        weekly_layout.setContentsMargins(0, 0, 0, 0)
        weekly_layout.addWidget(self.weekly_chart)
        self.tab_widget.addTab(weekly_tab, "Weekly Trend")

        # Today's pie chart
        self.pie_chart = ProductivityChart(self, width=6, height=4)
        pie_tab = QtWidgets.QWidget()
        pie_layout = QtWidgets.QVBoxLayout(pie_tab)
        pie_layout.setContentsMargins(0, 0, 0, 0)
        pie_layout.addWidget(self.pie_chart)
        self.tab_widget.addTab(pie_tab, "Today's Activity")

        main_layout.addWidget(chart_card)

        # Refresh button
        refresh_btn = QtWidgets.QPushButton("Refresh Charts")
        refresh_btn.clicked.connect(self._refresh_charts)
        refresh_btn.setMinimumWidth(150)
        main_layout.addWidget(refresh_btn, alignment=QtCore.Qt.AlignLeft)

        # Initial chart load
        self._refresh_charts()

    def _refresh_charts(self):
        self.daily_chart.plot_daily_productivity(7)
        self.weekly_chart.plot_weekly_trend()
        self.pie_chart.plot_pie_chart()
        self._update_summary_cards()

    def _update_summary_cards(self):
        if not hasattr(self, "summary_labels"):
            return
        today = datetime.now()
        start_ts = int(today.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
        end_ts = int(today.replace(hour=23, minute=59, second=59, microsecond=999999).timestamp())
        focus_minutes, total_minutes = get_daily_stats(start_ts, end_ts)
        distracted_minutes = max(0, total_minutes - focus_minutes)
        if "focus" in self.summary_labels:
            self.summary_labels["focus"].setText(f"{focus_minutes} min")
        if "distracted" in self.summary_labels:
            self.summary_labels["distracted"].setText(f"{distracted_minutes} min")
        if "streak" in self.summary_labels:
            streak_info = get_streak_info()
            current = streak_info.get("current_streak", 0) if isinstance(streak_info, dict) else 0
            self.summary_labels["streak"].setText(f"{current} days")


class SettingsPage(QtWidgets.QWidget):
    def __init__(self, home_page=None, main_window=None, parent=None):
        super().__init__(parent)
        self.home_page = home_page
        self.main_window = main_window
        
        # Helper function to load icons
        def load_icon(icon_name: str) -> QtGui.QIcon:
            """Load icon from assets/icons folder with fallback."""
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
            if os.path.exists(icon_path):
                icon = QtGui.QIcon(icon_path)
                if not icon.isNull():
                    return icon
            return QtGui.QIcon()
        
        # Helper function to create title with icon
        def create_title_with_icon(text: str, icon_name: str, object_name: str = "H1"):
            """Create a horizontal layout with icon and title."""
            title_layout = QtWidgets.QHBoxLayout()
            title_layout.setContentsMargins(0, 0, 0, 0)
            title_layout.setSpacing(12)
            
            icon_label = QtWidgets.QLabel()
            icon = load_icon(icon_name)
            if not icon.isNull():
                icon_label.setPixmap(icon.pixmap(28, 28))
            icon_label.setFixedSize(28, 28)
            title_layout.addWidget(icon_label)
            
            title = QtWidgets.QLabel(text)
            title.setObjectName(object_name)
            title_layout.addWidget(title)
            title_layout.addStretch()
            
            container = QtWidgets.QWidget()
            container.setLayout(title_layout)
            return container
        
        # Main layout with proper spacing
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)
        
        title_container = create_title_with_icon("Settings", "settings", "H1")
        main_layout.addWidget(title_container)

        # Two column layout for sections
        content_layout = QtWidgets.QHBoxLayout()
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(24)
        main_layout.addLayout(content_layout)
        
        left_column = QtWidgets.QVBoxLayout()
        left_column.setSpacing(24)
        right_column = QtWidgets.QVBoxLayout()
        right_column.setSpacing(24)
        content_layout.addLayout(left_column, 1)
        content_layout.addLayout(right_column, 1)
        
        # Allowed apps section
        apps_card = CardWidget()
        apps_card.setObjectName("SettingsSection")
        apps_layout = QtWidgets.QVBoxLayout(apps_card)
        apps_layout.setContentsMargins(20, 20, 20, 20)
        apps_layout.setSpacing(12)
        
        apps_label = QtWidgets.QLabel("Allowed Apps")
        apps_label.setObjectName("H2")
        apps_layout.addWidget(apps_label)
        
        self.allowed_apps = QtWidgets.QTextEdit()
        self.allowed_apps.setPlaceholderText(
            "Enter allowed apps (one per line):\ne.g., code.exe\npycharm64.exe\nchrome.exe"
        )
        self.allowed_apps.setMaximumHeight(120)
        apps_layout.addWidget(self.allowed_apps)
        
        apps_hint = QtWidgets.QLabel("These apps stay whitelisted even when blocking is active.")
        apps_hint.setObjectName("Microcopy")
        apps_layout.addWidget(apps_hint)
        
        left_column.addWidget(apps_card)
        
        # Voice & reminders section
        voice_card = CardWidget()
        voice_card.setObjectName("SettingsSection")
        voice_layout = QtWidgets.QVBoxLayout(voice_card)
        voice_layout.setContentsMargins(20, 20, 20, 20)
        voice_layout.setSpacing(10)
        
        voice_title = QtWidgets.QLabel("Voice & Reminders")
        voice_title.setObjectName("H2")
        voice_layout.addWidget(voice_title)
        
        self.voice_enabled = QtWidgets.QCheckBox("Enable motivational voice alerts")
        voice_layout.addWidget(self.voice_enabled)
        
        voice_note = QtWidgets.QLabel("Keeps you encouraged at the end of every session.")
        voice_note.setObjectName("Microcopy")
        voice_layout.addWidget(voice_note)
        
        left_column.addWidget(voice_card)
        
        # Monitoring controls
        monitor_card = CardWidget()
        monitor_card.setObjectName("SettingsSection")
        monitor_layout = QtWidgets.QVBoxLayout(monitor_card)
        monitor_layout.setContentsMargins(20, 20, 20, 20)
        monitor_layout.setSpacing(10)
        
        monitor_title = QtWidgets.QLabel("Monitoring Controls")
        monitor_title.setObjectName("H2")
        monitor_layout.addWidget(monitor_title)
        
        self.monitoring_enabled = QtWidgets.QCheckBox("Enable active app monitoring")
        monitor_layout.addWidget(self.monitoring_enabled)
        
        monitor_copy = QtWidgets.QLabel("Tracks your current app to log distractions and achievements.")
        monitor_copy.setObjectName("Microcopy")
        monitor_layout.addWidget(monitor_copy)
        
        self.webcam_enabled = QtWidgets.QCheckBox("Enable webcam monitoring (drowsiness)")
        self.webcam_enabled.stateChanged.connect(self._on_webcam_toggled)
        monitor_layout.addWidget(self.webcam_enabled)
        
        webcam_copy = QtWidgets.QLabel("Requires webcam permission. Use when you need posture coaching.")
        webcam_copy.setWordWrap(True)
        webcam_copy.setObjectName("Microcopy")
        monitor_layout.addWidget(webcam_copy)
        
        right_column.addWidget(monitor_card)
        
        # System & personalization card
        system_card = CardWidget()
        system_card.setObjectName("SettingsSection")
        system_layout = QtWidgets.QVBoxLayout(system_card)
        system_layout.setContentsMargins(20, 20, 20, 20)
        system_layout.setSpacing(10)
        
        system_title = QtWidgets.QLabel("Personalization")
        system_title.setObjectName("H2")
        system_layout.addWidget(system_title)
        
        theme_hint = QtWidgets.QLabel(
            "Use the theme toggle in the toolbar to switch between dark and light palettes."
        )
        theme_hint.setWordWrap(True)
        theme_hint.setObjectName("Microcopy")
        system_layout.addWidget(theme_hint)
        
        quick_tips = QtWidgets.QLabel("Tip: Review the Blocking page presets to keep categories aligned.")
        quick_tips.setWordWrap(True)
        quick_tips.setObjectName("Microcopy")
        system_layout.addWidget(quick_tips)
        
        right_column.addWidget(system_card)
        
        # Save button
        save_btn = QtWidgets.QPushButton("Save Settings")
        save_btn.clicked.connect(self._save_settings)
        save_btn.setMinimumWidth(150)
        main_layout.addWidget(save_btn, alignment=QtCore.Qt.AlignLeft)
        
        main_layout.addStretch()
        
        # Load settings on init
        self._load_settings()

    def _load_settings(self):
        """Load settings from config file."""
        try:
            config = ConfigManager.load_config()
            
            # Load allowed apps
            allowed_apps = config.get("allowed_apps", [])
            self.allowed_apps.setPlainText("\n".join(allowed_apps))
            
            # Load checkboxes
            self.voice_enabled.setChecked(config.get("voice_enabled", True))
            self.monitoring_enabled.setChecked(config.get("monitoring_enabled", True))
            self.webcam_enabled.setChecked(config.get("webcam_enabled", False))
            
            # Update home page
            if self.home_page:
                self.home_page.set_allowed_apps(allowed_apps)
            
            # Apply settings immediately
            self._apply_settings()
            
        except Exception as e:
            print(f"⚠️ Error loading settings: {e}")

    def _apply_settings(self):
        """Apply current settings without saving."""
        # Update voice service - store setting for later checks
        if self.main_window and self.main_window.speech:
            # Store voice enabled state in speech service
            self.main_window.speech._voice_enabled = self.voice_enabled.isChecked()
        
        # Update app monitoring
        if self.home_page and self.home_page.app_monitor:
            if self.monitoring_enabled.isChecked():
                if not self.home_page.app_monitor._thread or not self.home_page.app_monitor._thread.is_alive():
                    self.home_page.app_monitor.start()
            else:
                self.home_page.app_monitor.stop()
        
        # Update webcam monitoring
        if self.main_window:
            if self.webcam_enabled.isChecked():
                if self.main_window.webcam_monitor:
                    self.main_window.webcam_monitor.start()
            else:
                if self.main_window.webcam_monitor:
                    self.main_window.webcam_monitor.stop()

    def _on_webcam_toggled(self, state):
        """Handle webcam monitoring toggle."""
        if self.main_window and self.main_window.webcam_monitor:
            if state == QtCore.Qt.Checked:
                self.main_window.webcam_monitor.start()
                print("✅ Webcam monitoring started")
            else:
                self.main_window.webcam_monitor.stop()
                print("⏹️ Webcam monitoring stopped")

    def _save_settings(self):
        """Save the current settings."""
        try:
            # Get allowed apps from text edit
            allowed_apps_text = self.allowed_apps.toPlainText()
            allowed_apps_list = [app.strip() for app in allowed_apps_text.split('\n') if app.strip()]
            
            # Prepare config updates
            config_updates = {
                "allowed_apps": allowed_apps_list,
                "voice_enabled": self.voice_enabled.isChecked(),
                "monitoring_enabled": self.monitoring_enabled.isChecked(),
                "webcam_enabled": self.webcam_enabled.isChecked()
            }
            
            # Save to config file
            if ConfigManager.update(config_updates):
                # Update the home page with new allowed apps
                if self.home_page:
                    self.home_page.set_allowed_apps(allowed_apps_list)
                
                # Apply settings
                self._apply_settings()
                
                print(f"✅ Settings saved: {len(allowed_apps_list)} allowed apps")
                QtWidgets.QMessageBox.information(self, "Settings Saved", 
                    "Settings have been saved successfully!")
            else:
                QtWidgets.QMessageBox.warning(self, "Settings Error", 
                    "Failed to save settings. Check console for errors.")
                
        except Exception as e:
            print(f"❌ Error saving settings: {e}")
            QtWidgets.QMessageBox.critical(self, "Settings Error", 
                f"Error saving settings: {str(e)}")


class AchievementsPage(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        # Main layout with proper spacing
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setContentsMargins(32, 32, 32, 32)
        main_layout.setSpacing(24)

        title_container = self._create_title_with_icon("Achievements", "achievements", "H1")
        main_layout.addWidget(title_container)

        # Scroll area for achievements
        scroll_area = QtWidgets.QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QtWidgets.QFrame.NoFrame)
        scroll_area.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        
        # Achievements container
        achievements_container = QtWidgets.QWidget()
        self.achievements_layout = QtWidgets.QGridLayout(achievements_container)
        self.achievements_layout.setContentsMargins(0, 0, 0, 0)
        self.achievements_layout.setSpacing(16)
        
        scroll_area.setWidget(achievements_container)
        main_layout.addWidget(scroll_area)
        
        # Refresh button
        refresh_btn = QtWidgets.QPushButton("Refresh Achievements")
        refresh_btn.clicked.connect(self._refresh_achievements)
        refresh_btn.setMinimumWidth(150)
        main_layout.addWidget(refresh_btn, alignment=QtCore.Qt.AlignLeft)
        
        self._refresh_achievements()
    
    def _load_icon(self, icon_name: str) -> QtGui.QIcon:
        """Load icon from assets/icons folder with fallback."""
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
        if os.path.exists(icon_path):
            icon = QtGui.QIcon(icon_path)
            if not icon.isNull():
                return icon
        return QtGui.QIcon()
    
    def _create_title_with_icon(self, text: str, icon_name: str, object_name: str = "H1"):
        """Create a horizontal layout with icon and title."""
        title_layout = QtWidgets.QHBoxLayout()
        title_layout.setContentsMargins(0, 0, 0, 0)
        title_layout.setSpacing(12)
        
        icon_label = QtWidgets.QLabel()
        icon = self._load_icon(icon_name)
        if not icon.isNull():
            icon_label.setPixmap(icon.pixmap(28, 28))
        icon_label.setFixedSize(28, 28)
        title_layout.addWidget(icon_label)
        
        title = QtWidgets.QLabel(text)
        title.setObjectName(object_name)
        title_layout.addWidget(title)
        title_layout.addStretch()
        
        container = QtWidgets.QWidget()
        container.setLayout(title_layout)
        return container

    def _refresh_achievements(self):
        # Clear existing achievements
        for i in reversed(range(self.achievements_layout.count())): 
            item = self.achievements_layout.itemAt(i)
            if item:
                widget = item.widget()
                if widget:
                    widget.setParent(None)
        
        achievements = get_achievements()
        
        # Map achievement names to icons
        achievement_icons = {
            "First Focus": "trophy",
            "Streak Master": "flame",
            "Week Warrior": "trending",
            "Deep Worker": "focus",
            "Night Owl": "timer",
            "Early Bird": "timer",
            "Consistency King": "trophy",
            "Productivity Pro": "chart",
            "Distraction Destroyer": "shield",
            "Focus Legend": "trophy"
        }
        
        for i, achievement in enumerate(achievements):
            # Create achievement card
            card = QtWidgets.QFrame()
            card.setObjectName("AchievementCard" if achievement['unlocked'] else "AchievementCardLocked")
            card.setFixedWidth(280)
            
            card_layout = QtWidgets.QVBoxLayout(card)
            card_layout.setContentsMargins(20, 20, 20, 20)
            card_layout.setSpacing(12)
            
            # Achievement icon and name header
            header_layout = QtWidgets.QHBoxLayout()
            header_layout.setContentsMargins(0, 0, 0, 0)
            header_layout.setSpacing(12)
            
            # Achievement icon
            icon_name = achievement_icons.get(achievement['name'], "trophy")
            icon_label = QtWidgets.QLabel()
            icon = self._load_icon(icon_name)
            if not icon.isNull():
                icon_size = 48 if achievement['unlocked'] else 40
                icon_label.setPixmap(icon.pixmap(icon_size, icon_size))
                icon_label.setFixedSize(icon_size, icon_size)
                if not achievement['unlocked']:
                    # Make locked icons slightly transparent
                    icon_label.setStyleSheet("opacity: 0.5;")
            else:
                icon_label.setFixedSize(48, 48)
            header_layout.addWidget(icon_label)
            
            # Achievement name
            name_label = QtWidgets.QLabel(achievement['name'])
            name_label.setObjectName("AchievementName")
            name_label.setWordWrap(True)
            header_layout.addWidget(name_label, 1)
            header_layout.addStretch()
            
            card_layout.addLayout(header_layout)
            
            # Achievement description
            desc_label = QtWidgets.QLabel(achievement['description'])
            desc_label.setObjectName("AchievementDesc")
            desc_label.setWordWrap(True)
            card_layout.addWidget(desc_label)
            
            # Unlock date if unlocked
            if achievement['unlocked'] and achievement['unlocked_date']:
                date_label = QtWidgets.QLabel(f"Unlocked: {achievement['unlocked_date']}")
                date_label.setObjectName("AchievementDate")
                card_layout.addWidget(date_label)
            
            card_layout.addStretch()
            
            # Add to grid (3 columns)
            row = i // 3
            col = i % 3
            self.achievements_layout.addWidget(card, row, col)


class MainWindow(QtWidgets.QMainWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        self.setWindowTitle("APC - Anti-Procrastination Companion")
        self.resize(WINDOW_WIDTH, WINDOW_HEIGHT)

        # Central layout split: sidebar + pages
        central = QtWidgets.QWidget()
        self.setCentralWidget(central)
        hbox = QtWidgets.QHBoxLayout(central)

        # Sidebar - Clean and minimal
        sidebar = QtWidgets.QFrame()
        sidebar.setObjectName("Sidebar")
        sidebar.setFixedWidth(200)
        side_layout = QtWidgets.QVBoxLayout(sidebar)
        side_layout.setContentsMargins(0, 0, 0, 0)
        side_layout.setSpacing(4)

        # App logo/title
        logo = QtWidgets.QLabel("APC")
        logo.setObjectName("Logo")
        side_layout.addWidget(logo)

        # Helper function to load icons
        def load_icon(icon_name: str) -> QtGui.QIcon:
            """Load icon from assets/icons folder with fallback."""
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            icon_path = os.path.join(base_dir, "assets", "icons", f"{icon_name}.svg")
            if os.path.exists(icon_path):
                icon = QtGui.QIcon(icon_path)
                if not icon.isNull():
                    print(f"✅ Icon loaded: {icon_name}.svg")
                    return icon
                else:
                    print(f"⚠️ Icon file exists but failed to load: {icon_name}.svg")
            else:
                print(f"⚠️ Icon not found: {icon_path}")
            return QtGui.QIcon()

        # Navigation buttons with icons
        self.btn_home = SidebarButton("Home", load_icon("home"))
        self.btn_home.setObjectName("SidebarButton")
        self.btn_focus = SidebarButton("Focus Mode", load_icon("focus"))
        self.btn_focus.setObjectName("SidebarButton")
        self.btn_analytics = SidebarButton("Analytics", load_icon("analytics"))
        self.btn_analytics.setObjectName("SidebarButton")
        self.btn_blocking = SidebarButton("Blocking", load_icon("blocking"))
        self.btn_blocking.setObjectName("SidebarButton")
        self.btn_settings = SidebarButton("Settings", load_icon("settings"))
        self.btn_settings.setObjectName("SidebarButton")
        self.btn_achievements = SidebarButton("Achievements", load_icon("achievements"))
        self.btn_achievements.setObjectName("SidebarButton")
        
        for b in [self.btn_home, self.btn_focus, self.btn_analytics, self.btn_blocking, self.btn_settings, self.btn_achievements]:
            side_layout.addWidget(b)
        side_layout.addStretch()

        hbox.addWidget(sidebar)

        # Initialize services
        self.speech = SpeechService()
        self.web_blocker = WebBlocker()
        self.app_monitor = ActiveAppMonitor(lambda x: None)  # Will be set by HomePage
        self.webcam_monitor = DrowsinessMonitor(lambda: self._on_drowsiness())
        
        # Initialize pages in correct order
        self.pages = QtWidgets.QStackedWidget()
        
        # Create blocking config page first (needed for pomodoro)
        self.page_blocking = BlockingConfigPage(self.speech, self.web_blocker)
        
        # Now create other pages
        self.page_home = HomePage(self.speech, self.app_monitor, self.web_blocker)
        
        # Create pomodoro controller with blocking integration and home page reference
        self.pomodoro = PomodoroController(self.speech, self.web_blocker, self.page_blocking, self.page_home)
        self.page_focus = FocusPage(self.pomodoro)  # Pass pomodoro directly
        self.page_analytics = AnalyticsPage()
        self.page_settings = SettingsPage(self.page_home, self)
        self.page_achievements = AchievementsPage()

        # Add pages to stacked widget
        self.pages.addWidget(self.page_home)
        self.pages.addWidget(self.page_focus)
        self.pages.addWidget(self.page_analytics)
        self.pages.addWidget(self.page_blocking)
        self.pages.addWidget(self.page_settings)
        self.pages.addWidget(self.page_achievements)

        hbox.addWidget(self.pages, 1)

        # Wiring navigation
        self._nav_group = QtWidgets.QButtonGroup(self)
        self._nav_group.setExclusive(True)
        for idx, b in enumerate([self.btn_home, self.btn_focus, self.btn_analytics, self.btn_blocking, self.btn_settings, self.btn_achievements]):
            self._nav_group.addButton(b, idx)
        self._nav_group.buttonClicked[int].connect(self.pages.setCurrentIndex)
        self.btn_home.setChecked(True)

        # Connect blocking configuration with home page
        self.page_home.set_blocking_config_page(self.page_blocking)
        
        # Default to page 0
        self.pages.setCurrentIndex(0)

    def _on_drowsiness(self):
        """Handle drowsiness detection."""
        roasts = [
            "Wake up! You're falling asleep at the wheel!",
            "Your dreams won't work unless you're awake!",
            "Time for a coffee break or a power nap!",
            "Stay focused! Your goals need you alert!",
            "The only thing you should be closing is deals, not your eyes!"
        ]
        roast = random.choice(roasts)
        self.speech.say(roast)
    
    def closeEvent(self, event):
        """Handle application close event - cleanup resources."""
        try:
            print("🛑 Application closing - cleaning up...")
            
            # Stop website blocking
            if self.web_blocker and self.web_blocker.is_blocking:
                print("   Stopping website blocking...")
                self.web_blocker.stop_blocking()
            
            # Stop app monitoring
            if self.app_monitor:
                print("   Stopping app monitoring...")
                self.app_monitor.stop()
            
            # Stop webcam monitoring
            if self.webcam_monitor:
                print("   Stopping webcam monitoring...")
                self.webcam_monitor.stop()
            
            # Stop pomodoro timer if running
            if hasattr(self, 'pomodoro') and self.pomodoro:
                if self.pomodoro.running:
                    print("   Stopping pomodoro timer...")
                    self.pomodoro.pause()
            
            print("✅ Cleanup complete")
            
        except Exception as e:
            print(f"⚠️ Error during cleanup: {e}")
        
        # Accept the close event
        event.accept()


