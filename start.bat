@echo off
chcp 65001 >nul
echo ========================================
echo StudyMate: AI-Powered Learning Assistant
echo ========================================
echo.

set ROOT=%~dp0
cd /d "%ROOT%"

echo Starting StudyMate...
echo.

echo Step 1: Activating virtual environment...
call "%ROOT%.venv\Scripts\activate.bat"
if errorlevel 1 (
    echo Error: Virtual environment not found. Run: python -m venv .venv
    pause
    exit /b 1
)

echo Python environment ready.
python --version

echo.
echo Step 2: Installing dependencies...
pip install -e ".\[dev]"
if errorlevel 1 (
    echo Error: Failed to install dependencies.
    pause
    exit /b 1
)

echo.
echo Step 3: Initializing StudyMate...
studymate init
if errorlevel 1 (
    echo Error: Failed to initialize StudyMate.
    pause
    exit /b 1
)

echo.
echo Step 4: Starting StudyMate server...
echo Please wait while the server starts...
echo.
echo Once started, open your browser and go to:
echo http://localhost:3782
echo.
echo Press Ctrl+C to stop the server.
echo.

studymate start

pause
