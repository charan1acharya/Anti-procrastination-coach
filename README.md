# APC - Anti-Procrastination Companion 🚀

A powerful desktop productivity app built with Python and PyQt5 that helps you stay focused, track your productivity, and overcome procrastination through intelligent monitoring, voice motivation, and gamification.

## ✨ Features

### 🎯 Real-Time Monitoring
- **App & Tab Monitoring**: Detects your current active window/app using `psutil` and `pywin32`
- **Comprehensive Blocking**: Block both applications and websites with a unified interface
- **Website Blocker**: Blocks distracting websites by modifying the Windows hosts file
- **App Blocker**: Detects and alerts when you switch to distracting applications
- **Webcam Monitoring**: Uses OpenCV to detect drowsiness and keep you alert

### ⏱️ Focus Timer (Pomodoro)
- **Customizable Sessions**: Set your own session and break durations
- **Voice Alerts**: Automated voice notifications when sessions/breaks end
- **Session Tracking**: Logs completed focus sessions for analytics

### 🗣️ Voice Roasts & Motivation
- **100+ Motivational Quotes**: Extensive collection of productivity quotes and roasts
- **Text-to-Speech**: Uses `pyttsx3` for natural voice delivery
- **Random Selection**: Varied messages to keep motivation fresh

### 📊 Analytics & Progress Tracking
- **SQLite Database**: Persistent storage of all activity and progress data
- **Visual Charts**: Matplotlib-powered charts showing daily/weekly productivity
- **Streak Tracking**: Monitors consecutive productive days
- **App Usage Stats**: Tracks which applications you use most

### 🏆 Challenge Mode (Gamification)
- **Achievement System**: 10 unlockable achievements for various milestones
- **Streak Rewards**: Track and celebrate your consistency
- **Progress Visualization**: See your growth over time

### 🎨 Modern UI/UX
- **Dark Theme**: Sleek dark interface with blue/purple accents
- **Sidebar Navigation**: Easy access to all features
- **Responsive Design**: Clean, professional appearance
- **Smooth Animations**: Polished user experience

## 🛠️ Installation

### Prerequisites
- Python 3.7+
- Windows OS (for app monitoring features)

### Quick Start
1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd anti-procrastination/APC
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## 📋 Requirements

The app uses the following key dependencies:
- **PyQt5**: Modern GUI framework
- **pyttsx3**: Text-to-speech functionality
- **psutil**: System monitoring
- **pywin32**: Windows API integration
- **opencv-python**: Webcam monitoring
- **matplotlib**: Data visualization

## 🚀 Usage Guide

### Getting Started
1. **Launch the app** and you'll see the main dashboard
2. **Configure allowed apps** in Settings to define what's productive
3. **Start a focus session** using the Pomodoro timer
4. **Monitor your progress** through the Analytics tab

### Key Features

#### 🏠 Dashboard (Home)
- **Real-time app monitoring**: See which app you're currently using
- **Quick stats**: View your focus streak and daily progress
- **Motivation area**: Get inspired with quotes or request a roast
- **Website blocking controls**: Start/stop website blocking directly from home
- **Live updates**: Stats refresh automatically every 5 seconds

#### 🛡️ Blocking Configuration
- **App Blocking**: Configure which applications to block and monitor
- **Website Blocking**: Set up domain blocking with hosts file modification
- **Quick Actions**: Use preset configurations (Study, Work, Gaming modes)
- **Test Configuration**: Verify your blocking setup works correctly
- **Save/Load**: Persist your blocking preferences

#### ⏱️ Focus Mode
- **Set session duration**: Choose your focus session length (1-180 minutes)
- **Set break duration**: Choose your break length (1-60 minutes)
- **Start/Pause/Reset**: Full control over your timer
- **Voice notifications**: Hear when sessions start/end

#### 📊 Analytics
- **Daily Overview**: 7-day productivity chart with stacked bars
- **Weekly Trend**: Line chart showing productivity over 4 weeks
- **Today's Activity**: Pie chart of productive vs distracted time
- **Refresh button**: Update charts with latest data

#### ⚙️ Settings
- **Allowed Apps**: Define which applications are considered productive
- **Voice Alerts**: Enable/disable voice notifications
- **App Monitoring**: Toggle real-time app tracking
- **Webcam Monitoring**: Enable drowsiness detection

