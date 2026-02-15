#!/usr/bin/env python3
"""
Test script for the integrated blocking system.
This tests the new feature where blocking activates with the focus timer.
"""

import sys
import os
import time
from PyQt5 import QtWidgets

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_integrated_blocking():
    """Test the integrated blocking system."""
    print("🎯 Testing Integrated Blocking System")
    print("=" * 50)
    
    try:
        from gui.main_window import PomodoroController
        from voice.tts import SpeechService
        from monitoring.web_blocker import WebBlocker
        from gui.blocking_config import BlockingConfigPage
        
        # Create test components
        app = QtWidgets.QApplication(sys.argv)
        speech = SpeechService()
        web_blocker = WebBlocker()
        blocking_config = BlockingConfigPage(speech, web_blocker)
        
        # Set up test blocking configuration
        blocking_config.blocked_apps = ["chrome.exe", "discord.exe", "spotify.exe"]
        blocking_config.blocked_domains = ["facebook.com", "youtube.com", "twitter.com"]
        blocking_config.app_blocking_enabled.setChecked(True)
        blocking_config.web_blocking_enabled.setChecked(True)
        
        # Create pomodoro controller with blocking integration
        pomodoro = PomodoroController(speech, web_blocker, blocking_config)
        
        print("✅ Integrated blocking system loaded")
        print(f"📱 Blocked apps: {blocking_config.blocked_apps}")
        print(f"🌐 Blocked domains: {blocking_config.blocked_domains}")
        print()
        
        # Test 1: Start focus session (should activate blocking)
        print("🔄 Test 1: Starting focus session...")
        pomodoro.start()
        time.sleep(2)
        
        if pomodoro.blocking_enabled:
            print("✅ Blocking activated with focus timer!")
        else:
            print("❌ Blocking not activated")
        
        print()
        
        # Test 2: Pause session (should deactivate blocking)
        print("🔄 Test 2: Pausing focus session...")
        pomodoro.pause()
        time.sleep(2)
        
        if not pomodoro.blocking_enabled:
            print("✅ Blocking deactivated when paused!")
        else:
            print("❌ Blocking still active after pause")
        
        print()
        
        # Test 3: Resume session (should reactivate blocking)
        print("🔄 Test 3: Resuming focus session...")
        pomodoro.start()
        time.sleep(2)
        
        if pomodoro.blocking_enabled:
            print("✅ Blocking reactivated when resumed!")
        else:
            print("❌ Blocking not reactivated")
        
        print()
        
        # Test 4: Reset session (should deactivate blocking)
        print("🔄 Test 4: Resetting focus session...")
        pomodoro.reset()
        time.sleep(2)
        
        if not pomodoro.blocking_enabled:
            print("✅ Blocking deactivated when reset!")
        else:
            print("❌ Blocking still active after reset")
        
        print()
        print("🎯 How to use in the application:")
        print("1. Configure blocked apps/websites in '🛡️ Blocking' tab")
        print("2. Go to '⏱️ Focus Mode' tab")
        print("3. Click 'Start' - blocking will automatically activate!")
        print("4. When you pause/reset, blocking will deactivate")
        print("5. During breaks, blocking is disabled")
        print("6. When focus resumes, blocking reactivates")
        
    except ImportError as e:
        print(f"❌ Error importing modules: {e}")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_integrated_blocking()
