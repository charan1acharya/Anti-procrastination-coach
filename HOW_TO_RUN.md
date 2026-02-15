# 🚀 How to Run APC

## Quick Start (3 Steps)

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application
```bash
python main.py
```

That's it! The app will launch with the modern UI theme.

---

## Running with Admin Privileges (Recommended)

**For website blocking to work**, you need administrator privileges:

### Option 1: Use the Batch File (Easiest)
```bash
# Double-click or run:
run_as_admin.bat
```

### Option 2: Run Python as Admin
1. Right-click on Command Prompt or PowerShell
2. Select "Run as administrator"
3. Navigate to the APC folder
4. Run: `python main.py`

---

## What You'll See

When the app launches:
- **Sidebar** on the left with navigation (Home, Focus Mode, Analytics, etc.)
- **Dashboard** page showing your current app, stats, and motivation
- **Modern dark theme** with colorful accents

---

## Using the New Themes

The app automatically loads themes in this order:
1. `gui/apc_theme.qss` (dark theme - default)
2. `gui/apc_theme_light.qss` (light theme - if you want to switch)
3. `gui/styles.qss` (fallback)

To switch themes, you can:
- Rename `apc_theme.qss` to `styles.qss` and `apc_theme_light.qss` to `apc_theme.qss`
- Or modify `main.py` to load a specific theme

---

## Troubleshooting

### App won't start?
```bash
# Check if all dependencies are installed
pip install -r requirements.txt

# Test the installation
python test_app.py
```

### Icons not showing?
- Make sure `assets/icons/` folder exists with SVG files
- Icons are optional - app works without them

### Theme not loading?
- Check that `gui/apc_theme.qss` exists
- App will fall back to `styles.qss` if not found

### Website blocking not working?
- **Must run as administrator** (use `run_as_admin.bat`)
- Check Windows firewall settings

---

## Development Mode

If you're developing:
```bash
# Run with verbose logging
python main.py

# Test specific features
python test_app.py
python test_blocking_now.py
```

---

## File Structure

```
APC/
├── main.py              ← Run this file
├── run_as_admin.bat     ← Run as admin (recommended)
├── gui/
│   ├── apc_theme.qss    ← Dark theme (auto-loaded)
│   ├── apc_theme_light.qss ← Light theme
│   └── main_window.py   ← Main UI code
├── assets/
│   └── icons/          ← SVG icons (optional)
└── data/               ← App data (auto-created)
```

---

## Quick Commands Reference

```bash
# Normal run
python main.py

# Run as admin (Windows)
run_as_admin.bat

# Install dependencies
pip install -r requirements.txt

# Test installation
python test_app.py
```

---

## Need Help?

- Check `QUICK_START.md` for feature overview
- Check `README.md` for detailed documentation
- Check `BLOCKING_CONFIGURATION_GUIDE.md` for blocking setup

---

**That's it! Just run `python main.py` and you're good to go! 🎉**

