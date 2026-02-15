"""
Quick test to verify theme is loading correctly
"""

import os
import sys

# Check if theme file exists
theme_path = os.path.join("gui", "apc_theme.qss")
if os.path.exists(theme_path):
    print(f"✅ Theme file found: {theme_path}")
    with open(theme_path, "r", encoding="utf-8") as f:
        content = f.read()
        print(f"✅ Theme file size: {len(content)} bytes")
        print(f"✅ First 200 chars: {content[:200]}...")
else:
    print(f"❌ Theme file NOT found: {theme_path}")
    print(f"   Current directory: {os.getcwd()}")
    print(f"   Files in gui/: {os.listdir('gui') if os.path.exists('gui') else 'gui/ not found'}")

# Check icons
icons_dir = os.path.join("assets", "icons")
if os.path.exists(icons_dir):
    icons = [f for f in os.listdir(icons_dir) if f.endswith('.svg')]
    print(f"\n✅ Icons found: {len(icons)}")
    for icon in icons:
        print(f"   - {icon}")
else:
    print(f"\n❌ Icons directory NOT found: {icons_dir}")

# Try loading the theme
print("\n" + "="*50)
print("Testing theme loading...")
print("="*50)

try:
    from PyQt5 import QtWidgets
    app = QtWidgets.QApplication(sys.argv)
    
    theme_path = os.path.join("gui", "apc_theme.qss")
    if os.path.exists(theme_path):
        with open(theme_path, "r", encoding="utf-8") as f:
            stylesheet = f.read()
            app.setStyleSheet(stylesheet)
            print(f"✅ Stylesheet applied successfully!")
            print(f"   Stylesheet length: {len(stylesheet)} characters")
    else:
        print(f"❌ Theme file not found for loading test")
        
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*50)
print("Test complete!")
print("="*50)

