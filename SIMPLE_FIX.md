# 🔧 Simple Fix for Website Blocking

## The Problem
The app is not running as Administrator, so it can't modify the hosts file to block websites.

## ✅ EASIEST SOLUTION (Try This First)

### Step 1: Close the app completely
- Close the application window
- Make sure it's not running in the background

### Step 2: Right-click on `main.py`
1. Open File Explorer
2. Navigate to the APC folder
3. **Right-click** on `main.py` (don't double-click!)
4. Select **"Run as administrator"** from the menu
5. Click **"Yes"** on the UAC (User Account Control) prompt

### Step 3: Verify it worked
1. Look at the terminal/console window that opens
2. The title bar should say **"Administrator: ..."** or **"Administrator: Python"**
3. In the app, go to **Blocking Configuration** → **Quick Actions** tab
4. Click **"🔍 Run Diagnostics"**
5. It should now show: **"Admin Privileges: ✅ Yes"**

### Step 4: Try blocking
1. Go to **Home** page
2. Click **"🚫 Start Blocking"** in the Website Blocking section
3. It should work now!

---

## 🔍 If That Doesn't Work

### Alternative Method: Command Prompt

1. Press **Windows Key + X**
2. Select **"Windows PowerShell (Admin)"** or **"Command Prompt (Admin)"**
3. Click **"Yes"** on the UAC prompt
4. Type these commands (press Enter after each):
   ```
   cd "C:\Users\charu\OneDrive\Desktop\my project\anti procrastination\APC"
   python main.py
   ```

---

## 🧪 Test Admin First

Before running the main app, test if admin works:

1. **Right-click** on `test_admin.py`
2. Select **"Run as administrator"**
3. Click **"Yes"** on the UAC prompt
4. It should say: **"✅ SUCCESS: Running as Administrator!"**

If this test works but the main app doesn't, there's a different issue.

---

## ❓ Still Not Working?

**Check these things:**

1. **Are you clicking "Yes" on the UAC prompt?**
   - You MUST click "Yes" when Windows asks for permission
   - If you click "No", it won't run as admin

2. **Is Python installed?**
   - Open a regular Command Prompt
   - Type: `python --version`
   - If it says "not recognized", Python isn't installed or not in PATH

3. **Are you right-clicking (not double-clicking)?**
   - Double-clicking won't run as admin
   - You MUST right-click and select "Run as administrator"

4. **Check the terminal window title**
   - When running as admin, the title should say "Administrator:"
   - If it doesn't, it's not running as admin

---

## 💡 Quick Checklist

- [ ] Closed the app completely
- [ ] Right-clicked on `main.py` (not double-clicked)
- [ ] Selected "Run as administrator"
- [ ] Clicked "Yes" on UAC prompt
- [ ] Terminal window title says "Administrator:"
- [ ] Diagnostics show "Admin Privileges: ✅ Yes"

If all these are checked and it still doesn't work, there might be a deeper system issue.

