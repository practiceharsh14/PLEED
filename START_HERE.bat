@echo off
title Global Development Scorecard
cd /d "%~dp0"
where python >nul 2>nul
if errorlevel 1 (
  echo Python 3.10 or newer is required. Install from https://www.python.org/downloads/
  echo Select "Add Python to PATH" during installation.
  pause
  exit /b 1
)
if not exist ".venv\Scripts\python.exe" python -m venv .venv
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
  echo Installation failed. Check internet access and try again.
  pause
  exit /b 1
)
".venv\Scripts\python.exe" -m streamlit run app.py
pause
