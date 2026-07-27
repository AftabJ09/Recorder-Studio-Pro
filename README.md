# Recorder Studio Pro

A professional desktop screen and camera recording application with project management, audio capture, overlays, and Git integration.

## Features

- **Screen Recording**: Capture full screen, specific monitor, or custom region
- **Camera Support**: Webcam, USB cameras, Android devices via ADB, GoPro
- **Audio Recording**: Microphone and system audio capture
- **Overlays**: Add camera overlay to screen recording
- **Project Management**: Create, organize, and export recording projects
- **Git Integration**: Version control for projects with GitHub integration
- **Professional Profiles**: Pre-configured settings for YouTube, TikTok, Instagram, etc.
- **Screenshot Capture**: Take screenshots during recording
- **Hotkey Support**: Global hotkeys for recording control

## Installation

### Requirements
- Python 3.8+
- FFmpeg (for video encoding)
- Windows/macOS/Linux

### Setup

1. Clone repository:
```bash
git clone https://github.com/AftabJ09/Recorder-Studio-Pro.git
cd Recorder-Studio-Pro
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\\Scripts\\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Install FFmpeg:
   - **Windows**: Download from https://ffmpeg.org/download.html
   - **macOS**: `brew install ffmpeg`
   - **Linux**: `sudo apt-get install ffmpeg`

5. Run application:
```bash
python app.py
```

## Usage

### Starting a Recording

1. Launch the application
2. Select camera and audio device (optional)
3. Click "Start Recording"
4. Choose recording source (screen or window)
5. Click "Stop Recording" to finish

### Project Management

- All recordings are saved to `~/RecorderStudio/`
- Each project contains:
  - `video.mp4` - Recorded video
  - `metadata.json` - Project metadata
  - `notes.md` - User notes
  - `thumbnails/` - Auto-captured thumbnails
  - `logs/` - Recording logs

### Settings

Open Settings to configure:
- Resolution (720p, 1080p, 1440p, 4K)
- Frame rate (24, 30, 60, 120 FPS)
- Audio devices
- Theme (dark/light)
- Hotkeys

## Configuration

Configuration is stored in `~/.recorder_studio/config.json`:

```json
{
  "theme": "dark",
  "resolution": "1920x1080",
  "fps": 30,
  "aspect_ratio": "16:9",
  "hotkeys": {
    "start": "F9",
    "pause": "F10",
    "stop": "F11",
    "screenshot": "F12"
  }
}
```

## Architecture

### Core Modules
- **camera_manager.py** - Camera detection and preview
- **screen_capture.py** - Screen capture handling
- **audio_manager.py** - Audio recording
- **recorder.py** - FFmpeg-based video encoding
- **project_manager.py** - Project management
- **github_sync.py** - Git integration

### UI Layer
- **main_window.py** - Primary UI container
- **widgets.py** - Custom UI components
- **dialogs.py** - Configuration dialogs

### Devices Layer
- **webcam.py** - Webcam support
- **usb_camera.py** - USB camera support
- **android.py** - Android via ADB
- **gopro.py** - GoPro support

## Development

Run tests:
```bash
pytest tests/
```

## License

MIT License

## Support

For issues and feature requests, please use GitHub Issues.
