import json
import time
import numpy as np
from typing import Dict, Any, List
from collections import defaultdict
import logging
import os
from .utils import format_time

class StatisticsManager:
    """Manages gesture statistics and session data"""
    
    def __init__(self, config: dict):
        self.config = config['logging']
        self.start_time = time.time()
        
        # Statistics data
        self.gesture_counts = defaultdict(int)
        self.gesture_durations = defaultdict(list)
        self.session_data = {
            'start_time': self.start_time,
            'total_gestures': 0,
            'unique_gestures': set(),
            'fps_history': []
        }
        
        # Current gesture tracking
        self.current_gesture = None
        self.gesture_start_time = None
        
        self.logger = logging.getLogger(__name__)
        
    def update(self, gesture: str, fps: float) -> None:
        """Update statistics with new gesture and FPS data"""
        current_time = time.time()
        
        # Update FPS history
        self.session_data['fps_history'].append(fps)
        if len(self.session_data['fps_history']) > 100:
            self.session_data['fps_history'].pop(0)
        
        # Track gesture changes
        if gesture != self.current_gesture:
            # End previous gesture
            if self.current_gesture and self.gesture_start_time:
                duration = current_time - self.gesture_start_time
                self.gesture_durations[self.current_gesture].append(duration)
            
            # Start new gesture
            self.current_gesture = gesture
            self.gesture_start_time = current_time
            self.gesture_counts[gesture] += 1
            self.session_data['total_gestures'] += 1
            self.session_data['unique_gestures'].add(gesture)
    
    def get_session_stats(self) -> Dict[str, Any]:
        """Get comprehensive session statistics"""
        current_time = time.time()
        session_duration = current_time - self.start_time
        
        avg_fps = np.mean(self.session_data['fps_history']) if self.session_data['fps_history'] else 0
        
        stats = {
            'session_duration': session_duration,
            'session_duration_formatted': format_time(session_duration),
            'total_gestures': self.session_data['total_gestures'],
            'unique_gestures': len(self.session_data['unique_gestures']),
            'gesture_counts': dict(self.gesture_counts),
            'average_fps': round(avg_fps, 1),
            'gestures_per_minute': round(self.session_data['total_gestures'] / (session_duration / 60), 1)
        }
        
        # Add gesture duration statistics
        duration_stats = {}
        for gesture, durations in self.gesture_durations.items():
            if durations:
                duration_stats[gesture] = {
                    'avg_duration': round(np.mean(durations), 2),
                    'total_duration': round(sum(durations), 2),
                    'count': len(durations)
                }
        
        stats['gesture_durations'] = duration_stats
        
        return stats
    
    def get_top_gestures(self, n: int = 5) -> List[tuple]:
        """Get top N gestures by count"""
        sorted_gestures = sorted(self.gesture_counts.items(), key=lambda x: x[1], reverse=True)
        return sorted_gestures[:n]
    
    def save_statistics(self, filename: str = None) -> str:
        """Save statistics to JSON file"""
        if not self.config['save_statistics']:
            return ""
            
        if filename is None:
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"data/gesture_stats_{timestamp}.json"
        
        stats = self.get_session_stats()
        
        # Convert sets to lists for JSON serialization
        stats['unique_gestures_list'] = list(self.session_data['unique_gestures'])
        del stats['gesture_counts']  # Remove non-serializable data
        
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            with open(filename, 'w') as f:
                json.dump(stats, f, indent=2)
            
            self.logger.info(f"Statistics saved to {filename}")
            return filename
        except Exception as e:
            self.logger.error(f"Error saving statistics: {e}")
            return ""
    
    def reset(self):
        """Reset all statistics"""
        self.gesture_counts.clear()
        self.gesture_durations.clear()
        self.session_data = {
            'start_time': time.time(),
            'total_gestures': 0,
            'unique_gestures': set(),
            'fps_history': []
        }
        self.current_gesture = None
        self.gesture_start_time = None
        self.start_time = time.time()
        
        self.logger.info("Statistics reset")