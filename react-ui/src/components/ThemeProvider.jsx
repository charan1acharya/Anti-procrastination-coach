/**
 * ThemeProvider Component
 * 
 * Usage: Wrap your app with <ThemeProvider>
 * 
 * Files to update:
 * - src/App.jsx: Wrap with <ThemeProvider>
 */

import React, { createContext, useContext, useEffect, useState } from 'react';

const ThemeContext = createContext();

export const useTheme = () => {
  const context = useContext(ThemeContext);
  if (!context) {
    throw new Error('useTheme must be used within ThemeProvider');
  }
  return context;
};

export const ThemeProvider = ({ children }) => {
  const [theme, setTheme] = useState(() => {
    // Check localStorage or default to light
    if (typeof window !== 'undefined') {
      return localStorage.getItem('theme') || 'light';
    }
    return 'light';
  });

  const [preset, setPreset] = useState(() => {
    if (typeof window !== 'undefined') {
      return localStorage.getItem('theme-preset') || 'ocean';
    }
    return 'ocean';
  });

  useEffect(() => {
    // Apply theme to document
    document.documentElement.dataset.theme = theme;
    document.documentElement.dataset.themePreset = preset;
    localStorage.setItem('theme', theme);
    localStorage.setItem('theme-preset', preset);
  }, [theme, preset]);

  const toggleTheme = () => {
    setTheme(prev => prev === 'light' ? 'dark' : 'light');
  };

  const changePreset = (newPreset) => {
    setPreset(newPreset);
  };

  return (
    <ThemeContext.Provider value={{ theme, preset, toggleTheme, changePreset }}>
      {children}
    </ThemeContext.Provider>
  );
};

