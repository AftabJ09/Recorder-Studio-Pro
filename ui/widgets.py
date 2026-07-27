"""Custom UI Widgets"""

import customtkinter as ctk
import numpy as np
from PIL import Image, ImageTk

class PreviewPanel(ctk.CTkFrame):
    """Camera/Screen preview panel"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.preview_label = ctk.CTkLabel(
            self,
            text="Preview",
            fg_color="gray20",
            text_color="white"
        )
        self.preview_label.pack(fill='both', expand=True, padx=1, pady=1)
    
    def update_frame(self, frame: np.ndarray):
        """Update preview with new frame"""
        try:
            from PIL import Image, ImageTk
            image = Image.fromarray(frame)
            image = image.resize((640, 480))  # Scale for preview
            photo = ImageTk.PhotoImage(image)
            self.preview_label.configure(image=photo)
            self.preview_label.image = photo
        except Exception as e:
            pass

class LevelMeter(ctk.CTkFrame):
    """Audio level meter widget"""
    
    def __init__(self, parent, width=200, height=30, **kwargs):
        super().__init__(parent, width=width, height=height, **kwargs)
        self.width = width
        self.height = height
        self.current_level = 0.0
        
        self.canvas = ctk.CTkCanvas(
            self,
            width=width,
            height=height,
            bg='gray20',
            highlightthickness=0
        )
        self.canvas.pack(fill='both', expand=True)
        self._draw_meter()
    
    def set_level(self, level: float):
        """Set audio level (0.0 to 1.0)"""
        self.current_level = min(1.0, max(0.0, level * 10))  # Scale
        self._draw_meter()
    
    def _draw_meter(self):
        """Draw level meter"""
        self.canvas.delete('all')
        
        # Background
        self.canvas.create_rectangle(0, 0, self.width, self.height, fill='gray20')
        
        # Level bar
        bar_width = self.width * self.current_level
        color = 'green' if self.current_level < 0.7 else 'yellow' if self.current_level < 0.9 else 'red'
        self.canvas.create_rectangle(0, 0, bar_width, self.height, fill=color)
        
        # Border
        self.canvas.create_rectangle(0, 0, self.width, self.height, outline='white')

class ControlPanel(ctk.CTkFrame):
    """Recording control panel"""
    
    def __init__(self, parent, on_start=None, on_stop=None, on_pause=None,
                 on_settings=None, on_screenshot=None, **kwargs):
        super().__init__(parent, **kwargs)
        
        self.on_start = on_start or (lambda: None)
        self.on_stop = on_stop or (lambda: None)
        self.on_pause = on_pause or (lambda: None)
        self.on_settings = on_settings or (lambda: None)
        self.on_screenshot = on_screenshot or (lambda: None)
        
        # Button frame
        button_frame = ctk.CTkFrame(self)
        button_frame.pack(side='left', padx=10, pady=10)
        
        self.start_btn = ctk.CTkButton(
            button_frame,
            text="Start Recording",
            fg_color="green",
            command=self.on_start
        )
        self.start_btn.pack(side='left', padx=5)
        
        self.stop_btn = ctk.CTkButton(
            button_frame,
            text="Stop",
            fg_color="red",
            command=self.on_stop,
            state='disabled'
        )
        self.stop_btn.pack(side='left', padx=5)
        
        self.pause_btn = ctk.CTkButton(
            button_frame,
            text="Pause",
            fg_color="orange",
            command=self.on_pause,
            state='disabled'
        )
        self.pause_btn.pack(side='left', padx=5)
        
        screenshot_btn = ctk.CTkButton(
            button_frame,
            text="Screenshot",
            command=self.on_screenshot
        )
        screenshot_btn.pack(side='left', padx=5)
        
        # Settings button
        settings_frame = ctk.CTkFrame(self)
        settings_frame.pack(side='right', padx=10, pady=10)
        
        settings_btn = ctk.CTkButton(
            settings_frame,
            text="Settings",
            command=self.on_settings
        )
        settings_btn.pack(side='left', padx=5)
    
    def set_recording_state(self, recording: bool):
        """Update button states based on recording state"""
        if recording:
            self.start_btn.configure(state='disabled')
            self.stop_btn.configure(state='normal')
            self.pause_btn.configure(state='normal')
        else:
            self.start_btn.configure(state='normal')
            self.stop_btn.configure(state='disabled')
            self.pause_btn.configure(state='disabled')
