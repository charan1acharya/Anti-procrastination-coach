# 🔐 How to Run APC as Administrator

## Why You Need Admin Privileges

Website blocking requires administrator privileges because it modifies the Windows hosts file (`C:\Windows\System32\drivers\etc\hosts`), which is a protected system file.

## ✅ Method 1: Use the Batch File (Easiest)

1. **Right-click** on `run_as_admin.bat`
2. Select **"Run as administrator"**
3. Click **"Yes"** on the UAC (User Account Control) prompt
4. The application should start with admin privileges

**How to verify it worked:**
- The terminal window title should say "Administrator: ..."
- In the app, go to Blocking Configuration → Quick Actions → Run Diagnostics
- It should show "Admin Privileges: ✅ Yes"

## ✅ Method 2: Right-Click on main.py

1. **Right-click** on `main.py` in File Explorer
2. Select **"Run as administrator"** (if available)
3. Click **"Yes"** on the UAC prompt

## ✅ Method 3: Command Prompt/PowerShell

1. Press **Windows Key + X**
2. Select **"Windows PowerShell (Admin)"** or **"Command Prompt (Admin)"**
3. Click **"Yes"** on the UAC prompt
4. Navigate to the APC folder:
   ```powershell
   cd "C:\Users\charu\OneDrive\Desktop\my project\anti procrastination\APC"
   ```
5. Run the application:
   ```powershell
   python main.py
   ```

## ✅ Method 4: File Explorer Terminal

1. Navigate to the APC folder in File Explorer
2. **Right-click** in an empty area of the folder
3. Select **"Open in Terminal"** or **"Open PowerShell window here"**
4. If you see "Open in Terminal (Admin)", select that instead
5. Run:
   ```powershell
   python main.py
   ```

## 🔍 How to Verify Admin Privileges

After starting the app, check if you have admin privileges:

1. Go to **Blocking Configuration** page (🛡️ Blocking in sidebar)
2. Click the **"⚡ Quick Actions"** tab
3. Click **"🔍 Run Diagnostics"** button
4. Look for **"Admin Privileges: ✅ Yes"**

If it shows **"❌ No"**, the app is not running as administrator.

## ⚠️ Troubleshooting

### UAC Prompt Not Appearing
- Make sure you right-clicked and selected "Run as administrator"
- Don't just double-click the file
- Check your UAC settings in Windows

### "Access Denied" Errors
- Make sure you clicked "Yes" on the UAC prompt
- Try closing and reopening the app
- Restart your computer if issues persist

### Batch File Doesn't Work
- Use Method 2, 3, or 4 instead
- Make sure Python is installed and in your PATH
- Try running `python --version` in a regular command prompt first

### Still Not Working?
1. Check if Python is installed: `python --version`
2. Make sure you're in the correct directory (the APC folder)
3. Try running the diagnostics in the app to see specific error messages

## 💡 Tip

If you use the app frequently, you can:
1. Create a desktop shortcut to `run_as_admin.bat`
2. Right-click the shortcut → Properties
3. Click "Advanced" → Check "Run as administrator"
4. Now you can double-click the shortcut and it will always run as admin

---

**Remember:** You must run as administrator **every time** you want to use website blocking. App blocking (detecting distracting apps) works without admin privileges, but website blocking requires it.

