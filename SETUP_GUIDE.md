# Recorder Studio Pro - Complete Setup Guide

## 📋 Prerequisites

Before running the app, ensure you have:

### 1. **Python 3.8+**
```bash
python --version
# Should show Python 3.8 or higher
```

### 2. **FFmpeg** (Required for recording)
- **Download:** https://ffmpeg.org/download.html
- **Windows:** Download the build, extract to `C:\ffmpeg`, and add `C:\ffmpeg\bin` to your PATH
- **macOS:** `brew install ffmpeg`
- **Linux:** `sudo apt-get install ffmpeg`

Verify installation:
```bash
ffmpeg -version
```

### 3. **Git** (Optional, for version control)
- Download from https://git-scm.com/
- Or via package managers: `brew install git` (macOS) or `sudo apt-get install git` (Linux)

---

## 🚀 Quick Start Guide

### **Windows Users**

#### Option 1: Automatic Setup (Recommended)
```bash
# Run the batch script (double-click or run in CMD)
setup.bat
```

#### Option 2: PowerShell Setup
```powershell
# Open PowerShell as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup_windows.ps1
```

#### Option 3: Manual Setup
```bash
# 1. Create virtual environment
python -m venv venv

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

---

### **macOS/Linux Users**

#### Option 1: Automatic Setup (Recommended)
```bash
# Make the script executable
chmod +x setup.sh

# Run the setup script
./setup.sh
```

#### Option 2: Manual Setup
```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

---

## 📦 What Gets Installed

The `requirements.txt` file includes:

| Package | Version | Purpose |
|---------|---------|----------|
| customtkinter | 5.2.0 | Modern GUI framework |
| opencv-python | 4.8.1.26 | Camera capture & image processing |
| mss | 9.0.1 | Fast screen capture |
| sounddevice | 0.4.6 | Audio input/output |
| numpy | 1.24.3 | Array operations |
| Pillow | 10.1.0 | Image manipulation |
| screeninfo | 0.8.1 | Monitor information |
| psutil | 5.9.5 | System monitoring |
| GitPython | 3.1.37 | Git operations |
| pytest | 7.4.2 | Testing framework |
| imageio-ffmpeg | 0.4.9 | FFmpeg wrapper |
| pywin32 | 306 | Windows API (Windows only) |
| PyAV | 12.0.0 | FFmpeg binding |
| adb-shell | 0.4.1 | Android ADB communication |
| scrcpy-client | 0.0.3 | scrcpy integration |

---

## 🔧 Troubleshooting

### **Issue: "FFmpeg not found"**

**Windows:**
```bash
# Check if FFmpeg is installed
ffmpeg -version

# If not installed:
# 1. Download from https://ffmpeg.org/download.html
# 2. Extract to C:\ffmpeg
# 3. Add C:\ffmpeg\bin to your system PATH
# 4. Restart your computer
```

**macOS:**
```bash
brew install ffmpeg
ffmpeg -version
```

**Linux:**
```bash
sudo apt-get update
sudo apt-get install ffmpeg
ffmpeg -version
```

---

### **Issue: "Module not found" or "No module named..."

```bash
# Make sure virtual environment is activated
# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

---

### **Issue: "Permission denied" (macOS/Linux)**

```bash
# Make setup script executable
chmod +x setup.sh
chmod +x app.py

# Run with proper permissions
./setup.sh
```

---

### **Issue: "OpenCV not working" or "cv2 import error"**

```bash
# Uninstall and reinstall
pip uninstall opencv-python -y
pip install opencv-python==4.8.1.26
```

---

### **Issue: "sounddevice not working"

**Windows:**
```bash
# May need to install with specific backend
pip install --upgrade sounddevice
```

**macOS:**
```bash
# May need to install with Xcode Command Line Tools
xcode-select --install
```

**Linux:**
```bash
# Install audio libraries
sudo apt-get install libasound2-dev
pip install sounddevice
```

---

### **Issue: "pywin32 not working" (Windows)**

```bash
# Install and post-install
pip install pywin32
python Scripts/pywin32_postinstall.py -install
```

---

## 🎯 First Run

When you first run the app:

```bash
python app.py
```

The application will:

1. ✓ Automatically create `config.json` with default settings
2. ✓ Create `RecorderStudio` folder in your home directory
3. ✓ Create project folders for recordings
4. ✓ Initialize logging
5. ✓ Detect your camera and audio devices

**Default Settings:**
- Theme: Dark
- Recording Folder: `~/RecorderStudio/`
- Resolution: 1920x1080
- FPS: 30
- Aspect Ratio: 16:9

---

## 📁 Project Folder Structure

After first run, the following structure is created:

```
~/.recorder_studio/
├── config.json                    # User settings

