"""Audio Manager - Handle microphone and system audio capture"""

import logging
import threading
import numpy as np
import sounddevice as sd
from typing import Optional, List, Callable
from dataclasses import dataclass
from collections import deque

logger = logging.getLogger('RecorderStudio')

@dataclass
class AudioDevice:
    """Audio device information"""
    id: int
    name: str
    channels: int
    sample_rate: int
    device_type: str  # 'microphone', 'speaker', 'loopback'

class AudioManager:
    """Manage audio recording from microphone and system audio"""
    
    def __init__(self, sample_rate: int = 48000, channels: int = 2):
        self.sample_rate = sample_rate
        self.channels = channels
        self.devices: List[AudioDevice] = []
        self.current_device: Optional[AudioDevice] = None
        self.recording = False
        self.stream: Optional[sd.InputStream] = None
        self.audio_buffer = deque(maxlen=sample_rate * 10)  # 10 second buffer
        self.level_meter = {'level': 0.0, 'peak': 0.0}
        
    def detect_devices(self) -> List[AudioDevice]:
        """Detect available audio devices"""
        self.devices = []
        
        try:
            device_list = sd.query_devices()
            for i, device in enumerate(device_list):
                if device['max_input_channels'] > 0:
                    device_type = 'microphone'
                    if 'stereo' in device['name'].lower():
                        device_type = 'stereo'
                    elif 'loopback' in device['name'].lower():
                        device_type = 'loopback'
                    
                    audio_device = AudioDevice(
                        id=i,
                        name=device['name'],
                        channels=device['max_input_channels'],
                        sample_rate=int(device['default_samplerate']),
                        device_type=device_type
                    )
                    self.devices.append(audio_device)
                    logger.info(f"Found audio device: {audio_device.name}")
        except Exception as e:
            logger.error(f"Failed to detect audio devices: {e}")
        
        if self.devices:
            self.current_device = self.devices[0]
            logger.info(f"Detected {len(self.devices)} audio device(s)")
        else:
            logger.warning("No audio devices detected")
        
        return self.devices
    
    def select_device(self, device_id: int) -> bool:
        """Select audio device"""
        device = next((d for d in self.devices if d.id == device_id), None)
        if device:
            self.current_device = device
            logger.info(f"Selected audio device: {device.name}")
            return True
        logger.error(f"Audio device {device_id} not found")
        return False
    
    def start_recording(self) -> bool:
        """Start audio recording"""
        if not self.current_device:
            logger.error("No audio device selected")
            return False
        
        try:
            self.recording = True
            self.stream = sd.InputStream(
                device=self.current_device.id,
                samplerate=self.sample_rate,
                channels=self.channels,
                callback=self._audio_callback,
                blocksize=2048
            )
            self.stream.start()
            logger.info(f"Audio recording started: {self.current_device.name}")
            return True
        except Exception as e:
            logger.error(f"Failed to start audio recording: {e}")
            return False
    
    def stop_recording(self):
        """Stop audio recording"""
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None
        self.recording = False
        logger.info("Audio recording stopped")
    
    def _audio_callback(self, indata, frames, time, status):
        """Audio stream callback"""
        if status:
            logger.warning(f"Audio status: {status}")
        
        # Store audio data
        self.audio_buffer.extend(indata[:, 0].copy())
        
        # Update level meter
        rms = np.sqrt(np.mean(indata ** 2))
        self.level_meter['level'] = float(rms)
        self.level_meter['peak'] = max(self.level_meter['peak'], float(np.max(np.abs(indata))))
    
    def get_level(self) -> dict:
        """Get current audio level"""
        return self.level_meter.copy()
    
    def reset_peak(self):
        """Reset peak level"""
        self.level_meter['peak'] = 0.0
    
    def get_audio_data(self) -> Optional[np.ndarray]:
        """Get buffered audio data"""
        if self.audio_buffer:
            return np.array(list(self.audio_buffer))
        return None
    
    def clear_buffer(self):
        """Clear audio buffer"""
        self.audio_buffer.clear()
