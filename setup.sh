#!/bin/bash

# Recorder Studio Pro - Setup Script (Linux/macOS)
# This script sets up the development environment and installs all dependencies

set -e

echo "========================================"
echo "Recorder Studio Pro - Environment Setup"
echo "========================================"
echo ""

# Check Python version
echo "[1/5] Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✓ Python $PYTHON_VERSION found"
echo ""

# Create virtual environment
echo "[2/5] Creating virtual environment..."
if [ -d "venv" ]; then
    echo "Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "[3/5] Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "[4/5] Upgrading pip..."
pip install --upgrade pip setuptools wheel
echo "✓ Pip upgraded"
echo ""

# Install requirements
echo "[5/5] Installing dependencies from requirements.txt..."
if [ -f "requirements.txt" ]; then
    pip install -r requirements.txt
    echo "✓ All dependencies installed successfully"
else
    echo "❌ requirements.txt not found in current directory"
    exit 1
fi
echo ""

# Check for FFmpeg
echo "[Optional] Checking FFmpeg installation..."
if ! command -v ffmpeg &> /dev/null; then
    echo "⚠ FFmpeg is not installed. It is required for video encoding."
    echo "Install FFmpeg:"
    echo "  - macOS: brew install ffmpeg"
    echo "  - Linux (Ubuntu/Debian): sudo apt-get install ffmpeg"
    echo "  - Linux (Fedora): sudo dnf install ffmpeg"
else
    FFMPEG_VERSION=$(ffmpeg -version 2>&1 | head -n 1)
    echo "✓ $FFMPEG_VERSION"
fi
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Activate virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the application:"
echo "   python app.py"
echo ""
echo "For more information, see README.md"
echo ""
