# APC Light Theme - Setup Guide

## Quick Start

This guide shows you how to apply the bright, colorful light theme to your APC application.

## File Placement

### 1. Theme File
Place `apc_theme_light.qss` in:
```
APC/gui/apc_theme_light.qss
```

### 2. Icons
Place all 6 SVG icons in:
```
APC/assets/icons/home.svg
APC/assets/icons/timer.svg
APC/assets/icons/analytics.svg
APC/assets/icons/shield.svg
APC/assets/icons/settings.svg
APC/assets/icons/trophy.svg
```

## Loading the Theme

### In your main application file (e.g., `main.py`):

```python
from PyQt5.QtWidgets import QApplication
import os

app = QApplication([])

# Load the light theme
theme_path = os.path.join("gui", "apc_theme_light.qss")
if os.path.exists(theme_path):
    with open(theme_path, "r", encoding="utf-8") as f:
        app.setStyleSheet(f.read())
```

Or simply:
```python
app.setStyleSheet(open("gui/apc_theme_light.qss", "r", encoding="utf-8").read())
```

## Assigning Icons to Navigation Buttons

### Example: Adding icons to sidebar buttons

```python
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QPushButton
import os

# Helper function to load icons
def load_icon(icon_name):
    icon_path = os.path.join("assets", "icons", f"{icon_name}.svg")
    if os.path.exists(icon_path):
        return QIcon(icon_path)
    return QIcon()

# Create navigation buttons with icons
btn_home = QPushButton("Home")
btn_home.setIcon(load_icon("home"))
btn_home.setIconSize(QSize(20, 20))

btn_timer = QPushButton("Focus Mode")
btn_timer.setIcon(load_icon("timer"))
btn_timer.setIconSize(QSize(20, 20))

btn_analytics = QPushButton("Analytics")
btn_analytics.setIcon(load_icon("analytics"))
btn_analytics.setIconSize(QSize(20, 20))

btn_blocking = QPushButton("Blocking")
btn_blocking.setIcon(load_icon("shield"))
btn_blocking.setIconSize(QSize(20, 20))

btn_settings = QPushButton("Settings")
btn_settings.setIcon(load_icon("settings"))
btn_settings.setIconSize(QSize(20, 20))

btn_achievements = QPushButton("Achievements")
btn_achievements.setIcon(load_icon("trophy"))
btn_achievements.setIconSize(QSize(20, 20))
```

## Setting ObjectNames and Classes

### Using `setObjectName()` for ID selectors:

```python
# Sidebar with ID selector
sidebar = QFrame()
sidebar.setObjectName("Sidebar")

# Page title with ID selector
page_title = QLabel("Dashboard")
page_title.setObjectName("pageTitle")

# Chart card with ID selector
chart_card = QFrame()
chart_card.setObjectName("chartCard")
```

### Using `setProperty()` for class selectors:

```python
from PyQt5.QtCore import Qt

# Hero timer card with class
timer_card = QFrame()
timer_card.setProperty("class", "hero")

# Regular card with class
info_card = QFrame()
info_card.setProperty("class", "card")
```

### Alternative: Using `setObjectName()` with class-like names:

```python
# For QSS selector `.card`
card = QFrame()
card.setObjectName("card")  # Works with `.card` selector

# For QSS selector `.hero`
hero_card = QFrame()
hero_card.setObjectName("hero")  # Works with `.hero` selector
```

## QSS Selector Reference

| Widget Type | Selector | Method |
|------------|----------|--------|
| Sidebar | `#Sidebar` | `setObjectName("Sidebar")` |
| Page Title | `#pageTitle` | `setObjectName("pageTitle")` |
| Chart Card | `#chartCard` | `setObjectName("chartCard")` |
| Hero Card | `.hero` | `setProperty("class", "hero")` or `setObjectName("hero")` |
| Regular Card | `.card` | `setProperty("class", "card")` or `setObjectName("card")` |
| Primary Button | `.primary` | `setProperty("class", "primary")` |
| Secondary Button | `.secondary` | `setProperty("class", "secondary")` |
| Accent Button | `.accent` | `setProperty("class", "accent")` |

## Color Palette

- **Background**: `#F4F6F9` (light gray)
- **Card**: `#FFFFFF` (white)
- **Primary**: `#6C63FF` (purple)
- **Secondary**: `#2BBF9A` (teal)
- **Accent**: `#FFB86B` (warm orange)
- **Muted Text**: `#6E7680` (gray)
- **Dark Text**: `#111214` (near black)

## Example Usage

See `ui_theme_loader.py` for a complete working example that demonstrates:
- Loading the theme
- Creating a sidebar with icons
- Using hero cards
- Setting up chart containers
- Applying objectNames and classes

## Notes

- All file paths are relative to the project root
- Icons gracefully fall back if files are missing
- The theme is compatible with PyQt5 and PySide2
- All existing widget objectNames are preserved for compatibility

