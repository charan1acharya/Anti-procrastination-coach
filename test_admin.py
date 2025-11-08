"""Simple test script to check if running as administrator."""
import subprocess
import sys
import ctypes

def is_admin():
    """Check if running as administrator."""
    try:
        # Method 1: Check with net session
        result = subprocess.run(['net', 'session'], 
                              stderr=subprocess.DEVNULL, 
                              stdin=subprocess.DEVNULL,
                              capture_output=True,
                              timeout=5)
        if result.returncode == 0:
            return True
        
        # Method 2: Check with ctypes (Windows API)
        try:
            return ctypes.windll.shell32.IsUserAnAdmin() != 0
        except:
            pass
        
        return False
    except Exception as e:
        print(f"Error checking admin: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("Admin Privilege Checker")
    print("=" * 50)
    print()
    
    admin = is_admin()
    
    if admin:
        print("✅ SUCCESS: Running as Administrator!")
        print()
        print("You can now run the main application:")
        print("  python main.py")
    else:
        print("❌ FAILED: NOT running as Administrator")
        print()
        print("Please run this script as Administrator:")
        print("  1. Right-click this file")
        print("  2. Select 'Run as administrator'")
        print("  3. Click 'Yes' on the UAC prompt")
        print()
        print("Or use the batch file: run_as_admin.bat")
    
    print()
    print("Press Enter to exit...")
    input()

