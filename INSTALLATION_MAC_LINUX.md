# Recorder Studio Pro - macOS/Linux Installation Guide

## 📋 Step-by-Step Installation

### Step 1: Install Python

**macOS (using Homebrew):**
```bash
brew install python@3.12
python3 --version
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3.12 python3.12-venv python3-pip
python3 --version
```

**Linux (Fedora):**
```bash
sudo dnf install python3.12 python3.12-devel
python3 --version
```

---

### Step 2: Install FFmpeg

**macOS:**
```bash
brew install ffmpeg
ffmpeg -version
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
ffmpeg -version
```

**Linux (Fedora):**
```bash
sudo dnf install ffmpeg
ffmpeg -version
```

---

### Step 3: Install Git (Optional)

**macOS:**
```bash
brew install git
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install git
```

**Linux (Fedora):**
```bash
sudo dnf install git
```

---

### Step 4: Clone/Download Project

**Option A: Using Git (Recommended)**
```bash
git clone https://github.com/AftabJ09/Recorder-Studio-Pro.git
cd Recorder-Studio-Pro
```

**Option B: Download ZIP**
1. Go to https://github.com/AftabJ09/Recorder-Studio-Pro
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open Terminal in the extracted folder

---

### Step 5: Run Setup Script

#### Option A: Automatic Setup (Recommended)
```bash
# Make script executable
chmod +x setup.sh

# Run the setup script
./setup.sh
```

The script will automatically:
- Create a virtual environment
- Activate it
- Install all dependencies
- Verify FFmpeg installation

#### Option B: Manual Setup
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

---

## ✅ Verification

After setup, verify everything works:

```bash
# Activate virtual environment (if not already)
source venv/bin/activate

# Check Python
python --version

# Check FFmpeg
ffmpeg -version

# Check pip packages
pip list

# Try importing key packages
python -c "import customtkinter; print('customtkinter: OK')"
python -c "import cv2; print('opencv-python: OK')"
python -c "import mss; print('mss: OK')"
python -c "import sounddevice; print('sounddevice: OK')"
```

---

## 🎯 Running the App

### Every Time You Want to Use the App:

```bash
# 1. Navigate to project folder (if not already there)
cd /path/to/Recorder-Studio-Pro

# 2. Activate virtual environment
source venv/bin/activate

# 3. Run the application
python app.py
```

### Create an Alias (Optional)

Add to your shell profile (`~/.bashrc`, `~/.zshrc`, or `~/.profile`):

```bash
alias recorder='cd /path/to/Recorder-Studio-Pro && source venv/bin/activate && python app.py'
```

Then run:
```bash
source ~/.bashrc  # or ~/.zshrc
```

Now you can just type `recorder` to launch the app!

---

### Create a Desktop Shortcut (Linux/GNOME)

Create a file `~/.local/share/applications/recorder-studio.desktop`:

```ini
[Desktop Entry]
Version=1.0
Type=Application
Name=Recorder Studio Pro
Comment=Professional screen and camera recording application
Exec=bash -c "cd /path/to/Recorder-Studio-Pro && source venv/bin/activate && python app.py"
Icon=media-record
Terminal=false
Categories=Utility;Video;
```

---

## 🔧 Troubleshooting

### "Python not found"
```bash
# Check if Python is installed
which python3

# Install if missing
# macOS: brew install python@3.12
# Linux (Ubuntu): sudo apt-get install python3.12
```

### "FFmpeg not found"
```bash
# Check if FFmpeg is installed
ffmpeg -version

# Install if missing
# macOS: brew install ffmpeg
# Linux (Ubuntu): sudo apt-get install ffmpeg
```

### "Permission denied" when running setup.sh
```bash
# Make script executable
chmod +x setup.sh

# Run again
./setup.sh
```

### "Module not found" errors
```bash
# Activate virtual environment (you should see (venv) in prompt)
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

### "sounddevice" installation fails on Linux
```bash
# Install audio development libraries
sudo apt-get install libasound2-dev  # Ubuntu/Debian
sudo dnf install alsa-lib-devel      # Fedora

# Reinstall sounddevice
pip install sounddevice --upgrade
```

### "cv2" (OpenCV) import errors
```bash
# Reinstall OpenCV
pip uninstall opencv-python -y
pip install opencv-python==4.8.1.26
```

### Virtual environment issues
```bash
# Create a fresh virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

---

## 📦 What Gets Installed

When you run `./setup.sh` or `pip install -r requirements.txt`, these packages are installed:

- **customtkinter** - Modern GUI framework
- **opencv-python** - Camera and image processing
- **mss** - Screen capture
- **sounddevice** - Audio recording
- **numpy** - Numerical operations
- **Pillow** - Image manipulation
- **screeninfo** - Monitor detection
- **GitPython** - Git integration
- **pytest** - Testing framework
- And several others...

---

## 🚀 Quick Reference Commands

```bash
# Navigate to project folder
cd Recorder-Studio-Pro

# Activate virtual environment
source venv/bin/activate

# Deactivate virtual environment
deactivate

# Run the application
python app.py

# Install/reinstall dependencies
pip install -r requirements.txt

# Check installed packages
pip list

# Upgrade all packages
pip install -r requirements.txt --upgrade

# Uninstall a specific package
pip uninstall package_name
```

---

## 🆘 Still Having Issues?

1. **Check Python version** - Should be 3.8 or higher
2. **Verify FFmpeg** - Run `ffmpeg -version`
3. **Check logs** in `~/.recorder_studio/`
4. **Try manual setup** instead of the script
5. **Create fresh environment** - Delete venv and start over
6. **Check GitHub Issues** for known problems

---

## 📚 System-Specific Notes

### macOS-Specific
- If using M1/M2 (Apple Silicon), some packages may need specific builds
- Use Homebrew for best compatibility
- May need to install Xcode Command Line Tools:
  ```bash
  xcode-select --install
  ```

### Linux-Specific
- Different distributions may have different package managers
- Audio support may require additional libraries
- Screen capture works best with X11 (may have issues on Wayland)

---

**That's it! You're ready to start recording!** 🎬
