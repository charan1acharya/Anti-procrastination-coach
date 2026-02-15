import os
import random
from typing import List, Dict
from PyQt5 import QtCore, QtWidgets, QtGui
from gui.validators import validate_domain, validate_app_name, sanitize_domain, sanitize_app_name


class BlockingConfigPage(QtWidgets.QWidget):
    """Comprehensive blocking configuration page for apps and websites."""
    
    def __init__(self, speech_service, web_blocker, parent=None):
        super().__init__(parent)
        self.speech = speech_service
        self.web_blocker = web_blocker
        self.blocked_apps = []
        self.blocked_domains = []
        
        self._init_ui()
        self._load_current_settings()
    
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
    
    def _init_ui(self):
        """Initialize the user interface."""
        layout = QtWidgets.QVBoxLayout(self)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        # Header with icon
        header_container = self._create_title_with_icon("Blocking Configuration", "blocking", "H1")
        layout.addWidget(header_container)
        
        subheader = QtWidgets.QLabel("Configure which apps and websites to block during focus sessions")
        subheader.setObjectName("Subtitle")
        layout.addWidget(subheader)
        
        # Create tab widget for different blocking types
        self.tab_widget = QtWidgets.QTabWidget()
        self.tab_widget.setDocumentMode(False)
        self.tab_widget.setElideMode(QtCore.Qt.ElideRight)
        self.tab_widget.setUsesScrollButtons(True)
        self.tab_widget.setMinimumHeight(400)
        layout.addWidget(self.tab_widget, 1)  # Add stretch factor to make it expand
        
        # App blocking tab
        self._create_app_blocking_tab()
        
        # Website blocking tab
        self._create_website_blocking_tab()
        
        # Quick actions tab
        self._create_quick_actions_tab()
    
    def _create_app_blocking_tab(self):
        """Create the application blocking configuration tab."""
        app_tab = QtWidgets.QWidget()
        app_layout = QtWidgets.QVBoxLayout(app_tab)
        app_layout.setContentsMargins(20, 20, 20, 20)
        app_layout.setSpacing(16)
        
        # Description
        desc = QtWidgets.QLabel(
            "Block distracting applications. When blocked apps are detected, "
            "you'll receive motivational alerts to stay focused."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        app_layout.addWidget(desc)
        
        # App blocking controls card
        controls_card = QtWidgets.QFrame()
        controls_card.setObjectName("CardWidget")
        app_controls_layout = QtWidgets.QVBoxLayout(controls_card)
        app_controls_layout.setContentsMargins(20, 20, 20, 20)
        app_controls_layout.setSpacing(12)
        
        # Enable/disable app blocking
        self.app_blocking_enabled = QtWidgets.QCheckBox("Enable App Blocking")
        self.app_blocking_enabled.setChecked(True)
        app_controls_layout.addWidget(self.app_blocking_enabled)
        
        # App blocking status
        self.app_blocking_status = QtWidgets.QLabel("Status: Active")
        self.app_blocking_status.setObjectName("StatusLabel")
        app_controls_layout.addWidget(self.app_blocking_status)
        
        app_layout.addWidget(controls_card)
        
        # App list card
        app_list_card = QtWidgets.QFrame()
        app_list_card.setObjectName("CardWidget")
        app_list_layout = QtWidgets.QVBoxLayout(app_list_card)
        app_list_layout.setContentsMargins(20, 20, 20, 20)
        app_list_layout.setSpacing(12)
        
        # App list title with icon
        app_title_layout = QtWidgets.QHBoxLayout()
        app_title_layout.setContentsMargins(0, 0, 0, 0)
        app_title_layout.setSpacing(10)
        
        app_icon_label = QtWidgets.QLabel()
        app_icon = self._load_icon("monitor")
        if not app_icon.isNull():
            app_icon_label.setPixmap(app_icon.pixmap(24, 24))
        app_icon_label.setFixedSize(24, 24)
        app_title_layout.addWidget(app_icon_label)
        
        app_list_title = QtWidgets.QLabel("Blocked Applications")
        app_list_title.setObjectName("H2")
        app_title_layout.addWidget(app_list_title)
        app_title_layout.addStretch()
        
        app_list_layout.addLayout(app_title_layout)
        
        # App list
        self.app_list_widget = QtWidgets.QListWidget()
        self.app_list_widget.setMaximumHeight(300)
        app_list_layout.addWidget(self.app_list_widget)
        
        # App input area
        app_input_layout = QtWidgets.QHBoxLayout()
        app_input_layout.setSpacing(12)
        
        self.app_input = QtWidgets.QLineEdit()
        self.app_input.setPlaceholderText("Enter app name (e.g., chrome.exe)")
        app_input_layout.addWidget(self.app_input)
        
        add_app_btn = QtWidgets.QPushButton("Add")
        add_app_btn.clicked.connect(self._add_blocked_app)
        add_app_btn.setMinimumWidth(100)
        app_input_layout.addWidget(add_app_btn)
        
        remove_app_btn = QtWidgets.QPushButton("Remove")
        remove_app_btn.clicked.connect(self._remove_blocked_app)
        remove_app_btn.setMinimumWidth(100)
        app_input_layout.addWidget(remove_app_btn)
        
        app_list_layout.addLayout(app_input_layout)
        
        # Preset categories
        self._create_preset_categories(app_list_layout)
        
        app_layout.addWidget(app_list_card)
        
        self.tab_widget.addTab(app_tab, "App Blocking")
    
    def _create_website_blocking_tab(self):
        """Create the website blocking configuration tab."""
        web_tab = QtWidgets.QWidget()
        web_layout = QtWidgets.QVBoxLayout(web_tab)
        web_layout.setContentsMargins(20, 20, 20, 20)
        web_layout.setSpacing(16)
        
        # Description
        desc = QtWidgets.QLabel(
            "Block distracting websites by modifying your system's hosts file. "
            "This requires administrator privileges and will prevent access to specified domains."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        web_layout.addWidget(desc)
        
        # Website blocking controls card
        controls_card = QtWidgets.QFrame()
        controls_card.setObjectName("CardWidget")
        web_controls_layout = QtWidgets.QVBoxLayout(controls_card)
        web_controls_layout.setContentsMargins(20, 20, 20, 20)
        web_controls_layout.setSpacing(12)
        
        # Enable/disable website blocking
        self.web_blocking_enabled = QtWidgets.QCheckBox("Enable Website Blocking")
        self.web_blocking_enabled.setChecked(True)
        web_controls_layout.addWidget(self.web_blocking_enabled)
        
        # Website blocking status
        self.web_blocking_status = QtWidgets.QLabel("Status: Inactive")
        self.web_blocking_status.setObjectName("StatusLabel")
        web_controls_layout.addWidget(self.web_blocking_status)
        
        web_layout.addWidget(controls_card)
        
        # Website list card
        web_list_card = QtWidgets.QFrame()
        web_list_card.setObjectName("CardWidget")
        web_list_layout = QtWidgets.QVBoxLayout(web_list_card)
        web_list_layout.setContentsMargins(20, 20, 20, 20)
        web_list_layout.setSpacing(12)
        
        # Website list title with icon
        web_title_layout = QtWidgets.QHBoxLayout()
        web_title_layout.setContentsMargins(0, 0, 0, 0)
        web_title_layout.setSpacing(10)
        
        web_icon_label = QtWidgets.QLabel()
        web_icon = self._load_icon("shield")
        if not web_icon.isNull():
            web_icon_label.setPixmap(web_icon.pixmap(24, 24))
        web_icon_label.setFixedSize(24, 24)
        web_title_layout.addWidget(web_icon_label)
        
        web_list_title = QtWidgets.QLabel("Blocked Websites")
        web_list_title.setObjectName("H2")
        web_title_layout.addWidget(web_list_title)
        web_title_layout.addStretch()
        
        web_list_layout.addLayout(web_title_layout)
        
        # Website list
        self.web_list_widget = QtWidgets.QListWidget()
        self.web_list_widget.setMaximumHeight(300)
        web_list_layout.addWidget(self.web_list_widget)
        
        # Website input area
        web_input_layout = QtWidgets.QHBoxLayout()
        web_input_layout.setSpacing(12)
        
        self.web_input = QtWidgets.QLineEdit()
        self.web_input.setPlaceholderText("Enter domain (e.g., facebook.com)")
        web_input_layout.addWidget(self.web_input)
        
        add_web_btn = QtWidgets.QPushButton("Add")
        add_web_btn.clicked.connect(self._add_blocked_website)
        add_web_btn.setMinimumWidth(100)
        web_input_layout.addWidget(add_web_btn)
        
        remove_web_btn = QtWidgets.QPushButton("Remove")
        remove_web_btn.clicked.connect(self._remove_blocked_website)
        remove_web_btn.setMinimumWidth(100)
        web_input_layout.addWidget(remove_web_btn)
        
        web_list_layout.addLayout(web_input_layout)
        
        # Preset website categories
        self._create_website_presets(web_list_layout)
        
        web_layout.addWidget(web_list_card)
        
        self.tab_widget.addTab(web_tab, "Website Blocking")
    
    def _create_quick_actions_tab(self):
        """Create the quick actions tab."""
        actions_tab = QtWidgets.QWidget()
        actions_layout = QtWidgets.QVBoxLayout(actions_tab)
        actions_layout.setContentsMargins(20, 20, 20, 20)
        actions_layout.setSpacing(16)
        
        # Description
        desc = QtWidgets.QLabel(
            "Quick actions to manage your blocking settings and test the configuration."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        actions_layout.addWidget(desc)
        
        # Quick action buttons card
        actions_card = QtWidgets.QFrame()
        actions_card.setObjectName("CardWidget")
        actions_frame_layout = QtWidgets.QVBoxLayout(actions_card)
        actions_frame_layout.setContentsMargins(20, 20, 20, 20)
        actions_frame_layout.setSpacing(20)
        
        # Start/Stop blocking buttons
        blocking_controls = QtWidgets.QHBoxLayout()
        blocking_controls.setSpacing(12)
        
        self.start_all_blocking_btn = QtWidgets.QPushButton("Start All Blocking")
        self.start_all_blocking_btn.clicked.connect(self._start_all_blocking)
        self.start_all_blocking_btn.setMinimumWidth(150)
        blocking_controls.addWidget(self.start_all_blocking_btn)
        
        self.stop_all_blocking_btn = QtWidgets.QPushButton("Stop All Blocking")
        self.stop_all_blocking_btn.clicked.connect(self._stop_all_blocking)
        self.stop_all_blocking_btn.setEnabled(False)
        self.stop_all_blocking_btn.setMinimumWidth(150)
        blocking_controls.addWidget(self.stop_all_blocking_btn)
        
        actions_frame_layout.addLayout(blocking_controls)
        
        # Preset configurations with icon
        preset_title_layout = QtWidgets.QHBoxLayout()
        preset_title_layout.setContentsMargins(0, 0, 0, 0)
        preset_title_layout.setSpacing(10)
        
        preset_icon_label = QtWidgets.QLabel()
        preset_icon = self._load_icon("sparkles")
        if not preset_icon.isNull():
            preset_icon_label.setPixmap(preset_icon.pixmap(24, 24))
        preset_icon_label.setFixedSize(24, 24)
        preset_title_layout.addWidget(preset_icon_label)
        
        preset_title = QtWidgets.QLabel("Quick Presets")
        preset_title.setObjectName("H2")
        preset_title_layout.addWidget(preset_title)
        preset_title_layout.addStretch()
        
        actions_frame_layout.addLayout(preset_title_layout)
        
        preset_buttons = QtWidgets.QHBoxLayout()
        preset_buttons.setSpacing(12)
        
        study_btn = QtWidgets.QPushButton("Study Mode")
        study_btn.clicked.connect(lambda: self._load_preset("study"))
        study_btn.setMinimumWidth(120)
        preset_buttons.addWidget(study_btn)
        
        work_btn = QtWidgets.QPushButton("Work Mode")
        work_btn.clicked.connect(lambda: self._load_preset("work"))
        work_btn.setMinimumWidth(120)
        preset_buttons.addWidget(work_btn)
        
        gaming_btn = QtWidgets.QPushButton("Gaming Mode")
        gaming_btn.clicked.connect(lambda: self._load_preset("gaming"))
        gaming_btn.setMinimumWidth(120)
        preset_buttons.addWidget(gaming_btn)
        
        actions_frame_layout.addLayout(preset_buttons)
        
        # Test configuration with icon
        test_title_layout = QtWidgets.QHBoxLayout()
        test_title_layout.setContentsMargins(0, 0, 0, 0)
        test_title_layout.setSpacing(10)
        
        test_icon_label = QtWidgets.QLabel()
        test_icon = self._load_icon("chart")
        if not test_icon.isNull():
            test_icon_label.setPixmap(test_icon.pixmap(24, 24))
        test_icon_label.setFixedSize(24, 24)
        test_title_layout.addWidget(test_icon_label)
        
        test_title = QtWidgets.QLabel("Test Configuration")
        test_title.setObjectName("H2")
        test_title_layout.addWidget(test_title)
        test_title_layout.addStretch()
        
        actions_frame_layout.addLayout(test_title_layout)
        
        test_btn = QtWidgets.QPushButton("Test Current Settings")
        test_btn.clicked.connect(self._test_configuration)
        test_btn.setMinimumWidth(150)
        actions_frame_layout.addWidget(test_btn)
        
        # Diagnostic button
        diagnose_btn = QtWidgets.QPushButton("Run Diagnostics")
        diagnose_btn.clicked.connect(self._run_diagnostics)
        diagnose_btn.setMinimumWidth(150)
        actions_frame_layout.addWidget(diagnose_btn)
        
        # Configuration management section
        config_title_layout = QtWidgets.QHBoxLayout()
        config_title_layout.setContentsMargins(0, 0, 0, 0)
        config_title_layout.setSpacing(10)
        
        config_icon_label = QtWidgets.QLabel()
        config_icon = self._load_icon("settings")
        if not config_icon.isNull():
            config_icon_label.setPixmap(config_icon.pixmap(24, 24))
        config_icon_label.setFixedSize(24, 24)
        config_title_layout.addWidget(config_icon_label)
        
        config_title = QtWidgets.QLabel("Configuration Management")
        config_title.setObjectName("H2")
        config_title_layout.addWidget(config_title)
        config_title_layout.addStretch()
        
        actions_frame_layout.addLayout(config_title_layout)
        
        # Save/Load/Reset buttons
        config_buttons = QtWidgets.QHBoxLayout()
        config_buttons.setSpacing(12)
        
        save_btn = QtWidgets.QPushButton("Save Configuration")
        save_btn.clicked.connect(self._save_configuration)
        save_btn.setMinimumWidth(150)
        config_buttons.addWidget(save_btn)
        
        load_btn = QtWidgets.QPushButton("Load Configuration")
        load_btn.clicked.connect(self._load_configuration)
        load_btn.setMinimumWidth(150)
        config_buttons.addWidget(load_btn)
        
        reset_btn = QtWidgets.QPushButton("Reset to Defaults")
        reset_btn.clicked.connect(self._reset_to_defaults)
        reset_btn.setMinimumWidth(150)
        config_buttons.addWidget(reset_btn)
        
        actions_frame_layout.addLayout(config_buttons)
        
        actions_layout.addWidget(actions_card)
        
        self.tab_widget.addTab(actions_tab, "Quick Actions")
    
    def _create_preset_categories(self, layout):
        """Create preset app categories."""
        # Categories title with icon
        categories_title_layout = QtWidgets.QHBoxLayout()
        categories_title_layout.setContentsMargins(0, 0, 0, 0)
        categories_title_layout.setSpacing(10)
        
        cat_icon_label = QtWidgets.QLabel()
        cat_icon = self._load_icon("sparkles")
        if not cat_icon.isNull():
            cat_icon_label.setPixmap(cat_icon.pixmap(24, 24))
        cat_icon_label.setFixedSize(24, 24)
        categories_title_layout.addWidget(cat_icon_label)
        
        categories_title = QtWidgets.QLabel("Common Categories")
        categories_title.setObjectName("H2")
        categories_title_layout.addWidget(categories_title)
        categories_title_layout.addStretch()
        
        layout.addLayout(categories_title_layout)
        
        # Category buttons
        cat_buttons = QtWidgets.QHBoxLayout()
        cat_buttons.setSpacing(12)
        
        social_btn = QtWidgets.QPushButton("Social Media")
        social_btn.clicked.connect(lambda: self._add_category_apps("social"))
        social_btn.setMinimumWidth(120)
        cat_buttons.addWidget(social_btn)
        
        gaming_btn = QtWidgets.QPushButton("Gaming")
        gaming_btn.clicked.connect(lambda: self._add_category_apps("gaming"))
        gaming_btn.setMinimumWidth(120)
        cat_buttons.addWidget(gaming_btn)
        
        entertainment_btn = QtWidgets.QPushButton("Entertainment")
        entertainment_btn.clicked.connect(lambda: self._add_category_apps("entertainment"))
        entertainment_btn.setMinimumWidth(120)
        cat_buttons.addWidget(entertainment_btn)
        
        layout.addLayout(cat_buttons)
    
    def _create_website_presets(self, layout):
        """Create preset website categories."""
        # Presets title with icon
        presets_title_layout = QtWidgets.QHBoxLayout()
        presets_title_layout.setContentsMargins(0, 0, 0, 0)
        presets_title_layout.setSpacing(10)
        
        preset_icon_label = QtWidgets.QLabel()
        preset_icon = self._load_icon("sparkles")
        if not preset_icon.isNull():
            preset_icon_label.setPixmap(preset_icon.pixmap(24, 24))
        preset_icon_label.setFixedSize(24, 24)
        presets_title_layout.addWidget(preset_icon_label)
        
        presets_title = QtWidgets.QLabel("Common Categories")
        presets_title.setObjectName("H2")
        presets_title_layout.addWidget(presets_title)
        presets_title_layout.addStretch()
        
        layout.addLayout(presets_title_layout)
        
        # Preset buttons
        preset_buttons = QtWidgets.QHBoxLayout()
        preset_buttons.setSpacing(12)
        
        social_web_btn = QtWidgets.QPushButton("Social Media")
        social_web_btn.clicked.connect(lambda: self._add_category_websites("social"))
        social_web_btn.setMinimumWidth(120)
        preset_buttons.addWidget(social_web_btn)
        
        video_web_btn = QtWidgets.QPushButton("Video Streaming")
        video_web_btn.clicked.connect(lambda: self._add_category_websites("video"))
        video_web_btn.setMinimumWidth(120)
        preset_buttons.addWidget(video_web_btn)
        
        news_web_btn = QtWidgets.QPushButton("News/Sports")
        news_web_btn.clicked.connect(lambda: self._add_category_websites("news"))
        news_web_btn.setMinimumWidth(120)
        preset_buttons.addWidget(news_web_btn)
        
        layout.addLayout(preset_buttons)
    
    def _load_current_settings(self):
        """Load current blocking settings from files."""
        try:
            # Load blocked apps
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            apps_file = os.path.join(base_dir, "data", "blocked_apps.txt")
            
            if os.path.exists(apps_file):
                with open(apps_file, 'r', encoding='utf-8') as f:
                    self.blocked_apps = [line.strip() for line in f.readlines() 
                                       if line.strip() and not line.startswith('#')]
            
            # Load blocked domains
            domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
            if os.path.exists(domains_file):
                with open(domains_file, 'r', encoding='utf-8') as f:
                    self.blocked_domains = [line.strip() for line in f.readlines() 
                                          if line.strip() and not line.startswith('#')]
            
            self._update_ui_lists()
            
        except Exception as e:
            self._show_error(f"Error loading settings: {str(e)}")
    
    def _update_ui_lists(self):
        """Update the UI lists with current data."""
        # Update app list
        self.app_list_widget.clear()
        for app in self.blocked_apps:
            self.app_list_widget.addItem(app)
        
        # Update website list
        self.web_list_widget.clear()
        for domain in self.blocked_domains:
            self.web_list_widget.addItem(domain)
    
    def _add_blocked_app(self):
        """Add an app to the blocked list."""
        app_name = self.app_input.text().strip()
        if not app_name:
            return
        
        # Validate app name
        is_valid, error_msg = validate_app_name(app_name)
        if not is_valid:
            QtWidgets.QMessageBox.warning(self, "Invalid App Name", 
                f"Cannot add app: {error_msg}\n\nExample: chrome.exe")
            return
        
        # Sanitize app name
        app_name = sanitize_app_name(app_name)
        
        # Check for duplicates
        if app_name.lower() in [app.lower() for app in self.blocked_apps]:
            QtWidgets.QMessageBox.information(self, "Duplicate App", 
                f"'{app_name}' is already in the blocked list.")
            return
        
        # Add to list
        self.blocked_apps.append(app_name)
        self.app_list_widget.addItem(app_name)
        self.app_input.clear()
        self.speech.say(f"Added {app_name} to blocked apps")
    
    def _remove_blocked_app(self):
        """Remove selected app from blocked list."""
        current_item = self.app_list_widget.currentItem()
        if current_item:
            app_name = current_item.text()
            self.blocked_apps.remove(app_name)
            self.app_list_widget.takeItem(self.app_list_widget.row(current_item))
            self.speech.say(f"Removed {app_name} from blocked apps")
    
    def _add_blocked_website(self):
        """Add a website to the blocked list."""
        domain = self.web_input.text().strip()
        if not domain:
            return
        
        # Validate domain
        is_valid, error_msg = validate_domain(domain)
        if not is_valid:
            QtWidgets.QMessageBox.warning(self, "Invalid Domain", 
                f"Cannot add domain: {error_msg}\n\nExample: facebook.com")
            return
        
        # Sanitize domain
        domain = sanitize_domain(domain)
        
        # Check for duplicates
        if domain.lower() in [d.lower() for d in self.blocked_domains]:
            QtWidgets.QMessageBox.information(self, "Duplicate Domain", 
                f"'{domain}' is already in the blocked list.")
            return
        
        # Add to list
        self.blocked_domains.append(domain)
        self.web_list_widget.addItem(domain)
        self.web_input.clear()
        self.speech.say(f"Added {domain} to blocked websites")
    
    def _remove_blocked_website(self):
        """Remove selected website from blocked list."""
        current_item = self.web_list_widget.currentItem()
        if current_item:
            domain = current_item.text()
            self.blocked_domains.remove(domain)
            self.web_list_widget.takeItem(self.web_list_widget.row(current_item))
            self.speech.say(f"Removed {domain} from blocked websites")
    
    def _add_category_apps(self, category):
        """Add apps from a preset category."""
        category_apps = {
            "social": ["discord.exe", "telegram.exe", "whatsapp.exe", "slack.exe"],
            "gaming": ["steam.exe", "epicgameslauncher.exe", "battle.net.exe", "origin.exe"],
            "entertainment": ["spotify.exe", "netflix.exe", "disneyplus.exe", "hbomax.exe"]
        }
        
        apps_to_add = category_apps.get(category, [])
        for app in apps_to_add:
            if app not in self.blocked_apps:
                self.blocked_apps.append(app)
                self.app_list_widget.addItem(app)
        
        self.speech.say(f"Added {len(apps_to_add)} {category} apps")
    
    def _add_category_websites(self, category):
        """Add websites from a preset category."""
        category_websites = {
            "social": ["facebook.com", "instagram.com", "twitter.com", "tiktok.com", "reddit.com"],
            "video": ["youtube.com", "netflix.com", "hulu.com", "disneyplus.com", "hbomax.com"],
            "news": ["cnn.com", "bbc.com", "espn.com", "bleacherreport.com", "sports.yahoo.com"]
        }
        
        sites_to_add = category_websites.get(category, [])
        for site in sites_to_add:
            if site not in self.blocked_domains:
                self.blocked_domains.append(site)
                self.web_list_widget.addItem(site)
        
        self.speech.say(f"Added {len(sites_to_add)} {category} websites")
    
    def _save_configuration(self):
        """Save the current configuration to files."""
        try:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            
            # Save blocked apps
            apps_file = os.path.join(base_dir, "data", "blocked_apps.txt")
            with open(apps_file, 'w', encoding='utf-8') as f:
                f.write("# Blocked Applications\n")
                f.write("# Add applications you want to block (one per line)\n")
                f.write("# Use the exact executable name (e.g., chrome.exe, firefox.exe)\n\n")
                for app in self.blocked_apps:
                    f.write(f"{app}\n")
            
            # Save blocked domains
            domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
            with open(domains_file, 'w', encoding='utf-8') as f:
                for domain in self.blocked_domains:
                    f.write(f"{domain}\n")
            
            self.speech.say("Configuration saved successfully")
            QtWidgets.QMessageBox.information(self, "Success", "Configuration saved successfully!")
            
        except Exception as e:
            self._show_error(f"Error saving configuration: {str(e)}")
    
    def _load_configuration(self):
        """Load configuration from files."""
        self._load_current_settings()
        self.speech.say("Configuration loaded")
        QtWidgets.QMessageBox.information(self, "Success", "Configuration loaded successfully!")
    
    def _reset_to_defaults(self):
        """Reset to default blocking configuration."""
        reply = QtWidgets.QMessageBox.question(
            self, "Reset Configuration", 
            "Are you sure you want to reset to default settings? This will clear all custom configurations.",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
        )
        
        if reply == QtWidgets.QMessageBox.Yes:
            # Reset to default apps
            self.blocked_apps = [
                "discord.exe", "telegram.exe", "whatsapp.exe", "slack.exe",
                "steam.exe", "epicgameslauncher.exe", "battle.net.exe", "origin.exe",
                "spotify.exe", "netflix.exe", "disneyplus.exe", "hbomax.exe"
            ]
            
            # Reset to default domains
            self.blocked_domains = [
                "facebook.com", "instagram.com", "youtube.com", "twitter.com", 
                "x.com", "tiktok.com", "reddit.com"
            ]
            
            self._update_ui_lists()
            self.speech.say("Reset to default configuration")
            QtWidgets.QMessageBox.information(self, "Success", "Reset to default configuration!")
    
    def _start_all_blocking(self):
        """Start all blocking features."""
        try:
            # Start website blocking if enabled
            if self.web_blocking_enabled.isChecked():
                base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
                domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
                
                if self.web_blocker.load_blocked_domains(domains_file):
                    if self.web_blocker.start_blocking():
                        self.web_blocking_status.setText("Status: Active")
                        self.start_all_blocking_btn.setEnabled(False)
                        self.stop_all_blocking_btn.setEnabled(True)
                    else:
                        QtWidgets.QMessageBox.warning(self, "Warning", 
                            "Failed to start website blocking. Make sure you're running as administrator.")
                        return
                else:
                    QtWidgets.QMessageBox.warning(self, "Warning", 
                        "Failed to load blocked domains.")
                    return
            
            self.speech.say("All blocking features activated")
            QtWidgets.QMessageBox.information(self, "Success", "All blocking features activated!")
            
        except Exception as e:
            self._show_error(f"Error starting blocking: {str(e)}")
    
    def _stop_all_blocking(self):
        """Stop all blocking features."""
        try:
            # Stop website blocking
            if self.web_blocker.stop_blocking():
                self.web_blocking_status.setText("Status: Inactive")
                self.start_all_blocking_btn.setEnabled(True)
                self.stop_all_blocking_btn.setEnabled(False)
            
            self.speech.say("All blocking features deactivated")
            QtWidgets.QMessageBox.information(self, "Success", "All blocking features deactivated!")
            
        except Exception as e:
            self._show_error(f"Error stopping blocking: {str(e)}")
    
    def _test_configuration(self):
        """Test the current blocking configuration."""
        try:
            # Test website blocking
            if self.web_blocking_enabled.isChecked() and self.blocked_domains:
                test_domain = self.blocked_domains[0]
                import socket
                try:
                    socket.gethostbyname(test_domain)
                    result = "Website blocking: ❌ Not working (domain accessible)"
                except socket.gaierror:
                    result = "Website blocking: ✅ Working (domain blocked)"
                except Exception:
                    result = "Website blocking: ⚠️ Test inconclusive"
            else:
                result = "Website blocking: ⚪ Not enabled"
            
            # Test app blocking
            if self.app_blocking_enabled.isChecked() and self.blocked_apps:
                result += f"\nApp blocking: ✅ Ready ({len(self.blocked_apps)} apps configured)"
            else:
                result += f"\nApp blocking: ⚪ Not enabled"
            
            QtWidgets.QMessageBox.information(self, "Configuration Test", result)
            
        except Exception as e:
            self._show_error(f"Error testing configuration: {str(e)}")
    
    def _run_diagnostics(self):
        """Run comprehensive diagnostics to identify issues."""
        try:
            # Load domains first
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            domains_file = os.path.join(base_dir, "data", "blocked_domains.txt")
            self.web_blocker.load_blocked_domains(domains_file)
            
            # Run diagnostics
            diag = self.web_blocker.diagnose()
            
            # Build diagnostic report
            report = "🔍 Website Blocking Diagnostics\n"
            report += "=" * 40 + "\n\n"
            
            report += f"Admin Privileges: {'✅ Yes' if diag['admin_privileges'] else '❌ No'}\n"
            report += f"Hosts File Exists: {'✅ Yes' if diag['hosts_file_exists'] else '❌ No'}\n"
            report += f"Hosts File Readable: {'✅ Yes' if diag['hosts_file_readable'] else '❌ No'}\n"
            report += f"Hosts File Writable: {'✅ Yes' if diag['hosts_file_writable'] else '❌ No'}\n"
            report += f"Domains Loaded: {'✅ Yes' if diag['domains_loaded'] else '❌ No'}\n"
            report += f"Domains Count: {diag['domains_count']}\n\n"
            
            if diag['errors']:
                report += "❌ Issues Found:\n"
                for error in diag['errors']:
                    report += f"  • {error}\n"
                report += "\n"
            
            if all([diag['admin_privileges'], diag['hosts_file_exists'], 
                   diag['hosts_file_readable'], diag['hosts_file_writable'], 
                   diag['domains_loaded']]):
                report += "✅ All checks passed! Website blocking should work.\n"
            else:
                report += "⚠️ Some checks failed. Please fix the issues above.\n"
                if not diag['admin_privileges']:
                    report += "\n💡 Solution: Run the application as Administrator\n"
            
            # Show in message box
            msg = QtWidgets.QMessageBox(self)
            msg.setWindowTitle("Diagnostics Report")
            msg.setText(report)
            msg.setIcon(QtWidgets.QMessageBox.Information)
            msg.exec_()
            
        except Exception as e:
            self._show_error(f"Error running diagnostics: {str(e)}")
    
    def _load_preset(self, preset_type):
        """Load a preset configuration."""
        presets = {
            "study": {
                "apps": ["discord.exe", "telegram.exe", "whatsapp.exe", "slack.exe", "spotify.exe"],
                "websites": ["facebook.com", "instagram.com", "youtube.com", "twitter.com", "reddit.com", "tiktok.com"]
            },
            "work": {
                "apps": ["discord.exe", "telegram.exe", "whatsapp.exe", "slack.exe", "steam.exe", "epicgameslauncher.exe"],
                "websites": ["facebook.com", "instagram.com", "youtube.com", "twitter.com", "reddit.com", "tiktok.com", "netflix.com"]
            },
            "gaming": {
                "apps": ["discord.exe", "telegram.exe", "whatsapp.exe", "slack.exe", "spotify.exe", "netflix.exe"],
                "websites": ["facebook.com", "instagram.com", "twitter.com", "reddit.com", "tiktok.com"]
            }
        }
        
        if preset_type in presets:
            preset = presets[preset_type]
            self.blocked_apps = preset["apps"]
            self.blocked_domains = preset["websites"]
            self._update_ui_lists()
            self.speech.say(f"Loaded {preset_type} preset")
            QtWidgets.QMessageBox.information(self, "Preset Loaded", f"Loaded {preset_type} preset configuration!")
    
    def _show_error(self, message):
        """Show an error message."""
        QtWidgets.QMessageBox.critical(self, "Error", message)
    
    def get_blocked_apps(self) -> List[str]:
        """Get the current list of blocked apps."""
        return self.blocked_apps.copy()
    
    def get_blocked_domains(self) -> List[str]:
        """Get the current list of blocked domains."""
        return self.blocked_domains.copy()
    
    def is_app_blocking_enabled(self) -> bool:
        """Check if app blocking is enabled."""
        return self.app_blocking_enabled.isChecked()
    
    def is_web_blocking_enabled(self) -> bool:
        """Check if web blocking is enabled."""
        return self.web_blocking_enabled.isChecked()
