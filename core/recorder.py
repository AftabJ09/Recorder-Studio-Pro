"""Recorder - Main recording engine using FFmpeg"""

import logging
import subprocess
import threading
import queue
import numpy as np
from typing import Optional
from pathlib import Path
import platform

logger = logging.getLogger('RecorderStudio')

class Recorder:
    """Main recording engine with FFmpeg backend"""
    
    def __init__(self, output_path: str, width: int = 1920, height: int = 1080,
                 fps: int = 30, audio_enabled: bool = True):
        self.output_path = output_path
        self.width = width
        self.height = height
        self.fps = fps
        self.audio_enabled = audio_enabled
        
        self.recording = False
        self.paused = False
        self.process: Optional[subprocess.Popen] = None
        self.frame_queue = queue.Queue(maxsize=30)
        self.audio_queue = queue.Queue()
        
    def start_recording(self) -> bool:
        """Start recording to file"""
        try:
            # Build FFmpeg command
            cmd = self._build_ffmpeg_command()
            
            # Start FFmpeg process
            self.process = subprocess.Popen(
                cmd,
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                bufsize=0
            )
            
            self.recording = True
            self.paused = False
            logger.info(f"Recording started to {self.output_path}")
            return True
        except Exception as e:
            logger.error(f"Failed to start recording: {e}")
            return False
    
    def stop_recording(self) -> bool:
        """Stop recording"""
        try:
            if self.process and self.recording:
                self.process.stdin.close()
                self.process.wait(timeout=5)
                self.recording = False
                self.paused = False
                logger.info("Recording stopped")
                return True
            return False
        except Exception as e:
            logger.error(f"Error stopping recording: {e}")
            return False
    
    def pause_recording(self) -> bool:
        """Pause recording (implementation depends on codec support)"""
        if self.recording:
            self.paused = True
            logger.info("Recording paused")
            return True
        return False
    
    def resume_recording(self) -> bool:
        """Resume recording"""
        if self.recording and self.paused:
            self.paused = False
            logger.info("Recording resumed")
            return True
        return False
    
    def add_frame(self, frame: np.ndarray) -> bool:
        """Add frame to recording queue"""
        if self.recording and not self.paused and self.process:
            try:
                self.frame_queue.put(frame, timeout=0.1)
                return True
            except queue.Full:
                logger.warning("Frame queue full, dropping frame")
                return False
        return False
    
    def add_audio(self, audio_data: np.ndarray) -> bool:
        """Add audio data to recording queue"""
        if self.audio_enabled and self.recording:
            try:
                self.audio_queue.put(audio_data, timeout=0.1)
                return True
            except queue.Full:
                return False
        return False
    
    def _build_ffmpeg_command(self) -> list:
        """Build FFmpeg command for recording"""
        cmd = [
            'ffmpeg',
            '-y',  # Overwrite output file
            '-f', 'rawvideo',
            '-vcodec', 'rawvideo',
            '-s', f'{self.width}x{self.height}',
            '-pix_fmt', 'bgr24',
            '-r', str(self.fps),
            '-i', '-',  # Read from stdin
        ]
        
        if self.audio_enabled:
            cmd.extend([
                '-f', 's16le',
                '-ac', '2',
                '-ar', '48000',
                '-i', '-',  # Audio from stdin
            ])
        
        cmd.extend([
            '-c:v', 'libx264',
            '-preset', 'veryfast',
            '-crf', '18',
        ])
        
        if self.audio_enabled:
            cmd.extend([
                '-c:a', 'aac',
                '-b:a', '128k',
            ])
        
        cmd.extend([
            '-pix_fmt', 'yuv420p',
            str(self.output_path)
        ])
        
        return cmd
    
    def write_frames(self) -> None:
        """Write frames from queue to FFmpeg stdin (run in separate thread)"""
        try:
            while self.recording and self.process:
                try:
                    frame = self.frame_queue.get(timeout=1)
                    self.process.stdin.write(frame.tobytes())
                except queue.Empty:
                    if not self.recording:
                        break
        except Exception as e:
            logger.error(f"Error writing frames: {e}")
    
    def take_screenshot(self, filepath: str, frame: np.ndarray) -> bool:
        """Take screenshot from current frame"""
        try:
            import cv2
            cv2.imwrite(filepath, frame)
            logger.info(f"Screenshot saved to {filepath}")
            return True
        except Exception as e:
            logger.error(f"Failed to take screenshot: {e}")
            return False
