# APC Modern React UI - Setup Guide

## Overview

This is a modern, colorful React + TailwindCSS UI skin for the APC application. **No backend logic changes required** - all components maintain existing props, IDs, and callbacks for compatibility.

## Installation

```bash
# Install dependencies
npm install
# or
yarn install

# Install icon library (optional - fallback icons included)
npm install lucide-react
```

## File Structure

```
react-ui/
├── src/
│   ├── components/
│   │   ├── ThemeProvider.jsx      # Theme context provider
│   │   ├── ThemeToggle.jsx        # Theme switcher component
│   │   ├── Sidebar.jsx             # Navigation sidebar
│   │   ├── DashboardPage.jsx      # Dashboard page
│   │   ├── FocusPage.jsx          # Focus mode page
│   │   ├── AnalyticsPage.jsx      # Analytics page
│   │   ├── BlockingPage.jsx       # Blocking page (FIXED LAYOUT)
│   │   ├── SettingsPage.jsx       # Settings page
│   │   ├── AchievementsPage.jsx   # Achievements page
│   │   └── icons/
│   │       └── index.js           # Icon components
│   ├── styles/
│   │   └── globals.css            # Global styles + CSS variables
│   └── App.jsx                    # Main app component
├── tailwind.config.js             # Tailwind configuration
└── README.md                      # This file
```

## Files to Replace/Update

### 1. **Replace These Components:**
- `src/components/Sidebar.jsx` - New sidebar with icons
- `src/components/BlockingPage.jsx` - **FIXED LAYOUT** with three clear zones
- `src/components/DashboardPage.jsx` - Modern dashboard
- `src/components/FocusPage.jsx` - Hero timer design
- `src/components/AnalyticsPage.jsx` - Chart container
- `src/components/SettingsPage.jsx` - Modern toggles
- `src/components/AchievementsPage.jsx` - Grid layout with hover effects

### 2. **Add These Files:**
- `src/components/ThemeProvider.jsx` - Theme context
- `src/components/ThemeToggle.jsx` - Theme switcher
- `src/components/icons/index.js` - Icon components
- `src/styles/globals.css` - Global styles
- `tailwind.config.js` - Tailwind config

### 3. **Update These Files:**
- `src/App.jsx` - Wrap with `<ThemeProvider>`
- Your routing file - Use the new components

## Integration Steps

### Step 1: Update App.jsx

Wrap your app with `ThemeProvider`:

```jsx
import { ThemeProvider } from './components/ThemeProvider';
import { ThemeToggle } from './components/ThemeToggle';

function App() {
  return (
    <ThemeProvider>
      <ThemeToggle />
      {/* Your existing app structure */}
    </ThemeProvider>
  );
}
```

### Step 2: Replace Components

Replace your existing page components with the new ones. **Keep all existing props and callbacks** - the new components accept the same props:

```jsx
// Example: BlockingPage
<BlockingPage
  blockedApps={blockedApps}
  blockedDomains={blockedDomains}
  onAddApp={handleAddApp}  // Your existing handler
  onRemoveApp={handleRemoveApp}
  // ... all other existing props
/>
```

### Step 3: Preserve Element IDs

All components maintain existing IDs for backend compatibility:
- `#sidebar`
- `#blocking-page`
- `#focus-page`
- `#dashboard-page`
- `#btn-save-config`, `#btn-load-config`, `#btn-reset-defaults`
- etc.

## Theme System

### Light/Dark Toggle

The theme toggle switches between light and dark modes using CSS variables:

```jsx
// Toggle theme
const { toggleTheme } = useTheme();
```

### Color Presets

Three presets available:
- **Ocean** (default): Purple → Cyan gradient
- **Sunset**: Orange → Pink gradient
- **Mint**: Green → Cyan gradient

Switch presets:
```jsx
const { changePreset } = useTheme();
changePreset('sunset');
```

### CSS Variables

All colors use CSS variables for easy customization:

```css
--accent-color: #7c3aed;
--accent-gradient: linear-gradient(90deg, #7c3aed, #06b6d4);
--bg-primary: #F7FAFB;
--card-bg: #FFFFFF;
--text-primary: #0f172a;
```

## Blocking Page - Fixed Layout

The Blocking page now has three clear zones:

1. **Top Zone**: Segmented control tabs (App Blocking, Website Blocking, Quick Actions)
2. **Middle Zone**: 
   - Left: Scrollable blocked list with remove buttons
   - Right: Add/Remove input with category pills
3. **Bottom Zone**: Three action buttons (Save, Load, Reset)

## Styling Guide

### Cards

```jsx
<div className="card card-compact">  // Compact padding
<div className="card card-spacious"> // Spacious padding
<div className="card hero">          // Hero card (for timer)
```

### Buttons

```jsx
<button className="btn-primary">Primary</button>
<button className="btn-secondary">Secondary</button>
<button className="btn-danger">Danger</button>
```

### Badges

```jsx
<span className="badge badge-success">Enabled</span>
<span className="badge badge-danger">Disabled</span>
```

## Animations

All components include:
- Fade-in on page load (`animate-fade-in-up`)
- Hover effects (lift, shadow increase)
- Smooth transitions (150ms)

## Accessibility

- All interactive elements have `aria-label`
- Focus rings on keyboard navigation
- Proper semantic HTML
- Color contrast meets WCAG AA standards

## Backend Compatibility

✅ **All existing props preserved**
✅ **All element IDs maintained**
✅ **All callbacks use same names**
✅ **No backend logic changes required**

Simply replace the components and wire up your existing handlers.

## Customization

### Change Accent Colors

Edit `src/styles/globals.css`:

```css
:root {
  --accent-color: #your-color;
  --accent-gradient: linear-gradient(90deg, #color1, #color2);
}
```

### Adjust Spacing

Edit `tailwind.config.js`:

```js
theme: {
  extend: {
    spacing: {
      // Your custom spacing
    }
  }
}
```

## Troubleshooting

### Icons not showing

Install lucide-react or use the fallback icons in `src/components/icons/index.js`.

### Theme not applying

Make sure `ThemeProvider` wraps your app and `globals.css` is imported.

### Styles not working

Check that Tailwind is configured correctly and `globals.css` is imported in your entry file.

## Notes

- All components are functional components using hooks
- No class components - fully modern React
- Tailwind utility-first approach
- CSS variables for theming
- Responsive design (mobile-friendly)

## License

Same as your APC project.

