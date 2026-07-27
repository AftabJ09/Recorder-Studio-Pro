"""Main Window - Primary UI container"""

import logging
import customtkinter as ctk
from pathlib import Path
import threading

from core.recorder import Recorder
from core.camera_manager import CameraManager
from core.screen_capture import ScreenCapture
from core.audio_manager import AudioManager
from core.project_manager import ProjectManager
from core.utils import get_project_folder, parse_resolution
from ui.widgets import PreviewPanel, ControlPanel, LevelMeter
from ui.dialogs import SettingsDialog, MetadataDialog, GitHubDialog

logger = logging.getLogger('RecorderStudio')

class MainWindow:
    """Main application window"""
    
    def __init__(self, root, config):
        self.root = root
        self.config = config
        self.root.title("Recorder Studio Pro")
        self.root.geometry(f"{config.get('window_size', [1200, 800])[0]}x{config.get('window_size', [1200, 800])[1]}")
        
        # Initialize managers
        self.camera_manager = CameraManager()
        self.screen_capture = ScreenCapture()
        self.audio_manager = AudioManager()
        self.project_manager = ProjectManager(get_project_folder())
        self.recorder: Recorder = None
        
        # State
        self.recording = False
        self.selected_camera = None
        self.selected_monitor = None
        
        # Setup UI
        self._setup_ui()
        self._load_devices()
        
        logger.info("Main window initialized")
    
    def _setup_ui(self):
        """Setup UI layout"""
        # Main container
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Top frame: Preview
        preview_frame = ctk.CTkFrame(main_frame)
        preview_frame.pack(fill='both', expand=True, pady=(0, 10))
        
        self.preview_panel = PreviewPanel(preview_frame)
        self.preview_panel.pack(fill='both', expand=True)
        
        # Middle frame: Level meter
        meter_frame = ctk.CTkFrame(main_frame)
        meter_frame.pack(fill='x', pady=(0, 10))
        
        ctk.CTkLabel(meter_frame, text="Audio Level:").pack(side='left', padx=5)
        self.level_meter = LevelMeter(meter_frame, width=200, height=30)
        self.level_meter.pack(side='left', padx=5, fill='x', expand=True)
        
        # Bottom frame: Controls
        control_frame = ctk.CTkFrame(main_frame)
        control_frame.pack(fill='x')
        
        self.control_panel = ControlPanel(
            control_frame,
            on_start=self._on_start_recording,
            on_stop=self._on_stop_recording,
            on_pause=self._on_pause_recording,
            on_settings=self._on_settings,
            on_screenshot=self._on_screenshot
        )
        self.control_panel.pack(fill='x', expand=True)
        
        # Status bar
        status_frame = ctk.CTkFrame(self.root, height=30)
        status_frame.pack(fill='x', side='bottom')
        
        self.status_label = ctk.CTkLabel(status_frame, text="Ready", text_color="green")
        self.status_label.pack(side='left', padx=10, pady=5)
    
    def _load_devices(self):
        """Load and initialize devices"""
        try:
            # Detect cameras
            cameras = self.camera_manager.detect_devices()
            if cameras:
                self.selected_camera = cameras[0].id
                self.camera_manager.connect_device(self.selected_camera)
                self.status_label.configure(text=f"Camera: {cameras[0].name}", text_color="green")
            
            # Detect audio devices
            self.audio_manager.detect_devices()
            
            # Detect monitors
            monitors = self.screen_capture.detect_monitors()
            if monitors:
                self.selected_monitor = monitors[0].id
                self.screen_capture.set_monitor(self.selected_monitor)
        except Exception as e:
            logger.error(f"Failed to load devices: {e}")
            self.status_label.configure(text="Error loading devices", text_color="red")
    
    def _on_start_recording(self):
        """Start recording"""
        try:
            if self.recording:
                return
            
            # Create project
            project_path = self.project_manager.create_project("Recording")
            if not project_path:
                self.status_label.configure(text="Failed to create project", text_color="red")
                return
            
            # Create recorder
            resolution = parse_resolution(self.config.get('resolution', '1920x1080'))
            output_path = project_path / 'video.mp4'
            
            self.recorder = Recorder(
                str(output_path),
                width=resolution[0],
                height=resolution[1],
                fps=self.config.get('fps', 30)
            )
            
            # Start components
            self.camera_manager.start_preview()
            self.screen_capture.start_capture()
            self.audio_manager.start_recording()
            self.recorder.start_recording()
            
            # Start writing frames
            threading.Thread(target=self._record_loop, daemon=True).start()
            
            self.recording = True
            self.status_label.configure(text="Recording...", text_color="yellow")
            self.control_panel.set_recording_state(True)
            
            logger.info("Recording started")
        except Exception as e:
            logger.error(f"Failed to start recording: {e}")
            self.status_label.configure(text=f"Error: {str(e)}", text_color="red")
    
    def _on_stop_recording(self):
        """Stop recording"""
        try:
            if not self.recording:
                return
            
            self.recording = False
            
            # Stop components
            self.camera_manager.stop_preview()
            self.screen_capture.stop_capture()
            self.audio_manager.stop_recording()
            if self.recorder:
                self.recorder.stop_recording()
            
            # Save metadata
            self.project_manager.save_metadata()
            
            self.status_label.configure(text="Recording stopped", text_color="green")
            self.control_panel.set_recording_state(False)
            
            logger.info("Recording stopped")
        except Exception as e:
            logger.error(f"Failed to stop recording: {e}")
            self.status_label.configure(text=f"Error: {str(e)}", text_color="red")
    
    def _on_pause_recording(self):
        """Pause recording"""
        if self.recorder and self.recording:
            self.recorder.pause_recording()
            self.status_label.configure(text="Recording paused", text_color="orange")
    
    def _on_screenshot(self):
        """Take screenshot"""
        if self.project_manager.current_project and self.screen_capture.get_frame() is not None:
            from core.utils import get_timestamp
            screenshot_path = self.project_manager.current_project / 'thumbnails' / f"screenshot_{get_timestamp()}.png"
            self.screen_capture.capture_screenshot(str(screenshot_path))
            logger.info(f"Screenshot saved")
    
    def _on_settings(self):
        """Open settings dialog"""
        dialog = SettingsDialog(self.root, self.config)
        dialog.window.transient(self.root)
        logger.info("Settings dialog opened")
    
    def _record_loop(self):
        """Main recording loop"""
        while self.recording:
            try:
                # Get frames
                camera_frame = self.camera_manager.get_frame()
                screen_frame = self.screen_capture.get_frame()
                
                # Combine frames if both available
                if screen_frame is not None and self.recorder:
                    if camera_frame is not None:
                        # TODO: Apply overlay
                        pass
                    self.recorder.add_frame(screen_frame)
                
                # Update audio level
                level = self.audio_manager.get_level()
                self.level_meter.set_level(level['level'])
                
            except Exception as e:
                logger.error(f"Recording loop error: {e}")
                break
