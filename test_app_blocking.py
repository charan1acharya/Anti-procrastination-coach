#!/usr/bin/env python3
"""
Test script to demonstrate app blocking detection.
This shows how the app blocking system works.
"""

import sys
import os
import time
from PyQt5 import QtWidgets

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_app_blocking():
    """Test the app blocking detection system."""
    print("📱 Testing App Blocking Detection")
    print("=" * 50)
    
    try:
        from monitoring.app_monitor import ActiveAppMonitor
        from gui.main_window import HomePage
        from voice.tts import SpeechService
        from monitoring.web_blocker import WebBlocker
        
        # Create a test home page
        app = QtWidgets.QApplication(sys.argv)
        speech = SpeechService()
        app_monitor = ActiveAppMonitor(lambda x: None)
        web_blocker = WebBlocker()
        home_page = HomePage(speech, app_monitor, web_blocker)
        
        # Set blocked apps
        home_page.set_blocked_apps(["chrome.exe", "discord.exe", "spotify.exe"])
        
        print("✅ App blocking system loaded")
        print(f"📋 Blocked apps: {home_page.blocked_apps}")
        print()
        
        # Simulate app changes
        test_apps = [
            ("code.exe", "Productive app - should be allowed"),
            ("chrome.exe", "BLOCKED APP - should trigger alert"),
            ("notepad.exe", "Productive app - should be allowed"),
            ("discord.exe", "BLOCKED APP - should trigger alert"),
            ("pycharm64.exe", "Productive app - should be allowed")
        ]
        
        print("🔄 Simulating app switches:")
        print()
        
        for app_name, description in test_apps:
            print(f"Switching to: {app_name}")
            print(f"  Description: {description}")
            
            # Simulate the app change
            home_page._on_app_change_safe(app_name)
            
            # Check if it would trigger an alert
            is_blocked = app_name.lower() in [app.lower() for app in home_page.blocked_apps]
            
            if is_blocked:
                print(f"  🚫 RESULT: Would trigger distraction alert!")
                print(f"  💬 Message: {home_page.motivation.toPlainText()}")
            else:
                print(f"  ✅ RESULT: Allowed app")
            
            print()
            time.sleep(1)  # Small delay for readability
        
        print("🎯 How to test in real usage:")
        print("1. Add apps to blocked list in '🛡️ Blocking' tab")
        print("2. Switch to those apps in real life")
        print("3. You'll see motivational messages and hear voice alerts")
        print("4. The app will still run, but you'll be reminded to stay focused")
        
    except ImportError as e:
        print(f"❌ Error importing modules: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_app_blocking()
