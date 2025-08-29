# 🛡️ Blocking Configuration Guide

## Overview

The new **Blocking Configuration** feature allows you to comprehensively manage which applications and websites should be blocked during your focus sessions. This replaces the simple allowed apps system with a more powerful and flexible blocking system.

## 🚀 New Features

### 📱 App Blocking
- **Block Specific Apps**: Choose exactly which applications to block
- **Real-time Detection**: Get alerts when you switch to blocked apps
- **Motivational Messages**: Receive voice and text alerts to stay focused
- **Easy Management**: Add/remove apps with a simple interface

### 🌐 Website Blocking
- **System-level Blocking**: Uses hosts file modification for complete blocking
- **Admin Protection**: Requires administrator privileges for security
- **Automatic Backup**: Your hosts file is backed up before changes
- **Easy Restoration**: One-click to restore normal access

### ⚡ Quick Actions
- **Preset Configurations**: Study, Work, and Gaming modes
- **Category Buttons**: Add common apps/websites by category
- **Test Configuration**: Verify your blocking setup works
- **Start/Stop All**: Control all blocking features at once

## 📋 How to Use

### 1. Access the Blocking Configuration
1. Launch the application
2. Click on **"🛡️ Blocking"** in the sidebar
3. You'll see three tabs: **App Blocking**, **Website Blocking**, and **Quick Actions**

### 2. Configure App Blocking

#### 📱 App Blocking Tab
- **Enable/Disable**: Toggle app blocking on/off
- **Add Apps**: Type app names (e.g., `chrome.exe`, `discord.exe`) and click "Add App"
- **Remove Apps**: Select an app from the list and click "Remove Selected"
- **Preset Categories**: Click buttons to add common apps:
  - **Social Media**: Discord, Telegram, WhatsApp, Slack
  - **Gaming**: Steam, Epic Games, Battle.net, Origin
  - **Entertainment**: Spotify, Netflix, Disney+, HBO Max

#### Example App Names:
```
discord.exe
telegram.exe
whatsapp.exe
slack.exe
steam.exe
epicgameslauncher.exe
battle.net.exe
origin.exe
spotify.exe
netflix.exe
chrome.exe
firefox.exe
```

### 3. Configure Website Blocking

#### 🌐 Website Blocking Tab
- **Enable/Disable**: Toggle website blocking on/off
- **Add Websites**: Type domains (e.g., `facebook.com`, `youtube.com`) and click "Add Website"
- **Remove Websites**: Select a website from the list and click "Remove Selected"
- **Preset Categories**: Click buttons to add common websites:
  - **Social Media**: Facebook, Instagram, Twitter, TikTok, Reddit
  - **Video Streaming**: YouTube, Netflix, Hulu, Disney+, HBO Max
  - **News/Sports**: CNN, BBC, ESPN, Bleacher Report

#### Example Domains:
```
facebook.com
instagram.com
youtube.com
twitter.com
x.com
tiktok.com
reddit.com
netflix.com
hulu.com
disneyplus.com
```

### 4. Use Quick Actions

#### ⚡ Quick Actions Tab
- **Start All Blocking**: Activates both app and website blocking
- **Stop All Blocking**: Deactivates all blocking features
- **Preset Modes**:
  - **📚 Study Mode**: Blocks social media and entertainment
  - **💼 Work Mode**: Blocks gaming and social media
  - **🎮 Gaming Mode**: Blocks social media and streaming
- **Test Configuration**: Verify your blocking setup works correctly

## 🔧 Advanced Configuration

### Manual File Editing
You can also edit the configuration files directly:

#### `data/blocked_apps.txt`
```
# Blocked Applications
# Add applications you want to block (one per line)
# Use the exact executable name (e.g., chrome.exe, firefox.exe)

discord.exe
telegram.exe
whatsapp.exe
slack.exe
steam.exe
epicgameslauncher.exe
battle.net.exe
origin.exe
spotify.exe
netflix.exe
```

#### `data/blocked_domains.txt`
```
facebook.com
instagram.com
youtube.com
twitter.com
x.com
tiktok.com
reddit.com
netflix.com
hulu.com
disneyplus.com
```

### Preset Configurations

#### Study Mode
- **Apps**: Discord, Telegram, WhatsApp, Slack, Spotify
- **Websites**: Facebook, Instagram, YouTube, Twitter, Reddit, TikTok

