"""
Theme Toggle Helper - UI Only
Switches between dark and light themes without touching backend logic.
"""

import os
from PyQt5 import QtWidgets


def toggle_theme(app: QtWidgets.QApplication, current_theme: str = "dark") -> str:
    """
    Toggle between dark and light themes.
    
    Args:
        app: QApplication instance
        current_theme: Current theme ("dark" or "light")
    
    Returns:
        New theme name ("dark" or "light")
    
    Usage:
        theme = "dark"
        def on_theme_toggle():
            global theme
            theme = toggle_theme(app, theme)
        
        theme_btn.clicked.connect(on_theme_toggle)
    """
    # Determine new theme
    new_theme = "light" if current_theme == "dark" else "dark"
    
    # Load appropriate stylesheet
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    if new_theme == "light":
        qss_path = os.path.join(base_dir, "gui", "apc_theme_light.qss")
    else:
        qss_path = os.path.join(base_dir, "gui", "apc_theme.qss")
    
    # Fallback to dark theme if light theme doesn't exist
    if not os.path.exists(qss_path) and new_theme == "light":
        qss_path = os.path.join(base_dir, "gui", "apc_theme.qss")
    
    # Load and apply stylesheet
    if os.path.exists(qss_path):
        try:
            with open(qss_path, "r", encoding="utf-8") as f:
                app.setStyleSheet(f.read())
            print(f"✅ Theme switched to: {new_theme}")
            return new_theme
        except Exception as e:
            print(f"❌ Error loading theme: {e}")
            return current_theme
    
    return current_theme


def get_theme_path(theme: str = "dark") -> str:
    """
    Get the path to a theme file.
    
    Args:
        theme: Theme name ("dark" or "light")
    
    Returns:
        Path to theme file
    """
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    if theme == "light":
        return os.path.join(base_dir, "gui", "apc_theme_light.qss")
    else:
        return os.path.join(base_dir, "gui", "apc_theme.qss")

