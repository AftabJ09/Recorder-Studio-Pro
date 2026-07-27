@echo off
REM Recorder Studio Pro - Setup Script (Windows)
REM This script sets up the development environment and installs all dependencies

echo ========================================
echo Recorder Studio Pro - Environment Setup
echo ========================================
echo.

REM Check Python version
echo [1/5] Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python 3.8 or higher from https://www.python.org/
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo Python %PYTHON_VERSION% found
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
if exist venv (
    echo Virtual environment already exists. Skipping creation.
) else (
    python -m venv venv
    echo Virtual environment created
)
echo.

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
echo Virtual environment activated
echo.

REM Upgrade pip
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip setuptools wheel
echo Pip upgraded
echo.

REM Install requirements
echo [5/5] Installing dependencies from requirements.txt...
if exist requirements.txt (
    pip install -r requirements.txt
    echo All dependencies installed successfully
) else (
    echo Error: requirements.txt not found in current directory
    pause
    exit /b 1
)
echo.

REM Check for FFmpeg
echo [Optional] Checking FFmpeg installation...
ffmpeg -version >nul 2>&1
if errorlevel 1 (
    echo Warning: FFmpeg is not installed. It is required for video encoding.
    echo Download from: https://ffmpeg.org/download.html
    echo Instructions:
    echo   1. Download the full build from https://ffmpeg.org/download.html
    echo   2. Extract to C:\ffmpeg
    echo   3. Add C:\ffmpeg\bin to your system PATH
) else (
    for /f "tokens=*" %%i in ('ffmpeg -version 2^>^&1 ^| findstr /r "ffmpeg version"') do set FFMPEG_VERSION=%%i
    echo %FFMPEG_VERSION%
)
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Run the application:
echo    python app.py
echo.
echo For more information, see README.md
echo.
pause
