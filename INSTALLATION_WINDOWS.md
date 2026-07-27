# Recorder Studio Pro - Windows Installation Guide

## 📋 Step-by-Step Installation

### Step 1: Install Python

1. Go to https://www.python.org/downloads/
2. Download **Python 3.12** (or later)
3. Run the installer
4. **IMPORTANT:** Check "Add Python to PATH"
5. Click "Install Now"
6. Verify installation:
   ```bash
   python --version
   ```

---

### Step 2: Install FFmpeg

1. Go to https://ffmpeg.org/download.html
2. Click "Windows builds by BtbN"
3. Download the **full build** (ffmpeg-master-latest-win64-gpl.zip)
4. Extract to `C:\ffmpeg`
5. Add to PATH:
   - Open "Environment Variables"
   - Click "Edit the system environment variables"
   - Click "Environment Variables" button
   - Under "System variables", select "Path" and click "Edit"
   - Click "New" and add: `C:\ffmpeg\bin`
   - Click "OK" three times
6. Restart your computer
7. Verify installation:
   ```bash
   ffmpeg -version
   ```

---

### Step 3: Clone/Download Project

Option A: Using Git (if installed)
```bash
git clone https://github.com/AftabJ09/Recorder-Studio-Pro.git
cd Recorder-Studio-Pro
```

Option B: Manual Download
1. Go to https://github.com/AftabJ09/Recorder-Studio-Pro
2. Click "Code" → "Download ZIP"
3. Extract the ZIP file
4. Open Command Prompt in the extracted folder

---

### Step 4: Run Setup Script

#### Option A: Batch File (Recommended)
```bash
setup.bat
```

#### Option B: PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.\setup_windows.ps1
```

#### Option C: Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

---

## ✅ Verification

After setup, verify everything works:

```bash
# Activate virtual environment first
venv\Scripts\activate

# Check Python
python --version

# Check FFmpeg
ffmpeg -version

# Check pip packages
pip list

# Try importing key packages
python -c "import customtkinter; print('OK')"
python -c "import cv2; print('OK')"
```

---

## 🎯 Running the App

### Every Time You Want to Use the App:

```bash
# 1. Open Command Prompt or PowerShell in the project folder

# 2. Activate virtual environment
venv\Scripts\activate

# 3. Run the application
python app.py
```

### Create a Shortcut (Optional)

1. Right-click on desktop → New → Shortcut
2. Location: `C:\Windows\System32\cmd.exe /K "C:\path\to\project\venv\Scripts\activate && python app.py"`
3. Name: "Recorder Studio Pro"
4. Click Finish
5. Right-click shortcut → Properties → Advanced → Check "Run as administrator"
6. Click OK

---

## 🔧 Troubleshooting

### "Python not found"
- Verify Python is installed: `python --version`
- Make sure Python is added to PATH
- Restart Command Prompt after adding to PATH

### "FFmpeg not found"
- Verify FFmpeg is extracted to `C:\ffmpeg`
- Make sure `C:\ffmpeg\bin` is in PATH
- Restart Command Prompt or computer

### "Module not found"
- Make sure virtual environment is activated (you should see `(venv)` in prompt)
- Reinstall dependencies: `pip install -r requirements.txt --force-reinstall`

### "Permission denied" during installation
- Run Command Prompt as Administrator
- Try again

### "pip is not recognized"
- Verify Python is in PATH
- Try: `python -m pip install -r requirements.txt`

---

## 🚀 Quick Reference Commands

```bash
# Activate virtual environment
venv\Scripts\activate

# Deactivate virtual environment
deactivate

# Run the application
python app.py

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check installed packages
pip list

# Uninstall all packages
pip freeze | xargs pip uninstall -y
```

---

## 📦 What Gets Installed

When you run `setup.bat` or `pip install -r requirements.txt`, these packages are installed:

- **customtkinter** - Modern GUI framework
- **opencv-python** - Camera and image processing
- **mss** - Screen capture
- **sounddevice** - Audio recording
- **numpy** - Numerical operations
- **Pillow** - Image manipulation
- **screeninfo** - Monitor detection
- **GitPython** - Git integration
- **pytest** - Testing
- **pywin32** - Windows API access
- And several others...

---

## 🆘 Still Having Issues?

1. **Check logs** in `~/.recorder_studio/`
2. **Verify all prerequisites** are installed
3. **Try the manual setup** instead of the batch file
4. **Restart your computer** after installing FFmpeg
5. **Run as Administrator** if you see permission errors
6. **Check GitHub Issues** for known problems

---

**That's it! You're ready to start recording!** 🎬
