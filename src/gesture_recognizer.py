import numpy as np
import math
from typing import List, Dict, Optional
from collections import deque
import logging
from .utils import calculate_distance, calculate_angle

class GestureRecognizer:
    """Gesture recognition with multiple patterns and smoothing"""
    
    def __init__(self, config: dict):
        self.config = config['gesture_recognition']
        self.smoothing_window = self.config['smoothing_window']
        
        # Gesture history for smoothing
        self.gesture_history = deque(maxlen=self.smoothing_window)
        
        # Gesture patterns
        self.gesture_patterns = {
            'fist': [0, 0, 0, 0, 0],
            'point': [0, 1, 0, 0, 0],
            'peace': [0, 1, 1, 0, 0],
            'three': [0, 1, 1, 1, 0],
            'four': [0, 1, 1, 1, 1],
            'stop': [1, 1, 1, 1, 1],
            'thumbs_up': [1, 0, 0, 0, 0],
            'rock_on': [1, 1, 0, 0, 1]
        }
        
        self.logger = logging.getLogger(__name__)
        
    def recognize(self, landmarks) -> str:
        """Main gesture recognition function"""
        if not landmarks:
            return "No Hand"
            
        # Convert NormalizedLandmarkList to list for easier access
        landmarks_list = list(landmarks.landmark)
            
        # Get finger positions
        finger_states = self._get_finger_states(landmarks_list)
        
        # Match against known patterns
        gesture = self._match_gesture_pattern(finger_states)
        
        # Apply smoothing
        smoothed_gesture = self._smooth_gesture(gesture)
        
        return smoothed_gesture
    
    def _get_finger_states(self, landmarks) -> List[int]:
        """Determine which fingers are extended (1) or folded (0)"""
        finger_states = []
        
        # Thumb (special case - compare x coordinates)
        thumb_state = self._get_thumb_state(landmarks)
        finger_states.append(thumb_state)
        
        # Other fingers (compare y coordinates)
        finger_tips = [8, 12, 16, 20]  # Index, Middle, Ring, Pinky tips
        finger_pips = [6, 10, 14, 18]  # Corresponding PIP joints
        
        for tip_idx, pip_idx in zip(finger_tips, finger_pips):
            if landmarks[tip_idx].y < landmarks[pip_idx].y:
                finger_states.append(1)  # Extended
            else:
                finger_states.append(0)  # Folded
                
        return finger_states
    
    def _get_thumb_state(self, landmarks) -> int:
        """Determine thumb state (extended or folded)"""
        thumb_tip = landmarks[4]
        thumb_ip = landmarks[3]
        thumb_mcp = landmarks[2]
        
        # Calculate distances
        tip_to_ip = calculate_distance(thumb_tip, thumb_ip)
        ip_to_mcp = calculate_distance(thumb_ip, thumb_mcp)
        
        # If thumb tip is far from palm, it's extended
        if tip_to_ip > ip_to_mcp * 0.8:
            return 1
        return 0
    
    def _match_gesture_pattern(self, finger_states: List[int]) -> str:
        """Match finger states against known gesture patterns"""
        for gesture_name, pattern in self.gesture_patterns.items():
            if finger_states == pattern:
                return gesture_name
        
        # If no exact match, return finger count
        finger_count = sum(finger_states)
        return f"{finger_count}_fingers"
    
    def _smooth_gesture(self, current_gesture: str) -> str:
        """Apply temporal smoothing to reduce noise"""
        self.gesture_history.append(current_gesture)
        
        if len(self.gesture_history) < 3:
            return current_gesture
        
        # Count occurrences in recent history
        gesture_counts = {}
        for gesture in list(self.gesture_history)[-3:]:
            gesture_counts[gesture] = gesture_counts.get(gesture, 0) + 1
        
        # Return most common gesture
        return max(gesture_counts, key=gesture_counts.get)
    
    def get_advanced_features(self, landmarks) -> Dict[str, float]:
        """Extract advanced features for complex gestures"""
        features = {}
        
        # Convert NormalizedLandmarkList to list for easier access
        landmarks_list = list(landmarks.landmark)
        
        # Hand openness (average distance from palm center)
        palm_center = landmarks_list[9]  # Middle finger MCP
        distances = []
        for tip_idx in [4, 8, 12, 16, 20]:
            dist = calculate_distance(palm_center, landmarks_list[tip_idx])
            distances.append(dist)
        
        features['hand_openness'] = np.mean(distances)
        features['hand_spread'] = np.std(distances)
        
        # Finger angles
        features['index_angle'] = calculate_angle(landmarks_list[6], landmarks_list[7], landmarks_list[8])
        features['middle_angle'] = calculate_angle(landmarks_list[10], landmarks_list[11], landmarks_list[12])
        
        # Hand orientation
        wrist = landmarks_list[0]
        middle_mcp = landmarks_list[9]
        features['hand_tilt'] = math.atan2(middle_mcp.y - wrist.y, middle_mcp.x - wrist.x)
        
        return features
    
    def reset_history(self):
        """Reset gesture history"""
        self.gesture_history.clear()
        self.logger.info("Gesture history reset")