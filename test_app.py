#!/usr/bin/env python3
"""
Simple test script for APC core functionality.
Run this to verify that all components work correctly.
"""

import sys
import os
import time

# Add the current directory to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_voice():
    """Test the voice TTS system."""
    print("🔊 Testing Voice System...")
    try:
        from voice.tts import SpeechService
        speech = SpeechService()
        speech.say("Voice system test successful!")
        print("✅ Voice system working")
        return True
    except Exception as e:
        print(f"❌ Voice system failed: {e}")
        return False

def test_analytics():
    """Test the analytics database system."""
    print("📊 Testing Analytics System...")
    try:
        from analytics.logger import log_activity, get_streak_info, get_achievements
        from analytics.charts import ProductivityChart
        
        # Test logging
        log_activity(int(time.time()), "test_app", True, 60)
        print("✅ Activity logging working")
        
        # Test streak info
        streak_info = get_streak_info()
        print(f"✅ Streak info: {streak_info}")
        
        # Test achievements
        achievements = get_achievements()
        print(f"✅ Found {len(achievements)} achievements")
        
        # Test chart creation (without displaying)
        chart = ProductivityChart()
        print("✅ Chart system working")
        
        return True
    except Exception as e:
        print(f"❌ Analytics system failed: {e}")
        return False

def test_monitoring():
    """Test the monitoring systems."""
    print("👁️ Testing Monitoring Systems...")
    try:
        from monitoring.app_monitor import ActiveAppMonitor, is_disallowed
        from monitoring.webcam_monitor import DrowsinessMonitor
        
        # Test app monitor
        app_monitor = ActiveAppMonitor(lambda x: print(f"App changed: {x}"))
        print("✅ App monitor created")
        
        # Test disallowed check
        result = is_disallowed("chrome.exe", ["code.exe", "pycharm64.exe"])
        print(f"✅ Disallowed check: {result}")
        
        # Test webcam monitor
        webcam_monitor = DrowsinessMonitor(lambda: print("Drowsiness detected!"))
        print("✅ Webcam monitor created")
        
        return True
    except Exception as e:
        print(f"❌ Monitoring system failed: {e}")
        return False

def test_quotes():
    """Test the quotes system."""
    print("💬 Testing Quotes System...")
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        quotes_path = os.path.join(base_dir, "data", "quotes.txt")
        
        if os.path.exists(quotes_path):
            with open(quotes_path, "r", encoding="utf-8") as f:
                quotes = [line.strip() for line in f.readlines() if line.strip()]
            print(f"✅ Loaded {len(quotes)} quotes")
            return True
        else:
            print("❌ Quotes file not found")
            return False
    except Exception as e:
        print(f"❌ Quotes system failed: {e}")
        return False

def test_blocked_domains():
    """Test the blocked domains system."""
    print("🚫 Testing Blocked Domains System...")
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        domains_path = os.path.join(base_dir, "data", "blocked_domains.txt")
        apps_path = os.path.join(base_dir, "data", "blocked_apps.txt")
        
        # Test blocked domains
        if os.path.exists(domains_path):
            with open(domains_path, "r", encoding="utf-8") as f:
                domains = [line.strip() for line in f.readlines() if line.strip()]
            print(f"✅ Loaded {len(domains)} blocked domains")
        else:
            print("❌ Blocked domains file not found")
            return False
        
        # Test blocked apps
        if os.path.exists(apps_path):
            with open(apps_path, "r", encoding="utf-8") as f:
                apps = [line.strip() for line in f.readlines() if line.strip() and not line.startswith('#')]
            print(f"✅ Loaded {len(apps)} blocked apps")
        else:
            print("❌ Blocked apps file not found")
            return False
            
        # Test web blocker
        try:
            from monitoring.web_blocker import WebBlocker
            web_blocker = WebBlocker()
            if web_blocker.load_blocked_domains(domains_path):
                print("✅ Web blocker created and domains loaded")
                status = web_blocker.get_status()
                print(f"✅ Web blocker status: {status['blocked_domains_count']} domains ready")
            else:
                print("❌ Failed to load domains into web blocker")
                return False
        except ImportError:
            print("⚠️ Web blocker module not available")
        
        # Test blocking configuration page
        try:
            from gui.blocking_config import BlockingConfigPage
            print("✅ Blocking configuration page module available")
        except ImportError:
            print("⚠️ Blocking configuration page module not available")
        
        return True
    except Exception as e:
        print(f"❌ Blocked domains system failed: {e}")
        return False

def main():
    """Run all tests."""
    print("🧪 APC Core Functionality Test")
    print("=" * 40)
    
    tests = [
        test_quotes,
        test_blocked_domains,
        test_analytics,
        test_monitoring,
        test_voice,
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"📈 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! APC is ready to use.")
        return 0
    else:
        print("⚠️ Some tests failed. Check the output above for details.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
