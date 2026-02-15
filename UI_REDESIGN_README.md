# APC UI Redesign - Documentation

## Overview
This document describes the UI redesign for APC (Anti-Procrastination Companion). The redesign provides a modern, polished interface inspired by VS Code, Notion, and Figma while maintaining full backend compatibility.

## Files Changed

### New Files Created
1. **`gui/apc_theme.qss`** - Modern QSS stylesheet with polished design
2. **`assets/icons/home.svg`** - Home navigation icon
3. **`assets/icons/focus.svg`** - Focus Mode navigation icon
4. **`assets/icons/analytics.svg`** - Analytics navigation icon
5. **`assets/icons/blocking.svg`** - Blocking navigation icon
6. **`assets/icons/settings.svg`** - Settings navigation icon
7. **`assets/icons/achievements.svg`** - Achievements navigation icon

### Modified Files
1. **`gui/main_window.py`** - Added icon loading for sidebar buttons (UI-only change)
2. **`main.py`** - Updated stylesheet loading to prefer `apc_theme.qss` with fallback to `styles.qss`

## How to Use

### Loading the New Theme
The new theme is automatically loaded when you run the application. The app will:
1. First try to load `gui/apc_theme.qss`
2. Fall back to `gui/styles.qss` if the new theme is not found

**Manual loading (if needed):**
```python
# In main.py, the load_stylesheet function automatically handles this
app.setStyleSheet(open("gui/apc_theme.qss", "r").read())
```

## Design Features

### Color Palette
- **Background**: `#111217` (very dark charcoal)
- **Surface/Cards**: `#1F2226` / `#181A1D` (slightly lighter)
- **Primary Accent**: `#2B8BFF` (blue)
- **Secondary Accent**: `#5CE1A2` (green for success states)
- **Text**: `#EAF1F8` (soft white) and `#9AA6B2` (muted gray)

### Key Design Elements
- **Sidebar**: Compact width with rounded active items, icons, and soft blue accent
- **Cards**: Rounded corners (12-16px), subtle shadows, and elevation
- **Hero Timer**: Prominent centered card with large numeric display
- **Buttons**: Pill-style with gradients for primary actions
- **Typography**: Modern hierarchy with clear visual distinction

## ObjectNames Preserved

All existing widget objectNames have been preserved for backend compatibility:
- `Sidebar`, `Logo`
- `H1`, `H2`, `Subtitle`, `StatusLabel`, `StatsLabel`
- `Timer`, `Badge`
- `CardWidget`, `AchievementCard`, `AchievementCardLocked`
- All button, input, and form widget names remain unchanged

## New ObjectNames (Optional)

No new required objectNames were added. The design uses existing objectNames and CSS classes for styling.

## Backend Compatibility

✅ **No backend logic changed**
✅ **No function/variable names modified**
✅ **No signals/slots altered**
✅ **All widget references preserved**

The redesign is purely visual and maintains 100% backend compatibility.

## Icon System

Icons are loaded from `assets/icons/` as SVG files. If icons are missing, the app gracefully falls back to text-only buttons without errors.

## Notes

- The old `styles.qss` file remains as a fallback
- All transitions use 150ms for smooth hover effects
- Focus states include keyboard navigation rings
- The design is responsive and maintains proper spacing

