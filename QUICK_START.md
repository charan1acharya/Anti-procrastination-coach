# 🚀 APC Quick Start Guide

## Get Started in 3 Steps

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Test the Installation
```bash
python test_app.py
```
You should see: `🎉 All tests passed! APC is ready to use.`

### 3. Launch the App
```bash
python main.py
```

## 🎯 What You'll See

### 🏠 Dashboard (Home)
- **Real-time app monitoring**: Shows which app you're currently using
- **Focus streak**: Tracks your consecutive productive days
- **Motivation area**: Click "Inspire Me" for quotes or "Roast Me" for tough love
- **Live stats**: Updates every 5 seconds

### ⏱️ Focus Mode
- **Set your session**: Choose 1-180 minutes for focus time
- **Set your break**: Choose 1-60 minutes for breaks
- **Start the timer**: Click "Start" to begin your focus session
- **Voice alerts**: Hear when sessions start/end

### 📊 Analytics
- **Daily Overview**: 7-day productivity chart
- **Weekly Trend**: 4-week productivity line chart
- **Today's Activity**: Pie chart of productive vs distracted time
- **Refresh**: Click to update with latest data

### ⚙️ Settings
- **Allowed Apps**: Define what's productive (e.g., `code.exe`, `pycharm64.exe`)
- **Voice Alerts**: Enable/disable voice notifications
- **Monitoring**: Toggle app and webcam monitoring

### 🏆 Achievements
- **View progress**: See all 10 unlockable achievements
- **Track growth**: Monitor your journey to each milestone
- **Celebrate wins**: See when you earned each achievement

## 🎮 First Steps

1. **Configure your productive apps** in Settings
2. **Start a 25-minute focus session** in Focus Mode
3. **Check your progress** in Analytics
4. **Get motivated** with quotes on the Dashboard

## 🔧 Customization

### Add Your Own Quotes
Edit `data/quotes.txt` and add one quote per line.

### Block More Websites
Add domains to `data/blocked_domains.txt` (one per line).

### Adjust Voice Settings
The app uses your system's default text-to-speech voice.

## 🐛 Troubleshooting

**Voice not working?**
- Check your system's text-to-speech settings
- Ensure audio is not muted

**App monitoring not working?**
- Make sure you're on Windows
- Run as administrator if needed

**Charts not showing?**
- Check that matplotlib is installed
- Ensure the database file is writable

## 🎉 Ready to Boost Your Productivity?

The APC app is designed to help you:
- ✅ Stay focused with real-time monitoring
- ✅ Track your progress with detailed analytics
- ✅ Stay motivated with voice encouragement
- ✅ Build consistency with streak tracking
- ✅ Celebrate achievements with gamification

**Start your productivity journey today!** 🚀
