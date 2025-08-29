#!/usr/bin/env python3
"""
Simple test to show how app blocking detection works.
"""

def test_app_detection():
    """Test app blocking detection logic."""
    print("📱 App Blocking Detection Test")
    print("=" * 40)
    
    # Simulate blocked apps list
    blocked_apps = ["chrome.exe", "discord.exe", "spotify.exe", "netflix.exe"]
    
    print(f"📋 Blocked apps: {blocked_apps}")
    print()
    
    # Test different app names
    test_apps = [
        "code.exe",
        "chrome.exe", 
        "notepad.exe",
        "discord.exe",
        "pycharm64.exe",
        "spotify.exe"
    ]
    
    print("🔄 Testing app detection:")
    print()
    
    for app_name in test_apps:
        # Check if app is blocked
        is_blocked = app_name.lower() in [app.lower() for app in blocked_apps]
        
        if is_blocked:
            print(f"  {app_name}: 🚫 BLOCKED - Would trigger alert!")
        else:
            print(f"  {app_name}: ✅ ALLOWED")
    
    print()
    print("💡 How app blocking works:")
    print("• Apps are NOT force-closed")
    print("• When you switch to a blocked app:")
    print("  - You get a motivational message")
    print("  - Voice alert plays")
    print("  - Activity is logged as unproductive")
    print("• The app continues running normally")
    print()
    print("🎯 To test in real usage:")
    print("1. Add apps to blocked list in the application")
    print("2. Switch to those apps")
    print("3. You'll see alerts and motivational messages")

if __name__ == "__main__":
    test_app_detection()
