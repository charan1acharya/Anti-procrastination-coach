/**
 * FocusPage Component
 * 
 * Files to replace:
 * - src/components/FocusPage.jsx
 * 
 * Keep existing props and callbacks for backend compatibility
 */

import React from 'react';
import { Play, Pause, RotateCcw } from 'lucide-react';

export const FocusPage = ({
  timeRemaining = '25:00',
  phase = 'Focus',
  blockingStatus = 'Inactive',
  onStart,
  onPause,
  onReset,
  sessionDuration = 25,
  breakDuration = 5,
  onSessionChange,
  onBreakChange,
}) => {
  return (
    <div id="focus-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div>
        <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
          Focus Mode
        </h1>
      </div>

      {/* Duration Controls */}
      <div className="card card-compact">
        <div className="flex items-center gap-6">
          <div className="flex items-center gap-3">
            <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>
              Session:
            </label>
            <input
              type="number"
              value={sessionDuration}
              onChange={(e) => onSessionChange && onSessionChange(Number(e.target.value))}
              className="w-20 px-3 py-2 rounded-lg border focus:outline-none focus:ring-2"
              style={{
                backgroundColor: 'var(--card-bg)',
                borderColor: 'var(--border-color)',
                color: 'var(--text-primary)',
                focusRingColor: 'var(--accent-color)',
              }}
              min="1"
              max="180"
            />
            <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>min</span>
          </div>
          <div className="flex items-center gap-3">
            <label className="text-sm font-medium" style={{ color: 'var(--text-secondary)' }}>
              Break:
            </label>
            <input
              type="number"
              value={breakDuration}
              onChange={(e) => onBreakChange && onBreakChange(Number(e.target.value))}
              className="w-20 px-3 py-2 rounded-lg border focus:outline-none focus:ring-2"
              style={{
                backgroundColor: 'var(--card-bg)',
                borderColor: 'var(--border-color)',
                color: 'var(--text-primary)',
                focusRingColor: 'var(--accent-color)',
              }}
              min="1"
              max="60"
            />
            <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>min</span>
          </div>
        </div>
      </div>

      {/* Hero Timer Card */}
      <div className="flex justify-center">
        <div className="card hero w-full max-w-2xl">
          <div className="flex flex-col items-center space-y-6">
            {/* Progress Dots (Cosmetic) */}
            <div className="flex gap-2">
              {[1, 2, 3].map((dot) => (
                <div
                  key={dot}
                  className="w-3 h-3 rounded-full transition-all duration-300"
                  style={{
                    backgroundColor: dot === 1 ? 'var(--accent-color)' : 'var(--border-color)',
                    opacity: dot === 1 ? 1 : 0.3,
                  }}
                />
              ))}
            </div>

            {/* Timer Display */}
            <div
              id="timer-display"
              className="text-8xl font-light tracking-wider"
              style={{ color: 'var(--text-primary)' }}
            >
              {timeRemaining}
            </div>

            {/* Phase Badge */}
            <div
              className="px-6 py-2 rounded-full text-sm font-semibold"
              style={{
                background: 'var(--accent-gradient)',
                color: 'white',
              }}
            >
              {phase}
            </div>

            {/* Blocking Status */}
            <div className="flex items-center gap-2">
              <div
                className={`w-2 h-2 rounded-full ${
                  blockingStatus === 'Active' ? 'bg-green-500' : 'bg-gray-400'
                }`}
              />
              <span className="text-sm" style={{ color: 'var(--text-secondary)' }}>
                Blocking: {blockingStatus}
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Control Buttons */}
      <div className="flex justify-center gap-4">
        <button
          id="btn-start"
          onClick={onStart}
          className="btn-primary flex items-center gap-2 px-8"
          aria-label="Start timer"
        >
          <Play className="w-5 h-5" />
          Start
        </button>
        <button
          id="btn-pause"
          onClick={onPause}
          className="btn-secondary flex items-center gap-2 px-8"
          aria-label="Pause timer"
        >
          <Pause className="w-5 h-5" />
          Pause
        </button>
        <button
          id="btn-reset"
          onClick={onReset}
          className="btn-secondary flex items-center gap-2 px-8"
          aria-label="Reset timer"
        >
          <RotateCcw className="w-5 h-5" />
          Reset
        </button>
      </div>
    </div>
  );
};

