/**
 * Main App Component
 * 
 * Files to update:
 * - src/App.jsx (wrap with ThemeProvider)
 * 
 * This is an example structure - adapt to your existing routing
 */

import React, { useState } from 'react';
import { ThemeProvider } from './components/ThemeProvider';
import { ThemeToggle } from './components/ThemeToggle';
import { Sidebar } from './components/Sidebar';
import { DashboardPage } from './components/DashboardPage';
import { FocusPage } from './components/FocusPage';
import { AnalyticsPage } from './components/AnalyticsPage';
import { BlockingPage } from './components/BlockingPage';
import { SettingsPage } from './components/SettingsPage';
import { AchievementsPage } from './components/AchievementsPage';
import './styles/globals.css';

function App() {
  const [activePage, setActivePage] = useState('home');

  // Example handlers - replace with your actual backend callbacks
  const handlers = {
    // Dashboard
    onInspire: () => console.log('Inspire clicked'),
    onRoast: () => console.log('Roast clicked'),
    onStartBlocking: () => console.log('Start blocking'),
    onStopBlocking: () => console.log('Stop blocking'),

    // Focus
    onStart: () => console.log('Start timer'),
    onPause: () => console.log('Pause timer'),
    onReset: () => console.log('Reset timer'),
    onSessionChange: (val) => console.log('Session duration:', val),
    onBreakChange: (val) => console.log('Break duration:', val),

    // Blocking
    onAddApp: (app) => console.log('Add app:', app),
    onRemoveApp: (app) => console.log('Remove app:', app),
    onAddDomain: (domain) => console.log('Add domain:', domain),
    onRemoveDomain: (domain) => console.log('Remove domain:', domain),
    onSaveConfig: () => console.log('Save config'),
    onLoadConfig: () => console.log('Load config'),
    onResetDefaults: () => console.log('Reset defaults'),
    onAddCategoryApps: (category) => console.log('Add category apps:', category),
    onAddCategoryDomains: (category) => console.log('Add category domains:', category),

    // Settings
    onAllowedAppsChange: (apps) => console.log('Allowed apps:', apps),
    onVoiceToggle: (enabled) => console.log('Voice enabled:', enabled),
    onMonitoringToggle: (enabled) => console.log('Monitoring enabled:', enabled),
    onWebcamToggle: (enabled) => console.log('Webcam enabled:', enabled),
    onSave: () => console.log('Save settings'),

    // Analytics
    onRefresh: () => console.log('Refresh charts'),
  };

  const renderPage = () => {
    switch (activePage) {
      case 'home':
        return <DashboardPage {...handlers} />;
      case 'focus':
        return <FocusPage {...handlers} />;
      case 'analytics':
        return <AnalyticsPage {...handlers} />;
      case 'blocking':
        return <BlockingPage {...handlers} />;
      case 'settings':
        return <SettingsPage {...handlers} />;
      case 'achievements':
        return <AchievementsPage {...handlers} />;
      default:
        return <DashboardPage {...handlers} />;
    }
  };

  return (
    <ThemeProvider>
      <div className="min-h-screen" style={{ backgroundColor: 'var(--bg-primary)' }}>
        <ThemeToggle />
        <Sidebar activePage={activePage} onPageChange={setActivePage} />
        <main
          className="transition-all duration-300"
          style={{
            marginLeft: '260px', // Adjust based on sidebar width
            padding: '0',
          }}
        >
          {renderPage()}
        </main>
      </div>
    </ThemeProvider>
  );
}

export default App;

