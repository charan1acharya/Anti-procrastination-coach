@echo off
echo Starting APC with Administrator Privileges...
echo.
echo This is required for website blocking functionality.
echo.
pause

powershell -Command "Start-Process python -ArgumentList 'main.py' -Verb RunAs -WorkingDirectory '%~dp0'"

echo.
echo If the application didn't start, please run it manually as administrator.
pause
