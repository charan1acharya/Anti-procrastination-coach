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
    
    def _init_ui(self):
        """Initialize the user interface."""
        layout = QtWidgets.QVBoxLayout(self)
        
        # Header
        header = QtWidgets.QLabel("🛡️ Blocking Configuration")
        header.setObjectName("H1")
        layout.addWidget(header)
        
        subheader = QtWidgets.QLabel("Configure which apps and websites to block during focus sessions")
        subheader.setObjectName("Subtitle")
        layout.addWidget(subheader)
        
        # Create tab widget for different blocking types
        self.tab_widget = QtWidgets.QTabWidget()
        layout.addWidget(self.tab_widget)
        
        # App blocking tab
        self._create_app_blocking_tab()
        
        # Website blocking tab
        self._create_website_blocking_tab()
        
        # Quick actions tab
        self._create_quick_actions_tab()
        
        # Control buttons
        self._create_control_buttons(layout)
        
        # Status area
        self._create_status_area(layout)
    
    def _create_app_blocking_tab(self):
        """Create the application blocking configuration tab."""
        app_tab = QtWidgets.QWidget()
        app_layout = QtWidgets.QVBoxLayout(app_tab)
        
        # Description
        desc = QtWidgets.QLabel(
            "Block distracting applications. When blocked apps are detected, "
            "you'll receive motivational alerts to stay focused."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        app_layout.addWidget(desc)
        
        # App blocking controls
        app_controls = QtWidgets.QHBoxLayout()
        
        # Enable/disable app blocking
        self.app_blocking_enabled = QtWidgets.QCheckBox("Enable App Blocking")
        self.app_blocking_enabled.setChecked(True)
        app_controls.addWidget(self.app_blocking_enabled)
        
        # App blocking status
        self.app_blocking_status = QtWidgets.QLabel("Status: Active")
        self.app_blocking_status.setObjectName("StatusLabel")
        app_controls.addWidget(self.app_blocking_status)
        
        app_layout.addLayout(app_controls)
        
        # App list area
        app_list_frame = QtWidgets.QFrame()
        app_list_frame.setObjectName("WebBlockingFrame")
        app_list_layout = QtWidgets.QVBoxLayout(app_list_frame)
        
        # App list title
        app_list_title = QtWidgets.QLabel("📱 Blocked Applications")
        app_list_title.setObjectName("H2")
        app_list_layout.addWidget(app_list_title)
        
        # App list with categories
        self.app_list_widget = QtWidgets.QListWidget()
        self.app_list_widget.setMaximumHeight(300)
        app_list_layout.addWidget(self.app_list_widget)
        
        # App input area
        app_input_layout = QtWidgets.QHBoxLayout()
        
        self.app_input = QtWidgets.QLineEdit()
        self.app_input.setPlaceholderText("Enter app name (e.g., chrome.exe)")
        app_input_layout.addWidget(self.app_input)
        
        add_app_btn = QtWidgets.QPushButton("Add App")
        add_app_btn.clicked.connect(self._add_blocked_app)
        app_input_layout.addWidget(add_app_btn)
        
        remove_app_btn = QtWidgets.QPushButton("Remove Selected")
        remove_app_btn.clicked.connect(self._remove_blocked_app)
        app_input_layout.addWidget(remove_app_btn)
        
        app_list_layout.addLayout(app_input_layout)
        
        # Preset categories
        self._create_preset_categories(app_list_layout)
        
        app_layout.addWidget(app_list_frame)
        app_layout.addStretch()
        
        self.tab_widget.addTab(app_tab, "📱 App Blocking")
    
    def _create_website_blocking_tab(self):
        """Create the website blocking configuration tab."""
        web_tab = QtWidgets.QWidget()
        web_layout = QtWidgets.QVBoxLayout(web_tab)
        
        # Description
        desc = QtWidgets.QLabel(
            "Block distracting websites by modifying your system's hosts file. "
            "This requires administrator privileges and will prevent access to specified domains."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        web_layout.addWidget(desc)
        
        # Website blocking controls
        web_controls = QtWidgets.QHBoxLayout()
        
        # Enable/disable website blocking
        self.web_blocking_enabled = QtWidgets.QCheckBox("Enable Website Blocking")
        self.web_blocking_enabled.setChecked(True)
        web_controls.addWidget(self.web_blocking_enabled)
        
        # Website blocking status
        self.web_blocking_status = QtWidgets.QLabel("Status: Inactive")
        self.web_blocking_status.setObjectName("StatusLabel")
        web_controls.addWidget(self.web_blocking_status)
        
        web_layout.addLayout(web_controls)
        
        # Website list area
        web_list_frame = QtWidgets.QFrame()
        web_list_frame.setObjectName("WebBlockingFrame")
        web_list_layout = QtWidgets.QVBoxLayout(web_list_frame)
        
        # Website list title
        web_list_title = QtWidgets.QLabel("🌐 Blocked Websites")
        web_list_title.setObjectName("H2")
        web_list_layout.addWidget(web_list_title)
        
        # Website list
        self.web_list_widget = QtWidgets.QListWidget()
        self.web_list_widget.setMaximumHeight(300)
        web_list_layout.addWidget(self.web_list_widget)
        
        # Website input area
        web_input_layout = QtWidgets.QHBoxLayout()
        
        self.web_input = QtWidgets.QLineEdit()
        self.web_input.setPlaceholderText("Enter domain (e.g., facebook.com)")
        web_input_layout.addWidget(self.web_input)
        
        add_web_btn = QtWidgets.QPushButton("Add Website")
        add_web_btn.clicked.connect(self._add_blocked_website)
        web_input_layout.addWidget(add_web_btn)
        
        remove_web_btn = QtWidgets.QPushButton("Remove Selected")
        remove_web_btn.clicked.connect(self._remove_blocked_website)
        web_input_layout.addWidget(remove_web_btn)
        
        web_list_layout.addLayout(web_input_layout)
        
        # Preset website categories
        self._create_website_presets(web_list_layout)
        
        web_layout.addWidget(web_list_frame)
        web_layout.addStretch()
        
        self.tab_widget.addTab(web_tab, "🌐 Website Blocking")
    
    def _create_quick_actions_tab(self):
        """Create the quick actions tab."""
        actions_tab = QtWidgets.QWidget()
        actions_layout = QtWidgets.QVBoxLayout(actions_tab)
        
        # Description
        desc = QtWidgets.QLabel(
            "Quick actions to manage your blocking settings and test the configuration."
        )
        desc.setWordWrap(True)
        desc.setObjectName("StatsLabel")
        actions_layout.addWidget(desc)
        
        # Quick action buttons
        actions_frame = QtWidgets.QFrame()
        actions_frame.setObjectName("WebBlockingFrame")
        actions_frame_layout = QtWidgets.QVBoxLayout(actions_frame)
        
        # Start/Stop blocking buttons
        blocking_controls = QtWidgets.QHBoxLayout()
        
        self.start_all_blocking_btn = QtWidgets.QPushButton("🚫 Start All Blocking")
        self.start_all_blocking_btn.clicked.connect(self._start_all_blocking)
        blocking_controls.addWidget(self.start_all_blocking_btn)
        
        self.stop_all_blocking_btn = QtWidgets.QPushButton("✅ Stop All Blocking")
        self.stop_all_blocking_btn.clicked.connect(self._stop_all_blocking)
        self.stop_all_blocking_btn.setEnabled(False)
        blocking_controls.addWidget(self.stop_all_blocking_btn)
        
        actions_frame_layout.addLayout(blocking_controls)
        
        # Preset configurations
        preset_layout = QtWidgets.QVBoxLayout()
        preset_title = QtWidgets.QLabel("📋 Quick Presets")
        preset_title.setObjectName("H2")
        preset_layout.addWidget(preset_title)
        
        preset_buttons = QtWidgets.QHBoxLayout()
        
        study_btn = QtWidgets.QPushButton("📚 Study Mode")
        study_btn.clicked.connect(lambda: self._load_preset("study"))
        preset_buttons.addWidget(study_btn)
        
        work_btn = QtWidgets.QPushButton("💼 Work Mode")
        work_btn.clicked.connect(lambda: self._load_preset("work"))
        preset_buttons.addWidget(work_btn)
        
        gaming_btn = QtWidgets.QPushButton("🎮 Gaming Mode")
        gaming_btn.clicked.connect(lambda: self._load_preset("gaming"))
        preset_buttons.addWidget(gaming_btn)
        
        preset_layout.addLayout(preset_buttons)
        actions_frame_layout.addLayout(preset_layout)
        
        # Test configuration
        test_layout = QtWidgets.QVBoxLayout()
        test_title = QtWidgets.QLabel("🧪 Test Configuration")
        test_title.setObjectName("H2")
        test_layout.addWidget(test_title)
        
        test_btn = QtWidgets.QPushButton("Test Current Settings")
        test_btn.clicked.connect(self._test_configuration)
        test_layout.addWidget(test_btn)
        
        # Diagnostic button
        diagnose_btn = QtWidgets.QPushButton("🔍 Run Diagnostics")
        diagnose_btn.clicked.connect(self._run_diagnostics)
        test_layout.addWidget(diagnose_btn)
        
        actions_frame_layout.addLayout(test_layout)
        
        actions_layout.addWidget(actions_frame)
        actions_layout.addStretch()
        
        self.tab_widget.addTab(actions_tab, "⚡ Quick Actions")
    
    def _create_control_buttons(self, layout):
        """Create the main control buttons."""
        button_layout = QtWidgets.QHBoxLayout()
        
        save_btn = QtWidgets.QPushButton("💾 Save Configuration")
        save_btn.clicked.connect(self._save_configuration)
        button_layout.addWidget(save_btn)
        
        load_btn = QtWidgets.QPushButton("📂 Load Configuration")
        load_btn.clicked.connect(self._load_configuration)
        button_layout.addWidget(load_btn)
        
        reset_btn = QtWidgets.QPushButton("🔄 Reset to Defaults")
        reset_btn.clicked.connect(self._reset_to_defaults)
        button_layout.addWidget(reset_btn)
        
        layout.addLayout(button_layout)
    
    def _create_status_area(self, layout):
        """Create the status display area."""
        status_frame = QtWidgets.QFrame()
        status_frame.setObjectName("TimerFrame")
        status_layout = QtWidgets.QVBoxLayout(status_frame)
        
        status_title = QtWidgets.QLabel("📊 Blocking Status")
        status_title.setObjectName("H2")
        status_layout.addWidget(status_title)
        
        self.status_text = QtWidgets.QTextEdit()
        self.status_text.setReadOnly(True)
        self.status_text.setMaximumHeight(100)
        self.status_text.setPlaceholderText("Status information will appear here...")
        status_layout.addWidget(self.status_text)
        
        layout.addWidget(status_frame)
    
    def _create_preset_categories(self, layout):
        """Create preset app categories."""
        categories_layout = QtWidgets.QVBoxLayout()
        
        categories_title = QtWidgets.QLabel("📋 Common Categories")
        categories_title.setObjectName("H2")
        categories_layout.addWidget(categories_title)
        
        # Category buttons
        cat_buttons = QtWidgets.QHBoxLayout()
        
        social_btn = QtWidgets.QPushButton("Social Media")
        social_btn.clicked.connect(lambda: self._add_category_apps("social"))
        cat_buttons.addWidget(social_btn)
        
        gaming_btn = QtWidgets.QPushButton("Gaming")
        gaming_btn.clicked.connect(lambda: self._add_category_apps("gaming"))
        cat_buttons.addWidget(gaming_btn)
        
        entertainment_btn = QtWidgets.QPushButton("Entertainment")
        entertainment_btn.clicked.connect(lambda: self._add_category_apps("entertainment"))
        cat_buttons.addWidget(entertainment_btn)
        
        categories_layout.addLayout(cat_buttons)
        layout.addLayout(categories_layout)
    
    def _create_website_presets(self, layout):
        """Create preset website categories."""
        presets_layout = QtWidgets.QVBoxLayout()
        
        presets_title = QtWidgets.QLabel("📋 Common Categories")
        presets_title.setObjectName("H2")
        presets_layout.addWidget(presets_title)
        
        # Preset buttons
        preset_buttons = QtWidgets.QHBoxLayout()
        
        social_web_btn = QtWidgets.QPushButton("Social Media")
        social_web_btn.clicked.connect(lambda: self._add_category_websites("social"))
        preset_buttons.addWidget(social_web_btn)
        
        video_web_btn = QtWidgets.QPushButton("Video Streaming")
        video_web_btn.clicked.connect(lambda: self._add_category_websites("video"))
        preset_buttons.addWidget(video_web_btn)
        
        news_web_btn = QtWidgets.QPushButton("News/Sports")
        news_web_btn.clicked.connect(lambda: self._add_category_websites("news"))
        preset_buttons.addWidget(news_web_btn)
        
        presets_layout.addLayout(preset_buttons)
        layout.addLayout(presets_layout)
    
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
            self._update_status()
            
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
    
    def _update_status(self):
        """Update the status display."""
        status_text = f"""
📱 App Blocking: {'Enabled' if self.app_blocking_enabled.isChecked() else 'Disabled'}
🌐 Website Blocking: {'Enabled' if self.web_blocking_enabled.isChecked() else 'Disabled'}

📊 Statistics:
• Blocked Apps: {len(self.blocked_apps)}
• Blocked Websites: {len(self.blocked_domains)}
• Total Blocked Items: {len(self.blocked_apps) + len(self.blocked_domains)}

💡 Tip: Use the Quick Actions tab to test your configuration!
        """.strip()
        
        self.status_text.setPlainText(status_text)
    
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
        self._update_status()
        self.speech.say(f"Added {app_name} to blocked apps")
    
    def _remove_blocked_app(self):
        """Remove selected app from blocked list."""
        current_item = self.app_list_widget.currentItem()
        if current_item:
            app_name = current_item.text()
            self.blocked_apps.remove(app_name)
            self.app_list_widget.takeItem(self.app_list_widget.row(current_item))
            self._update_status()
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
        self._update_status()
        self.speech.say(f"Added {domain} to blocked websites")
    
    def _remove_blocked_website(self):
        """Remove selected website from blocked list."""
        current_item = self.web_list_widget.currentItem()
        if current_item:
            domain = current_item.text()
            self.blocked_domains.remove(domain)
            self.web_list_widget.takeItem(self.web_list_widget.row(current_item))
            self._update_status()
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
        
        self._update_status()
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
        
        self._update_status()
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
            self._update_status()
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
            self._update_status()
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
