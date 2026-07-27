# Recorder Studio Pro - Setup Script (Windows PowerShell)
# This script sets up the development environment and installs all dependencies

# Run as Administrator for best results

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Recorder Studio Pro - Environment Setup" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Check Python version
Write-Host "[1/5] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion found" -ForegroundColor Green
}
catch {
    Write-Host "❌ Python is not installed or not in PATH." -ForegroundColor Red
    Write-Host "Please install Python 3.8 or higher from https://www.python.org/" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Create virtual environment
Write-Host "[2/5] Creating virtual environment..." -ForegroundColor Yellow
if (Test-Path "venv") {
    Write-Host "Virtual environment already exists. Skipping creation." -ForegroundColor Cyan
}
else {
    python -m venv venv
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
}
Write-Host ""

# Activate virtual environment
Write-Host "[3/5] Activating virtual environment..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1
Write-Host "✓ Virtual environment activated" -ForegroundColor Green
Write-Host ""

# Upgrade pip
Write-Host "[4/5] Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip setuptools wheel
Write-Host "✓ Pip upgraded" -ForegroundColor Green
Write-Host ""

# Install requirements
Write-Host "[5/5] Installing dependencies from requirements.txt..." -ForegroundColor Yellow
if (Test-Path "requirements.txt") {
    pip install -r requirements.txt
    Write-Host "✓ All dependencies installed successfully" -ForegroundColor Green
}
else {
    Write-Host "❌ requirements.txt not found in current directory" -ForegroundColor Red
    exit 1
}
Write-Host ""

# Check for FFmpeg
Write-Host "[Optional] Checking FFmpeg installation..." -ForegroundColor Yellow
try {
    $ffmpegVersion = ffmpeg -version 2>&1 | Select-Object -First 1
    Write-Host "✓ $ffmpegVersion" -ForegroundColor Green
}
catch {
    Write-Host "⚠ FFmpeg is not installed. It is required for video encoding." -ForegroundColor Yellow
    Write-Host "Download from: https://ffmpeg.org/download.html" -ForegroundColor Yellow
    Write-Host "Instructions:" -ForegroundColor Yellow
    Write-Host "  1. Download the full build from https://ffmpeg.org/download.html" -ForegroundColor Yellow
    Write-Host "  2. Extract to C:\ffmpeg" -ForegroundColor Yellow
    Write-Host "  3. Add C:\ffmpeg\bin to your system PATH" -ForegroundColor Yellow
}
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Setup Complete!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Next steps:" -ForegroundColor Green
Write-Host "1. Run the application:" -ForegroundColor Green
Write-Host "   python app.py" -ForegroundColor Cyan
Write-Host ""
Write-Host "For more information, see README.md" -ForegroundColor Green
Write-Host ""
