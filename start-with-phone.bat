@echo off
rem Same as start.bat, but your phone (on the same home Wi-Fi) can use the remote too.
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo First run: setting up. This takes about 1 minute...
  python -m venv .venv
  if errorlevel 1 (
    echo.
    echo Python was not found. Install Python first. See docs\HOW-TO-USE.md, step A1.
    pause
    exit /b 1
  )
  ".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt
)
".venv\Scripts\python.exe" app\main.py --phone
pause