#### Work Mode
- **Apps**: Discord, Telegram, WhatsApp, Slack, Steam, Epic Games
- **Websites**: Facebook, Instagram, YouTube, Twitter, Reddit, TikTok, Netflix

#### Gaming Mode
- **Apps**: Discord, Telegram, WhatsApp, Slack, Spotify, Netflix
- **Websites**: Facebook, Instagram, Twitter, Reddit, TikTok

## 🛡️ Security & Safety

### Website Blocking Safety
- **Admin Required**: Website blocking requires administrator privileges
- **Automatic Backup**: Your hosts file is automatically backed up
- **Reversible**: All changes can be undone with "Stop Blocking"
- **No Permanent Changes**: Only modifies the hosts file temporarily

### App Blocking Safety
- **Detection Only**: App blocking only detects and alerts, doesn't force-close apps
- **User Control**: You can still use blocked apps if needed
- **Motivational**: Uses positive reinforcement to encourage focus

## 🧪 Testing Your Configuration

### Test Website Blocking
1. Go to **Quick Actions** tab
2. Click **"Test Current Settings"**
3. Check the results:
   - ✅ **Working**: Domain is blocked
   - ❌ **Not Working**: Domain is still accessible
   - ⚪ **Not Enabled**: Website blocking is disabled

### Test App Blocking
1. Add some apps to the blocked list
2. Switch to one of those apps
3. You should see:
   - Motivational message in the app
   - Voice alert (if enabled)
   - Activity logged as unproductive

## 🔄 Migration from Old System

### If you were using the old "Allowed Apps" system:
1. The new system is **backward compatible**
2. Your old allowed apps settings will still work
3. You can gradually migrate to the new blocking system
4. Both systems can work together during transition

### Migration Steps:
1. Go to **Settings** → **Allowed Apps** to see your old configuration
2. Go to **Blocking** → **App Blocking** to set up the new system
3. Add the apps you want to block (opposite of your allowed apps)
4. Test the new system
5. Once satisfied, you can remove the old allowed apps

## 🐛 Troubleshooting

### Website Blocking Issues
- **"Admin privileges required"**: Run the app as administrator
- **"Failed to start blocking"**: Check if hosts file is read-only
- **"Websites still accessible"**: Wait a few seconds for DNS cache to update

### App Blocking Issues
- **"App not detected"**: Make sure you're using the exact executable name
- **"No alerts"**: Check if app blocking is enabled
- **"Voice not working"**: Check your system's text-to-speech settings

### General Issues
- **"Configuration not saving"**: Check file permissions in the data folder
- **"Presets not loading"**: Restart the application
- **"UI not updating"**: Click "Load Configuration" to refresh

## 💡 Tips & Best Practices

### Effective Blocking Strategy
1. **Start Small**: Begin with a few key distractions
2. **Be Specific**: Use exact app names and domains
3. **Test Regularly**: Use the test function to verify blocking works
4. **Adjust Over Time**: Add/remove items based on your needs

### Productivity Tips
1. **Use Presets**: Start with Study/Work/Gaming modes
2. **Customize Gradually**: Add specific apps/websites as needed
3. **Combine with Focus Timer**: Use blocking during Pomodoro sessions
4. **Track Progress**: Monitor your productivity in Analytics

### Safety Tips
1. **Backup First**: Always backup before major changes
2. **Test in Browser**: Verify website blocking works
3. **Keep Admin Access**: Don't lose administrator privileges
4. **Document Changes**: Keep notes of your configuration

## 🎯 Example Configurations

### For Students
```
Apps: discord.exe, telegram.exe, spotify.exe, netflix.exe
Websites: facebook.com, instagram.com, youtube.com, tiktok.com, reddit.com
```

### For Remote Workers
```
Apps: discord.exe, telegram.exe, whatsapp.exe, slack.exe, steam.exe
Websites: facebook.com, instagram.com, youtube.com, twitter.com, reddit.com
```

### For Content Creators
```
Apps: discord.exe, telegram.exe, spotify.exe
Websites: facebook.com, instagram.com, twitter.com, tiktok.com
```

---

**🎉 You're now ready to take control of your digital distractions!**

The new blocking configuration system gives you complete control over what gets blocked during your focus sessions. Start with the presets, customize as needed, and watch your productivity soar!
