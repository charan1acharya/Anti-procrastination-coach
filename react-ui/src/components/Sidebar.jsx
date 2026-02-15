/**
 * Sidebar Component
 * 
 * Files to replace:
 * - src/components/Sidebar.jsx
 * 
 * Keep existing props and IDs for backend compatibility
 */

import React, { useState } from 'react';
import { HomeIcon, TimerIcon, AnalyticsIcon, ShieldIcon, SettingsIcon, TrophyIcon } from './icons';

export const Sidebar = ({ activePage, onPageChange, collapsed = false }) => {
  const [isHovered, setIsHovered] = useState(false);
  const isWide = !collapsed || isHovered;

  const navItems = [
    { id: 'home', label: 'Home', icon: HomeIcon },
    { id: 'focus', label: 'Focus Mode', icon: TimerIcon },
    { id: 'analytics', label: 'Analytics', icon: AnalyticsIcon },
    { id: 'blocking', label: 'Blocking', icon: ShieldIcon },
    { id: 'settings', label: 'Settings', icon: SettingsIcon },
    { id: 'achievements', label: 'Achievements', icon: TrophyIcon },
  ];

  return (
    <aside
      id="sidebar"
      className={`fixed left-0 top-0 h-full transition-all duration-300 ${
        isWide ? 'w-64' : 'w-20'
      }`}
      style={{ backgroundColor: 'var(--card-bg)' }}
      onMouseEnter={() => setIsHovered(true)}
      onMouseLeave={() => setIsHovered(false)}
    >
      <div className="flex flex-col h-full p-4 border-r" style={{ borderColor: 'var(--border-color)' }}>
        {/* Logo */}
        <div className="mb-8 p-4">
          <h1 
            className={`font-bold transition-all duration-300 ${
              isWide ? 'text-2xl' : 'text-xl text-center'
            }`}
            style={{ color: 'var(--accent-color)' }}
          >
            {isWide ? 'APC' : 'A'}
          </h1>
        </div>

        {/* Navigation Items */}
        <nav className="flex-1 space-y-2">
          {navItems.map((item) => {
            const Icon = item.icon;
            const isActive = activePage === item.id;

            return (
              <button
                key={item.id}
                id={`nav-${item.id}`}
                onClick={() => onPageChange(item.id)}
                className={`sidebar-item w-full ${
                  isActive ? 'sidebar-item-active' : ''
                } ${isWide ? 'justify-start px-4' : 'justify-center'}`}
                style={{
                  color: isActive ? 'white' : 'var(--text-secondary)',
                }}
                aria-label={item.label}
                aria-current={isActive ? 'page' : undefined}
              >
                <div className="relative flex items-center gap-3">
                  {/* Icon with circular background when active */}
                  <div
                    className={`flex items-center justify-center w-10 h-10 rounded-xl transition-all duration-150 ${
                      isActive
                        ? 'shadow-md'
                        : 'hover:bg-opacity-10'
                    }`}
                    style={{
                      backgroundColor: isActive
                        ? 'rgba(255, 255, 255, 0.2)'
                        : 'transparent',
                    }}
                  >
                    <Icon
                      className="w-5 h-5"
                      style={{
                        color: isActive ? 'white' : 'var(--accent-color)',
                      }}
                    />
                  </div>
                  {/* Label */}
                  {isWide && (
                    <span className="font-medium">{item.label}</span>
                  )}
                </div>
              </button>
            );
          })}
        </nav>
      </div>
    </aside>
  );
};

