import json
import time
import logging
import os
from typing import Dict, Any, Tuple
import numpy as np

def load_config(config_path: str = "config.json") -> Dict[str, Any]:
    """Load configuration from JSON file"""
    try:
        with open(config_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        logging.warning(f"Config file {config_path} not found. Using defaults.")
        return get_default_config()

def get_default_config() -> Dict[str, Any]:
    """Get default configuration"""
    return {
        "camera": {"device_id": 0, "width": 1280, "height": 720, "fps": 30},
        "mediapipe": {"detection_confidence": 0.7, "tracking_confidence": 0.5, "max_hands": 2},
        "gesture_recognition": {"smoothing_window": 5, "confidence_threshold": 0.8, "gesture_hold_time": 0.5},
        "display": {"show_landmarks": True, "show_statistics": True, "show_fps": True, "font_scale": 1.0},
        "logging": {"save_statistics": True, "session_logs": True, "debug_mode": False}
    }

def setup_logging(debug: bool = False) -> None:
    """Setup logging configuration"""
    level = logging.DEBUG if debug else logging.INFO
    logging.basicConfig(
        level=level,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('data/session_logs/gesture_demo.log'),
            logging.StreamHandler()
        ]
    )

def ensure_directories() -> None:
    """Ensure required directories exist"""
    dirs = ['data', 'data/session_logs', 'assets/demo_screenshots']
    for dir_path in dirs:
        os.makedirs(dir_path, exist_ok=True)

def calculate_distance(p1, p2) -> float:
    """Calculate Euclidean distance between two points"""
    return np.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def calculate_angle(p1, p2, p3) -> float:
    """Calculate angle between three points"""
    v1 = np.array([p1.x - p2.x, p1.y - p2.y])
    v2 = np.array([p3.x - p2.x, p3.y - p2.y])
    
    cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
    return np.arccos(np.clip(cos_angle, -1.0, 1.0))

def format_time(seconds: float) -> str:
    """Format time in readable format"""
    if seconds < 60:
        return f"{seconds:.1f}s"
    elif seconds < 3600:
        minutes = int(seconds // 60)
        secs = seconds % 60
        return f"{minutes}m {secs:.1f}s"
    else:
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = seconds % 60
        return f"{hours}h {minutes}m {secs:.1f}s"