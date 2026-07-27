"""Overlay - Handle camera overlay rendering on video"""

import logging
import cv2
import numpy as np
from typing import Optional, Tuple
from dataclasses import dataclass

logger = logging.getLogger('RecorderStudio')

@dataclass
class OverlayPosition:
    """Overlay position configuration"""
    x: int
    y: int
    width: int
    height: int

class Overlay:
    """Render camera overlay on video"""
    
    def __init__(self):
        self.enabled = True
        self.position = OverlayPosition(x=20, y=20, width=320, height=240)
        self.border_color = (0, 255, 0)
        self.border_width = 2
        self.opacity = 1.0
        
    def apply(self, background: np.ndarray, overlay: np.ndarray) -> np.ndarray:
        """Apply camera overlay to background frame"""
        if not self.enabled or overlay is None or background is None:
            return background
        
        try:
            result = background.copy()
            
            # Resize overlay to position size
            overlay_resized = cv2.resize(
                overlay,
                (self.position.width, self.position.height)
            )
            
            # Extract region
            y1 = self.position.y
            y2 = self.position.y + self.position.height
            x1 = self.position.x
            x2 = self.position.x + self.position.width
            
            # Bounds check
            if y2 > background.shape[0]:
                y2 = background.shape[0]
                overlay_resized = overlay_resized[:y2-y1]
            if x2 > background.shape[1]:
                x2 = background.shape[1]
                overlay_resized = overlay_resized[:, :x2-x1]
            
            # Blend overlay
            result[y1:y2, x1:x2] = cv2.addWeighted(
                overlay_resized,
                self.opacity,
                result[y1:y2, x1:x2],
                1 - self.opacity,
                0
            )
            
            # Draw border
            cv2.rectangle(
                result,
                (x1, y1),
                (x2, y2),
                self.border_color,
                self.border_width
            )
            
            return result
        except Exception as e:
            logger.error(f"Failed to apply overlay: {e}")
            return background
    
    def update_position(self, x: int, y: int) -> None:
        """Update overlay position"""
        self.position.x = x
        self.position.y = y
        logger.debug(f"Overlay position updated to ({x}, {y})")
    
    def resize(self, width: int, height: int) -> None:
        """Resize overlay"""
        self.position.width = width
        self.position.height = height
        logger.debug(f"Overlay size updated to {width}x{height}")
    
    def set_opacity(self, opacity: float) -> None:
        """Set overlay opacity (0.0 to 1.0)"""
        self.opacity = max(0.0, min(1.0, opacity))
    
    def toggle(self) -> None:
        """Toggle overlay visibility"""
        self.enabled = not self.enabled
        logger.info(f"Overlay {'enabled' if self.enabled else 'disabled'}")