~/RecorderStudio/
├── Recording_20260727_143022/    # Project folder
│   ├── video.mp4                 # Recorded video
│   ├── metadata.json             # Project metadata
│   ├── notes.md                  # User notes
│   ├── settings.json             # Recording settings used
│   ├── logs/
│   │   └── recording.log         # Detailed logs
│   └── thumbnails/
│       └── screenshot_001.png    # Auto-captured thumbnails

.
├── venv/                         # Virtual environment
├── app.py                        # Main application
├── requirements.txt              # Dependencies
├── setup.sh                      # Linux/macOS setup
├── setup.bat                     # Windows setup
├── setup_windows.ps1             # Windows PowerShell setup
└── README.md                     # Documentation
```

---

## ✅ Verification Checklist

After setup, verify everything works:

```bash
# 1. Verify Python
python --version
# Expected: Python 3.8 or higher

# 2. Activate virtual environment (if used)
# Windows: venv\Scripts\activate
# macOS/Linux: source venv/bin/activate

# 3. Verify dependencies
pip list
# Should show all packages from requirements.txt

# 4. Verify FFmpeg
ffmpeg -version
# Expected: FFmpeg version and build info

# 5. Test imports (optional)
python -c "import customtkinter; print('customtkinter OK')"
python -c "import cv2; print('opencv OK')"
python -c "import mss; print('mss OK')"

# 6. Run the app
python app.py
```

---

## 🏗️ Build Standalone Executable (Optional)

Create a standalone EXE file without needing Python installed:

```bash
# 1. Install PyInstaller
pip install pyinstaller

# 2. Build executable
pyinstaller --onefile --windowed --name RecorderStudioPro app.py

# 3. Find the EXE
# Location: dist/RecorderStudioPro.exe

# 4. (Optional) Add icon
pyinstaller --onefile --windowed --icon=app.ico --name RecorderStudioPro app.py
```

---

## 🌐 Optional: GitHub Integration Setup

After first run, you can configure GitHub integration:

1. Launch the app: `python app.py`
2. Click "Settings" → "GitHub"
3. Enter:
   - Repository URL (e.g., `https://github.com/username/repo.git`)
   - Branch (e.g., `main`)
   - GitHub Username
   - Personal Access Token (with repo permissions)
4. Click "Save"

---

## 🆘 Getting Help

### Check Logs
```bash
# View application logs
cat ~/.recorder_studio/config.json          # Check settings
cat logs/app.log                            # Check error logs (if exists)
```

### Common Commands

```bash
# Check if packages are installed
pip show customtkinter
pip show opencv-python

# Reinstall all dependencies
pip install -r requirements.txt --force-reinstall

# Upgrade all packages
pip install -r requirements.txt --upgrade

# Clean pip cache
pip cache purge
```

### Run in Debug Mode

Edit `core/utils.py` and change:
```python
logger = setup_logging(log_level=logging.DEBUG)
```

Then run:
```bash
python app.py
```

---

## 📚 Next Steps

1. ✓ Run the application
2. ✓ Configure your recording settings
3. ✓ Select your camera and microphone
4. ✓ Start recording!
5. ✓ Save and manage projects

---

## 📖 For More Information

- **Main README:** See `README.md` for features and usage
- **Architecture:** See `README.md` → Architecture section
- **GitHub Issues:** Report bugs or request features

---

**That's it! Recorder Studio Pro is now ready to use.** 🎬