#### 🏆 Achievements
- **View all achievements**: See what you can unlock
- **Progress tracking**: Monitor your journey to each achievement
- **Unlock dates**: See when you earned each achievement

## �� Achievement System

Unlock achievements by:
- **First Focus**: Complete your first focus session
- **Streak Master**: Maintain a 3-day focus streak
- **Week Warrior**: Complete 7 days of focus
- **Deep Worker**: Complete a 2-hour focus session
- **Night Owl**: Focus for 1 hour after 10 PM
- **Early Bird**: Focus for 1 hour before 8 AM
- **Consistency King**: Maintain a 7-day focus streak
- **Productivity Pro**: Accumulate 50 hours of focus time
- **Distraction Destroyer**: Go 24 hours without distractions
- **Focus Legend**: Maintain a 30-day focus streak

## 📁 Project Structure

```
APC/
├── main.py                 # Application entry point
├── gui/                    # PyQt5 UI components
│   ├── main_window.py      # Main window and pages
│   └── styles.qss          # Dark theme stylesheet
├── monitoring/             # System monitoring
│   ├── app_monitor.py      # Active app detection
│   ├── webcam_monitor.py   # Drowsiness detection
│   └── web_blocker.py      # Website blocking via hosts file
├── gui/                    # PyQt5 UI components
│   ├── main_window.py      # Main window and pages
│   ├── blocking_config.py  # Blocking configuration interface
│   └── styles.qss          # Dark theme stylesheet
├── voice/                  # Text-to-speech
│   └── tts.py             # Voice service
├── analytics/              # Data and visualization
│   ├── logger.py          # SQLite database operations
│   └── charts.py          # Matplotlib charts
├── data/                   # Configuration and data
│   ├── quotes.txt         # Motivational quotes
│   ├── blocked_domains.txt # Blocked website domains
│   ├── blocked_apps.txt   # Blocked application names
│   └── apc.db             # SQLite database (auto-generated)
└── assets/                 # Icons and resources
```

## 🔧 Configuration

### Customizing Allowed Apps
Edit the allowed apps list in Settings to define what applications are considered productive for your workflow.

### Adding More Quotes
Add your own motivational quotes to `data/quotes.txt` (one per line).

### Blocking Configuration
The application now features a comprehensive blocking system for both applications and websites:

#### App Blocking
- **Configure Blocked Apps**: Add applications to block in the Blocking Configuration page
- **Real-time Detection**: Get alerts when you switch to blocked applications
- **Motivational Alerts**: Receive voice and text messages to stay focused

#### Website Blocking
- **System-level Blocking**: Uses hosts file modification for complete website blocking
- **Admin Required**: Run as administrator for website blocking functionality
- **Automatic Backup**: Your hosts file is automatically backed up before changes
- **Easy Control**: Start/stop blocking from the Blocking Configuration page

#### Quick Presets
- **Study Mode**: Blocks social media and entertainment
- **Work Mode**: Blocks gaming and social media  
- **Gaming Mode**: Blocks social media and streaming

### Manual Configuration
You can also edit the configuration files directly:
- **Apps**: Edit `data/blocked_apps.txt` (one app per line)
- **Websites**: Edit `data/blocked_domains.txt` (one domain per line)

**Note**: Website blocking modifies your system's hosts file. Always run the application as administrator when using this feature.

## 🐛 Troubleshooting

### Common Issues

**App monitoring not working**:
- Ensure you're running on Windows
- Check that `pywin32` is properly installed
- Run as administrator if needed

**Voice not working**:
- Verify `pyttsx3` is installed correctly
- Check your system's text-to-speech settings
- Try different voice options in your OS

**Charts not displaying**:
- Ensure `matplotlib` is installed
- Check that the database file is writable
- Verify data exists in the database

### Performance Tips
- Disable webcam monitoring if not needed
- Reduce monitoring frequency for better performance
- Close unused tabs to improve app detection accuracy

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:
- Bug fixes
- New features
- UI/UX improvements
- Additional quotes or achievements
- Performance optimizations

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Built with PyQt5 for the modern UI
- Uses OpenCV for computer vision features
- Inspired by productivity techniques like Pomodoro
- Designed for maximum focus and minimal distractions

---

**Ready to boost your productivity? Start your focus journey with APC today!** 🚀
