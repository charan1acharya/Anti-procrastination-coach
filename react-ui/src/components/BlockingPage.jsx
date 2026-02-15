/**
 * BlockingPage Component - FIXED LAYOUT
 * 
 * Files to replace:
 * - src/components/BlockingPage.jsx
 * 
 * This component fixes the messy layout with three clear zones:
 * 1. Top: Tabs (segmented control)
 * 2. Middle: Left (Blocked list) + Right (Add/Remove input)
 * 3. Bottom: Action buttons (Save, Load, Reset)
 * 
 * Keep all existing props, IDs, and callbacks for backend compatibility
 */

import React, { useState } from 'react';
import { ShieldIcon } from './icons';
import { X, Plus, Trash2, HelpCircle } from 'lucide-react';

export const BlockingPage = ({
  blockedApps = [],
  blockedDomains = [],
  onAddApp,
  onRemoveApp,
  onAddDomain,
  onRemoveDomain,
  onSaveConfig,
  onLoadConfig,
  onResetDefaults,
  onAddCategoryApps,
  onAddCategoryDomains,
  appBlockingEnabled = true,
  webBlockingEnabled = false,
}) => {
  const [activeTab, setActiveTab] = useState('apps');
  const [appInput, setAppInput] = useState('');
  const [domainInput, setDomainInput] = useState('');

  const categories = {
    apps: [
      { name: 'Social Media', apps: ['discord.exe', 'telegram.exe', 'whatsapp.exe', 'slack.exe'] },
      { name: 'Gaming', apps: ['steam.exe', 'epicgameslauncher.exe', 'battle.net.exe'] },
      { name: 'Entertainment', apps: ['spotify.exe', 'netflix.exe', 'disneyplus.exe'] },
    ],
    domains: [
      { name: 'Social Media', domains: ['facebook.com', 'instagram.com', 'twitter.com', 'tiktok.com'] },
      { name: 'Video Streaming', domains: ['youtube.com', 'netflix.com', 'hulu.com'] },
      { name: 'News/Sports', domains: ['cnn.com', 'bbc.com', 'espn.com'] },
    ],
  };

  const handleAddApp = () => {
    if (appInput.trim() && onAddApp) {
      onAddApp(appInput.trim());
      setAppInput('');
    }
  };

  const handleAddDomain = () => {
    if (domainInput.trim() && onAddDomain) {
      onAddDomain(domainInput.trim());
      setDomainInput('');
    }
  };

  const currentList = activeTab === 'apps' ? blockedApps : blockedDomains;

  return (
    <div id="blocking-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div>
        <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
          Blocking Configuration
        </h1>
        <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
          Configure which apps and websites to block during focus sessions
        </p>
      </div>

      {/* Status Card - Compact */}
      <div className="card card-compact">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-6">
            <div className="flex items-center gap-2">
              <ShieldIcon className="w-5 h-5" style={{ color: 'var(--accent-color)' }} />
              <span className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>
                App Blocking:
              </span>
              <span
                className={`badge ${appBlockingEnabled ? 'badge-success' : 'badge-danger'}`}
              >
                {appBlockingEnabled ? 'Enabled' : 'Disabled'}
              </span>
            </div>
            <div className="flex items-center gap-2">
              <ShieldIcon className="w-5 h-5" style={{ color: 'var(--accent-color)' }} />
              <span className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>
                Website Blocking:
              </span>
              <span
                className={`badge ${webBlockingEnabled ? 'badge-success' : 'badge-danger'}`}
              >
                {webBlockingEnabled ? 'Enabled' : 'Disabled'}
              </span>
            </div>
          </div>
          <button
            className="p-1 rounded-full hover:bg-opacity-10 transition-all"
            style={{ color: 'var(--text-secondary)' }}
            aria-label="Help"
          >
            <HelpCircle className="w-4 h-4" />
          </button>
        </div>
      </div>

      {/* TOP ZONE: Tabs (Segmented Control) */}
      <div className="flex gap-2 p-1 rounded-xl" style={{ backgroundColor: 'var(--card-bg)' }}>
        {[
          { id: 'apps', label: 'App Blocking' },
          { id: 'domains', label: 'Website Blocking' },
          { id: 'actions', label: 'Quick Actions' },
        ].map((tab) => (
          <button
            key={tab.id}
            id={`tab-${tab.id}`}
            onClick={() => setActiveTab(tab.id)}
            className={`flex-1 px-4 py-2 rounded-lg font-medium transition-all duration-150 ${
              activeTab === tab.id
                ? 'shadow-md'
                : 'hover:bg-opacity-10'
            }`}
            style={{
              backgroundColor: activeTab === tab.id ? 'var(--accent-color)' : 'transparent',
              color: activeTab === tab.id ? 'white' : 'var(--text-primary)',
              borderBottom: activeTab === tab.id ? `3px solid var(--accent-color)` : 'none',
            }}
          >
            {tab.label}
          </button>
        ))}
      </div>

      {/* MIDDLE ZONE: List + Input */}
      {activeTab !== 'actions' && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Left: Blocked List */}
          <div className="card card-spacious">
            <h2 className="card-header text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>
              Blocked {activeTab === 'apps' ? 'Applications' : 'Websites'}
            </h2>
            <div
              className="space-y-2 max-h-96 overflow-y-auto pr-2"
              id={`${activeTab}-list`}
            >
              {currentList.length === 0 ? (
                <p className="text-sm text-center py-8" style={{ color: 'var(--text-secondary)' }}>
                  No items blocked yet
                </p>
              ) : (
                currentList.map((item, index) => (
                  <div
                    key={index}
                    className="flex items-center justify-between p-3 rounded-lg hover:bg-opacity-10 transition-all"
                    style={{ backgroundColor: 'var(--bg-primary)' }}
                  >
                    <span className="text-sm font-medium" style={{ color: 'var(--text-primary)' }}>
                      {item}
                    </span>
                    <button
                      onClick={() => {
                        if (activeTab === 'apps' && onRemoveApp) {
                          onRemoveApp(item);
                        } else if (activeTab === 'domains' && onRemoveDomain) {
                          onRemoveDomain(item);
                        }
                      }}
                      className="p-1 rounded-full hover:bg-red-500 hover:text-white transition-all"
                      style={{ color: 'var(--text-secondary)' }}
                      aria-label={`Remove ${item}`}
                    >
                      <X className="w-4 h-4" />
                    </button>
                  </div>
                ))
              )}
            </div>
          </div>

          {/* Right: Add/Remove Input */}
          <div className="card card-spacious">
            <h2 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>
              Add {activeTab === 'apps' ? 'Application' : 'Website'}
            </h2>
            <div className="space-y-4">
              <div className="flex gap-2">
                <input
                  type="text"
                  value={activeTab === 'apps' ? appInput : domainInput}
                  onChange={(e) => {
                    if (activeTab === 'apps') {
                      setAppInput(e.target.value);
                    } else {
                      setDomainInput(e.target.value);
                    }
                  }}
                  placeholder={activeTab === 'apps' ? 'e.g., chrome.exe' : 'e.g., facebook.com'}
                  className="flex-1 px-4 py-3 rounded-xl border focus:outline-none focus:ring-2 focus:ring-offset-2 transition-all"
                  style={{
                    backgroundColor: 'var(--card-bg)',
                    borderColor: 'var(--border-color)',
                    color: 'var(--text-primary)',
                    focusRingColor: 'var(--accent-color)',
                  }}
                  onKeyPress={(e) => {
                    if (e.key === 'Enter') {
                      activeTab === 'apps' ? handleAddApp() : handleAddDomain();
                    }
                  }}
                />
                <button
                  onClick={activeTab === 'apps' ? handleAddApp : handleAddDomain}
                  className="btn-primary px-6"
                  aria-label={`Add ${activeTab === 'apps' ? 'app' : 'domain'}`}
                >
                  <Plus className="w-5 h-5" />
                </button>
              </div>

              {/* Common Categories */}
              <div>
                <h3 className="text-sm font-medium mb-3" style={{ color: 'var(--text-secondary)' }}>
                  Common Categories
                </h3>
                <div className="flex flex-wrap gap-2">
                  {(activeTab === 'apps' ? categories.apps : categories.domains).map((category) => (
                    <button
                      key={category.name}
                      onClick={() => {
                        if (activeTab === 'apps' && onAddCategoryApps) {
                          onAddCategoryApps(category.name.toLowerCase().replace(' ', ''));
                        } else if (activeTab === 'domains' && onAddCategoryDomains) {
                          onAddCategoryDomains(category.name.toLowerCase().replace(' ', ''));
                        }
                      }}
                      className="group relative px-4 py-2 rounded-full border-2 transition-all duration-150 hover:shadow-md hover:-translate-y-0.5"
                      style={{
                        borderColor: 'var(--accent-color)',
                        color: 'var(--accent-color)',
                        backgroundColor: 'transparent',
                      }}
                      onMouseEnter={(e) => {
                        e.currentTarget.style.boxShadow = `0 4px 12px var(--accent-color)`;
                      }}
                      onMouseLeave={(e) => {
                        e.currentTarget.style.boxShadow = 'none';
                      }}
                      aria-label={`Add ${category.name} ${activeTab === 'apps' ? 'apps' : 'domains'}`}
                    >
                      {category.name}
                      <span className="tooltip opacity-0 group-hover:opacity-100 transition-opacity">
                        Click to add all {category.name.toLowerCase()} items
                      </span>
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Quick Actions Tab Content */}
      {activeTab === 'actions' && (
        <div className="card card-spacious">
          <h2 className="text-lg font-semibold mb-4" style={{ color: 'var(--text-primary)' }}>
            Quick Actions
          </h2>
          <div className="space-y-4">
            <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
              Quick actions to manage your blocking settings and test the configuration.
            </p>
            {/* Add quick action buttons here if needed */}
          </div>
        </div>
      )}

      {/* BOTTOM ZONE: Action Buttons */}
      <div className="flex gap-4">
        <button
          id="btn-save-config"
          onClick={onSaveConfig}
          className="btn-primary flex-1"
          aria-label="Save configuration"
        >
          Save Configuration
        </button>
        <button
          id="btn-load-config"
          onClick={onLoadConfig}
          className="btn-secondary flex-1"
          aria-label="Load configuration"
        >
          Load Configuration
        </button>
        <button
          id="btn-reset-defaults"
          onClick={onResetDefaults}
          className="btn-danger flex-1"
          aria-label="Reset to defaults"
        >
          Reset to Defaults
        </button>
      </div>

      {/* Microcopy */}
      <p className="text-xs text-center" style={{ color: 'var(--text-secondary)' }}>
        <span className="inline-flex items-center gap-1">
          <HelpCircle className="w-3 h-3" />
          Website blocking requires administrator privileges
        </span>
      </p>
    </div>
  );
};

