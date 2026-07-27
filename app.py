#!/usr/bin/env python3
"""
Recorder Studio Pro - Main Application Entry Point
A professional desktop screen and camera recording application
"""

import sys
import os
import logging
import json
from pathlib import Path

try:
    import customtkinter as ctk
except ImportError:
    print("Error: customtkinter not installed. Run: pip install customtkinter")
    sys.exit(1)

from core.utils import setup_logging, load_config, save_config, get_project_folder
from ui.main_window import MainWindow

# Setup logging
logger = setup_logging()

def initialize_application():
    """Initialize application: load config, create folders, setup UI"""
    try:
        # Load or create config
        config = load_config()
        
        # Create necessary directories
        project_folder = get_project_folder()
        project_folder.mkdir(parents=True, exist_ok=True)
        
        logger.info("Application initialized successfully")
        return config
    except Exception as e:
        logger.error(f"Failed to initialize application: {e}")
        raise

def main():
    """Main entry point"""
    try:
        # Initialize app
        config = initialize_application()
        
        # Setup CustomTkinter appearance
        ctk.set_appearance_mode(config.get('theme', 'dark'))
        ctk.set_default_color_theme("blue")
        
        # Create and run main window
        root = ctk.CTk()
        app = MainWindow(root, config)
        root.mainloop()
        
    except Exception as e:
        logger.critical(f"Application crashed: {e}", exc_info=True)
        sys.exit(1)

if __name__ == "__main__":
    main()
