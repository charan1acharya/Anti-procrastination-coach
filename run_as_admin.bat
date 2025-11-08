@echo off
title APC - Run as Administrator
color 0A

REM Check if already running as admin
net session >nul 2>&1
if %errorLevel% == 0 (
    echo ========================================
    echo   Already running as Administrator!
    echo ========================================
    echo.
    cd /d "%~dp0"
    echo Starting application...
    echo.
    python main.py
    if %ERRORLEVEL% NEQ 0 (
        echo.
        echo ERROR: Failed to start application.
        echo Make sure Python is installed and in your PATH.
        echo.
        pause
    )
    exit /b
)

echo ========================================
echo   APC - Anti-Procrastination Companion
echo   Starting with Administrator Privileges
echo ========================================
echo.
echo This is required for website blocking functionality.
echo.
echo IMPORTANT: You will see a UAC (User Account Control) prompt.
echo Please click "Yes" to allow administrator access.
echo.
echo Press any key to continue...
pause >nul

cd /d "%~dp0"
echo.
echo Current directory: %CD%
echo.
echo Attempting to start application with admin privileges...
echo.

REM Method 1: Try PowerShell
echo Trying PowerShell method...
powershell -NoProfile -ExecutionPolicy Bypass -Command "Start-Process python -ArgumentList 'main.py' -Verb RunAs -WorkingDirectory '%CD%'"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Application should be starting with admin privileges...
    echo Check the window title - it should say "Administrator:"
    echo.
    timeout /t 2 >nul
    exit /b
)

REM Method 2: Try using runas command
echo.
echo PowerShell method failed. Trying alternative method...
echo.

REM Create a temporary VBScript to elevate
echo Set UAC = CreateObject^("Shell.Application"^) > "%TEMP%\elevate.vbs"
echo UAC.ShellExecute "python", "main.py", "%CD%", "runas", 1 >> "%TEMP%\elevate.vbs"
cscript //nologo "%TEMP%\elevate.vbs"
del "%TEMP%\elevate.vbs"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo Application should be starting with admin privileges...
    timeout /t 2 >nul
    exit /b
)

REM If all methods fail, show manual instructions
echo.
echo ========================================
echo   AUTOMATIC METHODS FAILED
echo ========================================
echo.
echo Please use one of these manual methods:
echo.
echo METHOD 1 - Right-click main.py:
echo   1. Right-click on "main.py" in this folder
echo   2. Select "Run as administrator"
echo   3. Click "Yes" on the UAC prompt
echo.
echo METHOD 2 - Command Prompt (Admin):
echo   1. Press Windows Key + X
echo   2. Select "Windows PowerShell (Admin)" or "Command Prompt (Admin)"
echo   3. Click "Yes" on the UAC prompt
echo   4. Navigate to: %CD%
echo   5. Run: python main.py
echo.
echo METHOD 3 - Test admin first:
echo   1. Right-click "test_admin.py"
echo   2. Select "Run as administrator"
echo   3. This will verify admin privileges work
echo.
pause
