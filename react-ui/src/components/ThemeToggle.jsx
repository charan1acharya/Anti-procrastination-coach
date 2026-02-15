/**
 * ThemeToggle Component
 * 
 * Place in top-right or top-left of your layout
 */

import React from 'react';
import { useTheme } from './ThemeProvider';
import { Moon, Sun, Palette } from 'lucide-react';

export const ThemeToggle = () => {
  const { theme, toggleTheme, preset, changePreset } = useTheme();
  const [showPresets, setShowPresets] = React.useState(false);

  const presets = [
    { name: 'Ocean', value: 'ocean', colors: ['#7c3aed', '#06b6d4'] },
    { name: 'Sunset', value: 'sunset', colors: ['#f97316', '#ec4899'] },
    { name: 'Mint', value: 'mint', colors: ['#10b981', '#06b6d4'] },
  ];

  return (
    <div className="fixed top-4 right-4 z-50 flex items-center gap-2">
      {/* Preset Selector */}
      <div className="relative">
        <button
          onClick={() => setShowPresets(!showPresets)}
          className="p-2 rounded-lg bg-card hover:shadow-md transition-all duration-150"
          aria-label="Change color preset"
          style={{ backgroundColor: 'var(--card-bg)' }}
        >
          <Palette className="w-5 h-5" style={{ color: 'var(--accent-color)' }} />
        </button>
        {showPresets && (
          <div 
            className="absolute top-full right-0 mt-2 p-2 rounded-xl shadow-lg"
            style={{ backgroundColor: 'var(--card-bg)' }}
          >
            {presets.map(p => (
              <button
                key={p.value}
                onClick={() => {
                  changePreset(p.value);
                  setShowPresets(false);
                }}
                className={`w-full text-left px-3 py-2 rounded-lg mb-1 transition-all ${
                  preset === p.value ? 'opacity-100' : 'opacity-60 hover:opacity-100'
                }`}
                style={{ 
                  backgroundColor: preset === p.value ? 'var(--accent-color)' : 'transparent',
                  color: preset === p.value ? 'white' : 'var(--text-primary)'
                }}
              >
                <div className="flex items-center gap-2">
                  <div className="flex gap-1">
                    <div 
                      className="w-4 h-4 rounded-full" 
                      style={{ backgroundColor: p.colors[0] }}
                    />
                    <div 
                      className="w-4 h-4 rounded-full" 
                      style={{ backgroundColor: p.colors[1] }}
                    />
                  </div>
                  <span className="text-sm font-medium">{p.name}</span>
                </div>
              </button>
            ))}
          </div>
        )}
      </div>

      {/* Theme Toggle */}
      <button
        onClick={toggleTheme}
        className="p-2 rounded-lg bg-card hover:shadow-md transition-all duration-150"
        aria-label={`Switch to ${theme === 'light' ? 'dark' : 'light'} theme`}
        style={{ backgroundColor: 'var(--card-bg)' }}
      >
        {theme === 'light' ? (
          <Moon className="w-5 h-5" style={{ color: 'var(--text-primary)' }} />
        ) : (
          <Sun className="w-5 h-5" style={{ color: 'var(--text-primary)' }} />
        )}
      </button>
    </div>
  );
};

