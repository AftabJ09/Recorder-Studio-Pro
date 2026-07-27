"""Camera manager tests"""

import pytest
from core.camera_manager import CameraManager

def test_detect_cameras():
    """Test camera detection"""
    manager = CameraManager()
    cameras = manager.detect_devices()
    assert isinstance(cameras, list)

def test_camera_connection():
    """Test camera connection"""
    manager = CameraManager()
    cameras = manager.detect_devices()
    if cameras:
        assert manager.connect_device(cameras[0].id)
