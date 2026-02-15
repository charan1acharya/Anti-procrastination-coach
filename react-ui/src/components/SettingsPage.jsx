/**
 * SettingsPage Component
 * 
 * Files to replace:
 * - src/components/SettingsPage.jsx
 * 
 * Keep existing props and callbacks for backend compatibility
 */

import React, { useState } from 'react';
import { SettingsIcon } from './icons';
import { X } from 'lucide-react';

export const SettingsPage = ({
  allowedApps = [],
  voiceEnabled = true,
  monitoringEnabled = true,
  webcamEnabled = false,
  onAllowedAppsChange,
  onVoiceToggle,
  onMonitoringToggle,
  onWebcamToggle,
  onSave,
}) => {
  const [appInput, setAppInput] = useState('');

  const handleAddApp = () => {
    if (appInput.trim() && onAllowedAppsChange) {
      onAllowedAppsChange([...allowedApps, appInput.trim()]);
      setAppInput('');
    }
  };

  const handleRemoveApp = (app) => {
    if (onAllowedAppsChange) {
      onAllowedAppsChange(allowedApps.filter(a => a !== app));
    }
  };

  return (
    <div id="settings-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div>
        <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
          Settings
        </h1>
      </div>

      {/* Settings Card */}
      <div className="card card-spacious space-y-6">
        {/* Allowed Apps */}
        <div>
          <label className="block text-sm font-semibold mb-3" style={{ color: 'var(--text-primary)' }}>
            Allowed Apps
          </label>
          <div className="space-y-3">
            {/* App Tags */}
            <div className="flex flex-wrap gap-2 min-h-[60px] p-3 rounded-lg border" style={{ borderColor: 'var(--border-color)', backgroundColor: 'var(--bg-primary)' }}>
              {allowedApps.length === 0 ? (
                <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
                  No allowed apps configured
                </p>
              ) : (
                allowedApps.map((app, index) => (
                  <span
                    key={index}
                    className="inline-flex items-center gap-2 px-3 py-1 rounded-full text-sm font-medium"
                    style={{
                      backgroundColor: 'var(--accent-color)',
                      color: 'white',
                    }}
                  >
                    {app}
                    <button
                      onClick={() => handleRemoveApp(app)}
                      className="hover:bg-white hover:bg-opacity-20 rounded-full p-0.5 transition-all"
                      aria-label={`Remove ${app}`}
                    >
                      <X className="w-3 h-3" />
                    </button>
                  </span>
                ))
              )}
            </div>
            {/* Add App Input */}
            <div className="flex gap-2">
              <input
                type="text"
                value={appInput}
                onChange={(e) => setAppInput(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleAddApp()}
                placeholder="Enter app name (e.g., code.exe)"
                className="flex-1 px-4 py-2 rounded-xl border focus:outline-none focus:ring-2"
                style={{
                  backgroundColor: 'var(--card-bg)',
                  borderColor: 'var(--border-color)',
                  color: 'var(--text-primary)',
                  focusRingColor: 'var(--accent-color)',
                }}
              />
              <button
                onClick={handleAddApp}
                className="btn-primary px-6"
                aria-label="Add app"
              >
                Add
              </button>
            </div>
          </div>
        </div>

        {/* Toggles */}
        <div className="space-y-4">
          {/* Voice Alerts */}
          <div className="flex items-center justify-between">
            <div>
              <label className="block text-sm font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>
                Voice Alerts
              </label>
              <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>
                Enable voice notifications for distractions
              </p>
            </div>
            <label className="switch">
              <input
                type="checkbox"
                checked={voiceEnabled}
                onChange={(e) => onVoiceToggle && onVoiceToggle(e.target.checked)}
                aria-label="Toggle voice alerts"
              />
              <span className="switch-slider"></span>
            </label>
          </div>

          {/* App Monitoring */}
          <div className="flex items-center justify-between">
            <div>
              <label className="block text-sm font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>
                App Monitoring
              </label>
              <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>
                Track active applications
              </p>
            </div>
            <label className="switch">
              <input
                type="checkbox"
                checked={monitoringEnabled}
                onChange={(e) => onMonitoringToggle && onMonitoringToggle(e.target.checked)}
                aria-label="Toggle app monitoring"
              />
              <span className="switch-slider"></span>
            </label>
          </div>

          {/* Webcam Monitoring */}
          <div className="flex items-center justify-between">
            <div>
              <label className="block text-sm font-semibold mb-1" style={{ color: 'var(--text-primary)' }}>
                Webcam Monitoring
              </label>
              <p className="text-xs" style={{ color: 'var(--text-secondary)' }}>
                Detect drowsiness using webcam
              </p>
            </div>
            <label className="switch">
              <input
                type="checkbox"
                checked={webcamEnabled}
                onChange={(e) => onWebcamToggle && onWebcamToggle(e.target.checked)}
                aria-label="Toggle webcam monitoring"
              />
              <span className="switch-slider"></span>
            </label>
          </div>
        </div>

        {/* Save Button */}
        <div className="pt-4 border-t" style={{ borderColor: 'var(--border-color)' }}>
          <button
            onClick={onSave}
            className="btn-primary w-full"
            aria-label="Save settings"
          >
            Save Settings
          </button>
        </div>
      </div>
    </div>
  );
};

