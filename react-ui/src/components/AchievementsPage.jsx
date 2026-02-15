/**
 * AchievementsPage Component
 * 
 * Files to replace:
 * - src/components/AchievementsPage.jsx
 * 
 * Keep existing props and data structure
 */

import React, { useState } from 'react';
import { TrophyIcon } from './icons';
import { Trophy, Lock } from 'lucide-react';

export const AchievementsPage = ({
  achievements = [],
  onRefresh,
}) => {
  const [hoveredAchievement, setHoveredAchievement] = useState(null);

  // Default achievements if none provided
  const defaultAchievements = [
    { name: 'First Steps', description: 'Complete your first focus session', unlocked: true, unlockedDate: '2024-01-15', progress: 100 },
    { name: 'Streak Master', description: 'Maintain a 7-day streak', unlocked: true, unlockedDate: '2024-01-20', progress: 100 },
    { name: 'Focus Warrior', description: 'Complete 50 focus sessions', unlocked: false, progress: 65 },
    { name: 'Distraction Free', description: 'Go 24 hours without distractions', unlocked: false, progress: 30 },
    { name: 'Night Owl', description: 'Complete 10 sessions after 10 PM', unlocked: false, progress: 0 },
    { name: 'Early Bird', description: 'Complete 10 sessions before 8 AM', unlocked: false, progress: 0 },
  ];

  const displayAchievements = achievements.length > 0 ? achievements : defaultAchievements;

  return (
    <div id="achievements-page" className="p-6 space-y-6 animate-fade-in-up">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 id="page-title" className="text-3xl font-bold mb-2" style={{ color: 'var(--text-primary)' }}>
            Achievements
          </h1>
        </div>
        <button
          onClick={onRefresh}
          className="btn-secondary"
          aria-label="Refresh achievements"
        >
          Refresh Achievements
        </button>
      </div>

      {/* Achievements Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {displayAchievements.map((achievement, index) => {
          const isUnlocked = achievement.unlocked;
          const progress = achievement.progress || 0;

          return (
            <div
              key={index}
              className={`card card-spacious relative transition-all duration-300 hover:shadow-card-hover hover:-translate-y-1 ${
                !isUnlocked ? 'opacity-70' : ''
              }`}
              onMouseEnter={() => setHoveredAchievement(index)}
              onMouseLeave={() => setHoveredAchievement(null)}
            >
              {/* Trophy Icon */}
              <div className="absolute top-4 left-4">
                {isUnlocked ? (
                  <div
                    className="p-2 rounded-lg"
                    style={{ backgroundColor: `${'var(--accent-color)'}20` }}
                  >
                    <Trophy className="w-6 h-6" style={{ color: 'var(--accent-color)' }} />
                  </div>
                ) : (
                  <div
                    className="p-2 rounded-lg"
                    style={{ backgroundColor: 'var(--bg-primary)' }}
                  >
                    <Lock className="w-6 h-6" style={{ color: 'var(--text-secondary)' }} />
                  </div>
                )}
              </div>

              {/* Content */}
              <div className="mt-12 space-y-3">
                <h3
                  className="text-lg font-semibold"
                  style={{ color: 'var(--text-primary)' }}
                >
                  {achievement.name}
                </h3>
                <p
                  className="text-sm leading-relaxed"
                  style={{ color: 'var(--text-secondary)' }}
                >
                  {achievement.description}
                </p>

                {/* Progress Bar (shown on hover if not unlocked) */}
                {!isUnlocked && hoveredAchievement === index && (
                  <div className="pt-2">
                    <div className="flex items-center justify-between text-xs mb-1">
                      <span style={{ color: 'var(--text-secondary)' }}>Progress</span>
                      <span style={{ color: 'var(--text-secondary)' }}>{progress}%</span>
                    </div>
                    <div
                      className="h-2 rounded-full overflow-hidden"
                      style={{ backgroundColor: 'var(--bg-primary)' }}
                    >
                      <div
                        className="h-full transition-all duration-300 rounded-full"
                        style={{
                          width: `${progress}%`,
                          background: 'var(--accent-gradient)',
                        }}
                      />
                    </div>
                  </div>
                )}

                {/* Unlock Date */}
                {isUnlocked && achievement.unlockedDate && (
                  <p className="text-xs pt-2" style={{ color: 'var(--accent-color)' }}>
                    Unlocked: {achievement.unlockedDate}
                  </p>
                )}
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
};

