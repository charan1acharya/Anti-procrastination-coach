/**
 * AnalyticsPage Component
 * 
 * Files to replace:
 * - src/components/AnalyticsPage.jsx
 * 
 * Keep existing props and chart library integration
 */

import React, { useState } from 'react';
import { AnalyticsIcon, TrendingUp, BarChart3, PieChart } from 'lucide-react';

export const AnalyticsPage = ({
  dailyData = [],
  weeklyData = [],
  pieData = [],
  onRefresh,
  ChartComponent, // Pass your existing chart component
}) => {
  const [activeTab, setActiveTab] = useState('daily');
  const [isCompact, setIsCompact] = useState(false);

  const summaryCards = [
    { label: 'Total Focus Time', value: '24h 30m', icon: TrendingUp, color: 'var(--accent-color)' },
    { label: 'Sessions Completed', value: '12', icon: BarChart3, color: 'var(--accent-2)' },
    { label: 'Productivity Score', value: '85%', icon: PieChart, color: 'var(--accent-1)' },
  ];

  return (
    <div id="analytics-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
            Analytics
          </h1>
        </div>
        <div className="flex items-center gap-3">
          <button
            onClick={() => setIsCompact(!isCompact)}
            className="px-4 py-2 rounded-lg text-sm font-medium transition-all"
            style={{
              backgroundColor: isCompact ? 'var(--accent-color)' : 'transparent',
              color: isCompact ? 'white' : 'var(--text-primary)',
              border: `1px solid var(--border-color)`,
            }}
            aria-label={isCompact ? 'Expand charts' : 'Compact charts'}
          >
            {isCompact ? 'Expand' : 'Compact'}
          </button>
          <button
            onClick={onRefresh}
            className="btn-secondary"
            aria-label="Refresh charts"
          >
            Refresh Charts
          </button>
        </div>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {summaryCards.map((card, index) => {
          const Icon = card.icon;
          return (
            <div key={index} className="card card-compact">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm mb-1" style={{ color: 'var(--text-secondary)' }}>
                    {card.label}
                  </p>
                  <p className="text-2xl font-bold" style={{ color: 'var(--text-primary)' }}>
                    {card.value}
                  </p>
                </div>
                <div
                  className="p-3 rounded-xl"
                  style={{ backgroundColor: `${card.color}20` }}
                >
                  <Icon className="w-6 h-6" style={{ color: card.color }} />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Chart Tabs */}
      <div className="card card-spacious">
        <div className="flex gap-2 mb-6 border-b" style={{ borderColor: 'var(--border-color)' }}>
          {[
            { id: 'daily', label: 'Daily Overview' },
            { id: 'weekly', label: 'Weekly Trend' },
            { id: 'pie', label: "Today's Activity" },
          ].map((tab) => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`px-6 py-3 font-medium transition-all relative ${
                activeTab === tab.id
                  ? 'text-accent'
                  : 'text-secondary hover:text-primary'
              }`}
              style={{
                color: activeTab === tab.id ? 'var(--accent-color)' : 'var(--text-secondary)',
                borderBottom: activeTab === tab.id ? `3px solid var(--accent-color)` : 'none',
              }}
            >
              {tab.label}
            </button>
          ))}
        </div>

        {/* Chart Container */}
        <div
          id="chart-container"
          className={`transition-all duration-300 ${isCompact ? 'h-64' : 'h-96'}`}
        >
          {ChartComponent ? (
            <ChartComponent
              data={activeTab === 'daily' ? dailyData : activeTab === 'weekly' ? weeklyData : pieData}
              type={activeTab}
              theme={{
                accentColor: 'var(--accent-color)',
                distractedColor: '#ef4444',
              }}
            />
          ) : (
            <div className="flex items-center justify-center h-full rounded-lg border-2 border-dashed" style={{ borderColor: 'var(--border-color)' }}>
              <p style={{ color: 'var(--text-secondary)' }}>
                Chart component placeholder
              </p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

