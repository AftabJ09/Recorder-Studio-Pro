"""Camera Manager - Handle camera detection, connection, and preview"""

import logging
import threading
import cv2
import numpy as np
from typing import List, Dict, Optional
from dataclasses import dataclass

logger = logging.getLogger('RecorderStudio')

@dataclass
class CameraDevice:
    """Camera device information"""
    id: int
    name: str
    device_type: str  # 'webcam', 'usb', 'android', 'gopro'
    available: bool = True

class CameraManager:
    """Manage camera devices and preview"""
    
    def __init__(self):
        self.cameras: List[CameraDevice] = []
        self.current_camera: Optional[CameraDevice] = None
        self.preview_thread: Optional[threading.Thread] = None
        self.preview_running = False
        self.frame_buffer = None
        self.cap: Optional[cv2.VideoCapture] = None
        
    def detect_devices(self) -> List[CameraDevice]:
        """Detect available camera devices"""
        self.cameras = []
        
        # Detect webcams
        for i in range(10):  # Check first 10 camera indices
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                ret, frame = cap.read()
                if ret:
                    camera = CameraDevice(
                        id=i,
                        name=f"Webcam {i}",
                        device_type='webcam',
                        available=True
                    )
                    self.cameras.append(camera)
                    logger.info(f"Found camera: {camera.name}")
                cap.release()
        
        if not self.cameras:
            logger.warning("No cameras detected")
        else:
            logger.info(f"Detected {len(self.cameras)} camera(s)")
        
        return self.cameras
    
    def connect_device(self, camera_id: int) -> bool:
        """Connect to a camera device"""
        try:
            if self.cap:
                self.cap.release()
            
            self.cap = cv2.VideoCapture(camera_id)
            if not self.cap.isOpened():
                logger.error(f"Failed to open camera {camera_id}")
                return False
            
            # Find matching camera device
            self.current_camera = next(
                (c for c in self.cameras if c.id == camera_id),
                None
            )
            
            logger.info(f"Connected to camera {camera_id}")
            return True
        except Exception as e:
            logger.error(f"Error connecting to camera: {e}")
            return False
    
    def disconnect(self):
        """Disconnect from camera"""
        if self.cap:
            self.cap.release()
            self.current_camera = None
            logger.info("Camera disconnected")
    
    def start_preview(self):
        """Start camera preview in background thread"""
        if not self.cap or not self.current_camera:
            logger.error("No camera connected")
            return False
        
        self.preview_running = True
        self.preview_thread = threading.Thread(target=self._preview_loop, daemon=True)
        self.preview_thread.start()
        logger.info("Camera preview started")
        return True
    
    def stop_preview(self):
        """Stop camera preview"""
        self.preview_running = False
        if self.preview_thread:
            self.preview_thread.join(timeout=2)
        logger.info("Camera preview stopped")
    
    def _preview_loop(self):
        """Preview loop running in background thread"""
        while self.preview_running and self.cap:
            try:
                ret, frame = self.cap.read()
                if ret:
                    self.frame_buffer = frame
                else:
                    break
            except Exception as e:
                logger.error(f"Preview error: {e}")
                break
    
    def get_frame(self) -> Optional[np.ndarray]:
        """Get current camera frame"""
        return self.frame_buffer
    
    def set_resolution(self, width: int, height: int) -> bool:
        """Set camera resolution"""
        if not self.cap:
            return False
        
        try:
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
            logger.info(f"Camera resolution set to {width}x{height}")
            return True
        except Exception as e:
            logger.error(f"Failed to set resolution: {e}")
            return False
    
    def set_fps(self, fps: int) -> bool:
        """Set camera FPS"""
        if not self.cap:
            return False
        
        try:
            self.cap.set(cv2.CAP_PROP_FPS, fps)
            logger.info(f"Camera FPS set to {fps}")
            return True
        except Exception as e:
            logger.error(f"Failed to set FPS: {e}")
            return False
