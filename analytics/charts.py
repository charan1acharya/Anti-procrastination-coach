import os
from datetime import datetime, timedelta
from typing import List, Tuple

try:
    import matplotlib
    import matplotlib.pyplot as plt
    import matplotlib.dates as mdates
    from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
    from matplotlib.figure import Figure
    import numpy as np
except Exception:  # pragma: no cover
    matplotlib = None  # type: ignore
    FigureCanvas = None  # type: ignore

from .logger import get_daily_stats


class ProductivityChart(FigureCanvas):
    """Embeddable matplotlib chart for productivity analytics."""

    def __init__(self, parent=None, width=8, height=6, dpi=100):
        if not matplotlib:
            super().__init__(None, parent)
            return
        
        self.fig = Figure(figsize=(width, height), dpi=dpi, facecolor='#FFFFFF')
        self.axes = self.fig.add_subplot(111)
        super().__init__(self.fig)
        if parent:
            self.setParent(parent)
        
        # Set light theme defaults
        self.axes.set_facecolor('#FFFFFF')
        self.fig.patch.set_facecolor('#FFFFFF')
        
        # Style the chart
        self.axes.tick_params(colors='#475569')
        for spine in self.axes.spines.values():
            spine.set_color('#E2E8F0')
        self.axes.xaxis.label.set_color('#1A1F2E')
        self.axes.yaxis.label.set_color('#1A1F2E')
        self.axes.title.set_color('#111217')

    def plot_daily_productivity(self, days: int = 7) -> None:
        """Plot productivity data for the last N days."""
        if not matplotlib:
            return
            
        dates = []
        productive_times = []
        total_times = []
        
        for i in range(days):
            date = datetime.now() - timedelta(days=i)
            start_ts = int(date.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
            end_ts = int(date.replace(hour=23, minute=59, second=59, microsecond=999999).timestamp())
            
            productive, total = get_daily_stats(start_ts, end_ts)
            dates.append(date)
            productive_times.append(productive)
            total_times.append(total)
        
        # Reverse to show oldest to newest
        dates.reverse()
        productive_times.reverse()
        total_times.reverse()
        
        # Clear previous plot
        self.axes.clear()
        
        # Create stacked bar chart
        x = range(len(dates))
        productive_bars = self.axes.bar(x, productive_times, color='#6C63FF', label='Productive')
        distracted_bars = self.axes.bar(
            x,
            [max(0, t - p) for t, p in zip(total_times, productive_times)],
            bottom=productive_times,
            color='#FFB86B',
            label='Distracted'
        )
        
        # Formatting
        self.axes.set_xlabel('Date', color='#1A1F2E')
        self.axes.set_ylabel('Minutes', color='#1A1F2E')
        self.axes.set_title('Daily Productivity Overview', color='#111217', fontsize=14, fontweight='bold')
        
        # X-axis labels
        date_labels = [d.strftime('%m/%d') for d in dates]
        self.axes.set_xticks(x)
        self.axes.set_xticklabels(date_labels, rotation=45)
        
        # Legend
        self.axes.legend(facecolor='#FFFFFF', edgecolor='#E2E8F0')
        
        # Grid
        self.axes.grid(True, alpha=0.3, color='#EDF2F7')
        
        # Set light theme
        self.axes.set_facecolor('#FFFFFF')
        self.axes.tick_params(colors='#475569')
        for spine in self.axes.spines.values():
            spine.set_color('#E2E8F0')
        
        self.fig.tight_layout()
        self.draw()

    def plot_weekly_trend(self) -> None:
        """Plot weekly productivity trend."""
        if not matplotlib:
            return
            
        # Get last 4 weeks of data
        weeks = []
        productive_hours = []
        
        for i in range(4):
            week_start = datetime.now() - timedelta(weeks=i+1)
            week_start = week_start - timedelta(days=week_start.weekday())  # Monday
            week_end = week_start + timedelta(days=6)
            
            start_ts = int(week_start.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
            end_ts = int(week_end.replace(hour=23, minute=59, second=59, microsecond=999999).timestamp())
            
            productive, total = get_daily_stats(start_ts, end_ts)
            weeks.append(f"Week {4-i}")
            productive_hours.append(productive / 60)  # Convert to hours
        
        # Reverse to show oldest to newest
        weeks.reverse()
        productive_hours.reverse()
        
        # Clear previous plot
        self.axes.clear()
        
        # Line plot
        self.axes.plot(weeks, productive_hours, marker='o', linewidth=3, markersize=8, 
                      color='#2BBF9A')
        
        # Fill area under line
        self.axes.fill_between(weeks, productive_hours, alpha=0.2, color='#2BBF9A')
        
        # Formatting
        self.axes.set_xlabel('Week', color='#1A1F2E')
        self.axes.set_ylabel('Productive Hours', color='#1A1F2E')
        self.axes.set_title('Weekly Productivity Trend', color='#111217', fontsize=14, fontweight='bold')
        
        # Grid
        self.axes.grid(True, alpha=0.3, color='#EDF2F7')
        
        self.axes.set_facecolor('#FFFFFF')
        self.axes.tick_params(colors='#475569')
        for spine in self.axes.spines.values():
            spine.set_color('#E2E8F0')
        
        self.fig.tight_layout()
        self.draw()

    def plot_pie_chart(self) -> None:
        """Plot pie chart of today's productivity vs distraction."""
        if not matplotlib:
            return
            
        # Get today's data
        today = datetime.now()
        start_ts = int(today.replace(hour=0, minute=0, second=0, microsecond=0).timestamp())
        end_ts = int(today.replace(hour=23, minute=59, second=59, microsecond=999999).timestamp())
        
        productive, total = get_daily_stats(start_ts, end_ts)
        distracted = max(0, total - productive)
        
        if total == 0:
            # No data yet
            self.axes.clear()
            self.axes.text(0.5, 0.5, 'No data yet today', ha='center', va='center', 
                          transform=self.axes.transAxes, color='#475569', fontsize=12)
            self.axes.set_title('Today\'s Activity', color='#111217', fontsize=14, fontweight='bold')
        else:
            # Clear previous plot
            self.axes.clear()
            
            # Pie chart
            sizes = [productive, distracted]
            colors = ['#2BBF9A', '#FF8C42']
            labels = ['Productive', 'Distracted']
            
            wedges, texts, autotexts = self.axes.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%',
                                                    startangle=90)
            
            # Style text
            for text in texts:
                text.set_color('#475569')
                text.set_fontsize(10)
            for autotext in autotexts:
                autotext.set_color('#111217')
                autotext.set_fontweight('bold')
            
            self.axes.set_title('Today\'s Activity', color='#111217', fontsize=14, fontweight='bold')
        
        self.axes.set_facecolor('#FFFFFF')
        
        self.fig.tight_layout()
        self.draw()


