"""Screen Capture - Handle screen, monitor, window, and region capture"""

import logging
import threading
import mss
import numpy as np
from typing import Optional, Tuple, List
from dataclasses import dataclass

try:
    import screeninfo
except ImportError:
    screeninfo = None

logger = logging.getLogger('RecorderStudio')

@dataclass
class Monitor:
    """Monitor information"""
    id: int
    name: str
    width: int
    height: int
    x: int
    y: int

class ScreenCapture:
    """Capture screen content"""
    
    def __init__(self):
        self.mss = mss.mss()
        self.monitors: List[Monitor] = []
        self.current_monitor: Optional[Monitor] = None
        self.capture_thread: Optional[threading.Thread] = None
        self.capture_running = False
        self.frame_buffer = None
        self.capture_mode = 'fullscreen'  # 'fullscreen', 'monitor', 'window', 'region'
        self.region = None  # (x, y, width, height)
        
    def detect_monitors(self) -> List[Monitor]:
        """Detect available monitors"""
        self.monitors = []
        
        if screeninfo:
            try:
                for i, monitor in enumerate(screeninfo.get_monitors()):
                    m = Monitor(
                        id=i,
                        name=f"Monitor {i}",
                        width=monitor.width,
                        height=monitor.height,
                        x=monitor.x,
                        y=monitor.y
                    )
                    self.monitors.append(m)
                    logger.info(f"Found monitor: {m.name} ({m.width}x{m.height})")
            except Exception as e:
                logger.error(f"Failed to detect monitors: {e}")
        
        if not self.monitors:
            # Fallback to MSS
            for i, monitor in enumerate(self.mss.monitors[1:]):
                m = Monitor(
                    id=i,
                    name=f"Monitor {i}",
                    width=monitor['width'],
                    height=monitor['height'],
                    x=monitor['left'],
                    y=monitor['top']
                )
                self.monitors.append(m)
        
        if self.monitors:
            self.current_monitor = self.monitors[0]
            logger.info(f"Detected {len(self.monitors)} monitor(s)")
        
        return self.monitors
    
    def set_monitor(self, monitor_id: int) -> bool:
        """Set capture monitor"""
        monitor = next((m for m in self.monitors if m.id == monitor_id), None)
        if monitor:
            self.current_monitor = monitor
            self.capture_mode = 'monitor'
            logger.info(f"Set capture monitor to {monitor.name}")
            return True
        return False
    
    def set_region(self, x: int, y: int, width: int, height: int) -> bool:
        """Set custom capture region"""
        self.region = (x, y, width, height)
        self.capture_mode = 'region'
        logger.info(f"Set capture region: {x}, {y}, {width}x{height}")
        return True
    
    def start_capture(self) -> bool:
        """Start screen capture in background thread"""
        if not self.current_monitor and not self.region:
            logger.error("No monitor or region configured")
            return False
        
        self.capture_running = True
        self.capture_thread = threading.Thread(target=self._capture_loop, daemon=True)
        self.capture_thread.start()
        logger.info("Screen capture started")
        return True
    
    def stop_capture(self):
        """Stop screen capture"""
        self.capture_running = False
        if self.capture_thread:
            self.capture_thread.join(timeout=2)
        logger.info("Screen capture stopped")
    
    def _capture_loop(self):
        """Capture loop running in background thread"""
        while self.capture_running:
            try:
                if self.capture_mode == 'region' and self.region:
                    x, y, width, height = self.region
                    monitor_dict = {'left': x, 'top': y, 'width': width, 'height': height}
                elif self.current_monitor:
                    monitor_dict = {
                        'left': self.current_monitor.x,
                        'top': self.current_monitor.y,
                        'width': self.current_monitor.width,
                        'height': self.current_monitor.height
                    }
                else:
                    break
                
                screenshot = self.mss.grab(monitor_dict)
                frame = np.array(screenshot)
                # Convert RGBA to RGB
                if frame.shape[2] == 4:
                    frame = frame[:, :, :3]
                self.frame_buffer = frame
            except Exception as e:
                logger.error(f"Capture error: {e}")
                break
    
    def get_frame(self) -> Optional[np.ndarray]:
        """Get current screen frame"""
        return self.frame_buffer
    
    def capture_screenshot(self, filepath: str) -> bool:
        """Capture single screenshot to file"""
        try:
            import cv2
            frame = self.get_frame()
            if frame is not None:
                cv2.imwrite(filepath, frame)
                logger.info(f"Screenshot saved to {filepath}")
                return True
            return False
        except Exception as e:
            logger.error(f"Failed to save screenshot: {e}")
            return False
