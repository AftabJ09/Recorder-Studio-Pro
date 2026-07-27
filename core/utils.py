"""Utility functions: logging, config, timestamps, helpers"""

import logging
import json
import os
from pathlib import Path
from datetime import datetime
import platform

# Setup logging
def setup_logging(log_level=logging.INFO):
    """Setup application logging"""
    logger = logging.getLogger('RecorderStudio')
    logger.setLevel(log_level)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(log_level)
    
    # Formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_handler.setFormatter(formatter)
    
    if not logger.handlers:
        logger.addHandler(console_handler)
    
    return logger

logger = setup_logging()

# Config management
CONFIG_FILE = Path.home() / '.recorder_studio' / 'config.json'
PROJECT_FOLDER = Path.home() / 'RecorderStudio'

DEFAULT_CONFIG = {
    'theme': 'dark',
    'camera': 'webcam:0',
    'microphone': '',
    'export_folder': str(Path.home() / 'Videos'),
    'recording_folder': str(Path.home() / 'Videos' / 'RecorderStudio'),
    'aspect_ratio': '16:9',
    'resolution': '1920x1080',
    'fps': 30,
    'window_position': [100, 100],
    'window_size': [1200, 800],
    'github': {
        'repo_url': '',
        'branch': 'main',
        'username': '',
        'token': ''
    },
    'hotkeys': {
        'start': 'F9',
        'pause': 'F10',
        'resume': 'F10',
        'stop': 'F11',
        'screenshot': 'F12',
        'hide_camera': 'Ctrl+H',
        'mute_mic': 'Ctrl+M',
        'push_to_talk': 'Ctrl+T'
    }
}

def load_config():
    """Load config from file or create default"""
    try:
        if CONFIG_FILE.exists():
            with open(CONFIG_FILE, 'r') as f:
                config = json.load(f)
                logger.info(f"Config loaded from {CONFIG_FILE}")
                return {**DEFAULT_CONFIG, **config}
        else:
            save_config(DEFAULT_CONFIG)
            logger.info(f"Default config created at {CONFIG_FILE}")
            return DEFAULT_CONFIG.copy()
    except Exception as e:
        logger.error(f"Failed to load config: {e}")
        return DEFAULT_CONFIG.copy()

def save_config(config):
    """Save config to file"""
    try:
        CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(CONFIG_FILE, 'w') as f:
            json.dump(config, f, indent=2)
        logger.info(f"Config saved to {CONFIG_FILE}")
    except Exception as e:
        logger.error(f"Failed to save config: {e}")

def get_project_folder():
    """Get or create projects folder"""
    return PROJECT_FOLDER

def get_timestamp():
    """Get current timestamp for filenames"""
    return datetime.now().strftime('%Y%m%d_%H%M%S')

def get_timestamp_readable():
    """Get readable timestamp"""
    return datetime.now().strftime('%Y-%m-%d %H:%M:%S')

def parse_resolution(resolution_str):
    """Parse resolution string like '1920x1080' to tuple (1920, 1080)"""
    try:
        width, height = map(int, resolution_str.lower().split('x'))
        return (width, height)
    except:
        return (1920, 1080)  # Default

def get_system_info():
    """Get system information"""
    return {
        'system': platform.system(),
        'release': platform.release(),
        'machine': platform.machine(),
        'python': platform.python_version()
    }
