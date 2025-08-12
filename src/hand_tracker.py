import cv2
import mediapipe as mp
import numpy as np
from typing import List, Optional, Tuple
import logging

class HandTracker:
    """Handles hand detection and landmark tracking using MediaPipe"""
    
    def __init__(self, config: dict):
        self.config = config['mediapipe']
        self.display_config = config['display']
        
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils
        self.mp_draw_styles = mp.solutions.drawing_styles
        
        # Updated MediaPipe Hands initialization without static_image_mode
        self.hands = self.mp_hands.Hands(
            max_num_hands=self.config['max_hands'],
            min_detection_confidence=self.config['detection_confidence'],
            min_tracking_confidence=self.config['tracking_confidence']
        )
        
        self.logger = logging.getLogger(__name__)
        
    def process_frame(self, frame: np.ndarray) -> Tuple[np.ndarray, Optional[List]]:
        """Process frame and detect hands"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        rgb_frame.flags.writeable = False
        
        results = self.hands.process(rgb_frame)
        
        frame.flags.writeable = True
        
        hand_landmarks = None
        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks
            
            if self.display_config['show_landmarks']:
                self._draw_landmarks(frame, hand_landmarks)
                
        return frame, hand_landmarks
    
    def _draw_landmarks(self, frame: np.ndarray, hand_landmarks: List) -> None:
        """Draw hand landmarks on frame"""
        for hand_landmark in hand_landmarks:
            # Draw landmarks
            self.mp_draw.draw_landmarks(
                frame, 
                hand_landmark, 
                self.mp_hands.HAND_CONNECTIONS,
                self.mp_draw_styles.get_default_hand_landmarks_style(),
                self.mp_draw_styles.get_default_hand_connections_style()
            )
    
    def get_landmark_positions(self, hand_landmarks, frame_shape: Tuple[int, int]) -> np.ndarray:
        """Convert normalized landmarks to pixel coordinates"""
        h, w = frame_shape[:2]
        landmarks = []
        
        for landmark in hand_landmarks.landmark:
            x = int(landmark.x * w)
            y = int(landmark.y * h)
            landmarks.append([x, y])
            
        return np.array(landmarks)
    
    def cleanup(self):
        """Clean up resources"""
        self.hands.close()