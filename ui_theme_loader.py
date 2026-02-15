"""
APC Light Theme Loader - Example Script
Demonstrates how to load and use the light theme with icons and styled widgets.
This is a standalone example - does not modify any existing app logic.
"""

import os
import sys
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFrame, QButtonGroup
)
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import Qt, QSize


def load_icon(icon_name: str) -> QIcon:
    """Load icon from assets/icons folder with fallback."""
    icon_path = os.path.join("assets", "icons", f"{icon_name}.svg")
    if os.path.exists(icon_path):
        return QIcon(icon_path)
    return QIcon()


def load_theme(app: QApplication) -> None:
    """Load the light theme stylesheet."""
    theme_path = os.path.join("gui", "apc_theme_light.qss")
    if os.path.exists(theme_path):
        with open(theme_path, "r", encoding="utf-8") as f:
            app.setStyleSheet(f.read())
        print(f"✅ Theme loaded from: {theme_path}")
    else:
        print(f"⚠️ Theme file not found: {theme_path}")


class SidebarButton(QPushButton):
    """Custom sidebar button with icon support."""
    def __init__(self, text: str, icon_name: str = None, parent=None):
        super().__init__(text, parent)
        if icon_name:
            icon = load_icon(icon_name)
            if not icon.isNull():
                self.setIcon(icon)
                self.setIconSize(QSize(20, 20))
        self.setCursor(Qt.PointingHandCursor)
        self.setCheckable(True)


class ThemeDemoWindow(QMainWindow):
    """Example window demonstrating the light theme."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("APC Light Theme Demo")
        self.resize(1200, 800)
        
        # Central widget
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # Create sidebar
        sidebar = self._create_sidebar()
        main_layout.addWidget(sidebar)
        
        # Create main content area
        content = self._create_content()
        main_layout.addWidget(content, 1)
    
    def _create_sidebar(self) -> QFrame:
        """Create the left navigation sidebar."""
        sidebar = QFrame()
        sidebar.setObjectName("Sidebar")  # QSS selector: #Sidebar
        sidebar.setFixedWidth(220)
        
        layout = QVBoxLayout(sidebar)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(4)
        
        # Logo
        logo = QLabel("APC")
        logo.setObjectName("Logo")
        layout.addWidget(logo)
        
        # Navigation buttons with icons
        self.btn_home = SidebarButton("Home", "home")
        self.btn_timer = SidebarButton("Focus Mode", "timer")
        self.btn_analytics = SidebarButton("Analytics", "analytics")
        self.btn_blocking = SidebarButton("Blocking", "shield")
        self.btn_settings = SidebarButton("Settings", "settings")
        self.btn_achievements = SidebarButton("Achievements", "trophy")
        
        # Add buttons to layout
        for btn in [self.btn_home, self.btn_timer, self.btn_analytics, 
                   self.btn_blocking, self.btn_settings, self.btn_achievements]:
            layout.addWidget(btn)
        
        layout.addStretch()
        
        return sidebar
    
    def _create_content(self) -> QWidget:
        """Create the main content area."""
        content = QWidget()
        layout = QVBoxLayout(content)
        layout.setContentsMargins(32, 32, 32, 32)
        layout.setSpacing(24)
        
        # Page title
        page_title = QLabel("Dashboard")
        page_title.setObjectName("pageTitle")  # QSS selector: #pageTitle
        layout.addWidget(page_title)
        
        # Subtitle
        subtitle = QLabel("Welcome to your productivity dashboard")
        subtitle.setObjectName("Subtitle")
        layout.addWidget(subtitle)
        
        # Hero timer card
        hero_card = self._create_hero_timer()
        layout.addWidget(hero_card, alignment=Qt.AlignCenter)
        
        # Chart container card
        chart_card = self._create_chart_card()
        layout.addWidget(chart_card)
        
        layout.addStretch()
        
        return content
    
    def _create_hero_timer(self) -> QFrame:
        """Create the hero timer card with class selector."""
        card = QFrame()
        # Method 1: Using setProperty for class selector
        card.setProperty("class", "hero")  # QSS selector: .hero
        # Alternative: card.setObjectName("hero") also works
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(16)
        
        # Timer display
        timer_label = QLabel("25:00")
        timer_label.setObjectName("Timer")
        timer_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(timer_label)
        
        # Phase badge
        phase_label = QLabel("Focus")
        phase_label.setObjectName("Badge")
        phase_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(phase_label)
        
        # Status
        status_label = QLabel("Blocking: Inactive")
        status_label.setObjectName("StatusLabel")
        status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(status_label)
        
        return card
    
    def _create_chart_card(self) -> QFrame:
        """Create the chart container card with ID selector."""
        card = QFrame()
        card.setObjectName("chartCard")  # QSS selector: #chartCard
        
        layout = QVBoxLayout(card)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)
        
        # Chart title
        chart_title = QLabel("Productivity Analytics")
        chart_title.setObjectName("H2")
        layout.addWidget(chart_title)
        
        # Chart placeholder (no actual chart library needed)
        chart_placeholder = QFrame()
        chart_placeholder.setMinimumHeight(300)
        chart_placeholder.setStyleSheet("""
            background: #F8F9FA;
            border: 2px dashed #E5E8ED;
            border-radius: 12px;
        """)
        
        placeholder_label = QLabel("Chart Container\n(Placeholder)")
        placeholder_label.setAlignment(Qt.AlignCenter)
        placeholder_label.setStyleSheet("color: #6E7680; font-size: 16px;")
        
        placeholder_layout = QVBoxLayout(chart_placeholder)
        placeholder_layout.addWidget(placeholder_label)
        
        layout.addWidget(chart_placeholder)
        
        # Example buttons with different classes
        button_layout = QHBoxLayout()
        button_layout.setSpacing(12)
        
        # Primary button
        primary_btn = QPushButton("Primary Action")
        primary_btn.setProperty("class", "primary")  # QSS selector: .primary
        button_layout.addWidget(primary_btn)
        
        # Secondary button
        secondary_btn = QPushButton("Secondary Action")
        secondary_btn.setProperty("class", "secondary")  # QSS selector: .secondary
        button_layout.addWidget(secondary_btn)
        
        # Accent button
        accent_btn = QPushButton("Accent Action")
        accent_btn.setProperty("class", "accent")  # QSS selector: .accent
        button_layout.addWidget(accent_btn)
        
        layout.addLayout(button_layout)
        
        return card


def main():
    """Main entry point for the theme demo."""
    app = QApplication(sys.argv)
    
    # Load the light theme
    load_theme(app)
    
    # Create and show the demo window
    window = ThemeDemoWindow()
    window.show()
    
    print("✅ Theme demo window opened")
    print("📝 This demonstrates:")
    print("   - Sidebar with icons (#Sidebar)")
    print("   - Page title (#pageTitle)")
    print("   - Hero timer card (.hero)")
    print("   - Chart container (#chartCard)")
    print("   - Button classes (.primary, .secondary, .accent)")
    
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()

