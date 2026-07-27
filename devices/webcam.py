"""Webcam device handler"""

import logging
import cv2

logger = logging.getLogger('RecorderStudio')

class WebcamDevice:
    """Webcam device wrapper"""
    
    def __init__(self, device_id: int = 0):
        self.device_id = device_id
        self.cap = None
    
    def open(self) -> bool:
        """Open webcam"""
        try:
            self.cap = cv2.VideoCapture(self.device_id)
            return self.cap.isOpened()
        except Exception as e:
            logger.error(f"Failed to open webcam {self.device_id}: {e}")
            return False
    
    def close(self):
        """Close webcam"""
        if self.cap:
            self.cap.release()
    
    def get_frame(self):
        """Get frame from webcam"""
        if self.cap and self.cap.isOpened():
            ret, frame = self.cap.read()
            return frame if ret else None
        return None
