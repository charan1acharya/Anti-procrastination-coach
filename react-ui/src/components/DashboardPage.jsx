/**
 * DashboardPage Component
 * 
 * Files to replace:
 * - src/components/DashboardPage.jsx
 * 
 * Keep existing props and callbacks for backend compatibility
 */

import React from 'react';
import { HomeIcon, ShieldIcon } from './icons';
import { Sparkles, TrendingUp } from 'lucide-react';

export const DashboardPage = ({
  currentApp = '-',
  focusedTime = '0m',
  distractions = '0m',
  streak = 0,
  motivation = '',
  onInspire,
  onRoast,
  onStartBlocking,
  onStopBlocking,
  blockingActive = false,
}) => {
  return (
    <div id="dashboard-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div>
        <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
          Dashboard
        </h1>
        <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
          Anti-Procrastination Companion
        </p>
      </div>

      {/* Stats Cards Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {/* Current App Card */}
        <div className="card card-compact">
          <div className="card-header">
            <h2 className="text-lg font-semibold" style={{ color: 'var(--text-primary)' }}>
              Current App
            </h2>
          </div>
          <p className="text-2xl font-medium" style={{ color: 'var(--text-primary)' }}>
            {currentApp}
          </p>
        </div>

        {/* Stats Card */}
        <div className="card card-compact">
          <div className="card-header">
            <h2 className="text-lg font-semibold" style={{ color: 'var(--text-primary)' }}>
              Today's Stats
            </h2>
          </div>
          <div className="space-y-2">
            <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
              Focused: {focusedTime} | Distractions: {distractions}
            </p>
            <p className="text-sm" style={{ color: 'var(--text-secondary)' }}>
              Streak: {streak} days
            </p>
          </div>
        </div>
      </div>

      {/* Motivation Card */}
      <div className="card card-spacious">
        <div className="card-header">
          <h2 className="text-lg font-semibold flex items-center gap-2" style={{ color: 'var(--text-primary)' }}>
            <Sparkles className="w-5 h-5" style={{ color: 'var(--accent-color)' }} />
            Motivation
          </h2>
        </div>
        <div
          className="min-h-[100px] p-4 rounded-lg"
          style={{
            backgroundColor: 'var(--bg-primary)',
            color: 'var(--text-primary)',
          }}
        >
          {motivation || 'Motivation messages will appear here...'}
        </div>
        <div className="flex gap-3 mt-4">
          <button
            onClick={onInspire}
            className="btn-secondary"
            aria-label="Get inspired"
          >
            Inspire Me
          </button>
          <button
            onClick={onRoast}
            className="btn-secondary"
            aria-label="Get roasted"
          >
            Roast Me
          </button>
        </div>
      </div>

      {/* Website Blocking Card */}
      <div className="card card-spacious">
        <div className="card-header">
          <h2 className="text-lg font-semibold flex items-center gap-2" style={{ color: 'var(--text-primary)' }}>
            <ShieldIcon className="w-5 h-5" style={{ color: 'var(--accent-color)' }} />
            Website Blocking
          </h2>
        </div>
        <div className="space-y-4">
          <div className="flex items-center gap-2">
            <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>
              Status:
            </span>
            <span
              className={`badge ${blockingActive ? 'badge-success' : 'badge-danger'}`}
            >
              {blockingActive ? 'Active' : 'Not Blocking'}
            </span>
          </div>
          <div className="flex gap-3">
            <button
              onClick={onStartBlocking}
              disabled={blockingActive}
              className="btn-primary"
              aria-label="Start website blocking"
            >
              Start Blocking
            </button>
            <button
              onClick={onStopBlocking}
              disabled={!blockingActive}
              className="btn-secondary"
              aria-label="Stop website blocking"
            >
              Stop Blocking
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

