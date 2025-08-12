#!/usr/bin/env python3
"""
NetraVaani - Hand Gesture Recognition System
Computer vision with machine learning

Usage:
    python demo.py                    # Standard demo
    python demo.py --debug           # Debug mode
    python demo.py --save-stats      # Auto-save statistics
    python demo.py --config custom.json  # Custom config
"""

import cv2
import time
import argparse
import sys
import os
import numpy as np

# Add src to path
sys.path.append('src')

from src.hand_tracker import HandTracker
from src.gesture_recognizer import GestureRecognizer
from src.statistics_manager import StatisticsManager
from src.utils import load_config, setup_logging, ensure_directories

class GestureRecognitionSystem:
    """Main system orchestrator"""
    
    def __init__(self, config_path: str = "config.json", debug: bool = False):
        # Setup
        ensure_directories()
        setup_logging(debug)
        
        self.config = load_config(config_path)
        self.debug = debug
        
        # Initialize components
        self.hand_tracker = HandTracker(self.config)
        self.gesture_recognizer = GestureRecognizer(self.config)
        self.statistics_manager = StatisticsManager(self.config)
        
        # Display settings
        self.display_config = self.config['display']
        self.font = cv2.FONT_HERSHEY_SIMPLEX
        self.font_scale = self.display_config['font_scale']
        
        # FPS tracking
        self.fps_counter = 0
        self.fps_start_time = time.time()
        self.current_fps = 0
        
        print(self._get_startup_message())
    
    def run(self):
        """Main execution loop"""
        # Initialize camera
        cap = cv2.VideoCapture(self.config['camera']['device_id'])
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.config['camera']['width'])
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.config['camera']['height'])
        cap.set(cv2.CAP_PROP_FPS, self.config['camera']['fps'])
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        print("System running! Press 'q' to quit, 's' to save stats, 'r' to reset")
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("Error: Could not read frame")
                    break
                
                # Flip frame for mirror effect
                frame = cv2.flip(frame, 1)
                
                # Process frame
                frame, hand_landmarks = self.hand_tracker.process_frame(frame)
                
                # Recognize gestures
                current_gesture = "No Hand"
                if hand_landmarks and len(hand_landmarks) > 0:
                    # hand_landmarks is a list of NormalizedLandmarkList objects
                    # Access the first hand's landmarks
                    current_gesture = self.gesture_recognizer.recognize(hand_landmarks[0])
                
                # Update statistics
                self._update_fps()
                self.statistics_manager.update(current_gesture, self.current_fps)
                
                # Draw interface
                self._draw_interface(frame, current_gesture)
                
                # Display frame
                cv2.imshow('NetraVaani Hand Gesture Recognition Demo', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    filename = self.statistics_manager.save_statistics()
                    if filename:
                        print(f"Statistics saved to {filename}")
                elif key == ord('r'):
                    self.statistics_manager.reset()
                    self.gesture_recognizer.reset_history()
                    print("Statistics reset")
                elif key == ord('d'):
                    self.debug = not self.debug
                    print(f"Debug mode: {'ON' if self.debug else 'OFF'}")
                    
        except KeyboardInterrupt:
            print("\nShutting down...")
        finally:
            self._cleanup(cap)
    
    def _update_fps(self):
        """Update FPS counter"""
        self.fps_counter += 1
        if time.time() - self.fps_start_time >= 1.0:
            self.current_fps = self.fps_counter
            self.fps_counter = 0
            self.fps_start_time = time.time()
    
    def _draw_interface(self, frame, gesture):
        """Draw user interface elements"""
        h, w = frame.shape[:2]
        
        # Title
        cv2.putText(frame, "NetraVaani Gesture Recognition Demo", 
                   (10, 30), self.font, 0.8, (255, 255, 0), 2)
        
        # Current gesture (large, prominent)
        cv2.putText(frame, f"Gesture: {gesture}", 
                   (10, 80), self.font, 1.2, (0, 255, 0), 3)
        
        # FPS
        if self.display_config['show_fps']:
            cv2.putText(frame, f"FPS: {self.current_fps}", 
                       (w-120, 30), self.font, 0.6, (255, 255, 255), 2)
        
        # Statistics
        if self.display_config['show_statistics']:
            self._draw_statistics(frame)
        
        # Controls help
        self._draw_controls_help(frame)
    
    def _draw_statistics(self, frame):
        """Draw statistics panel"""
        stats = self.statistics_manager.get_session_stats()
        y_pos = 120
        
        # Session info
        cv2.putText(frame, f"Session: {stats['session_duration_formatted']}", 
                   (10, y_pos), self.font, 0.6, (200, 200, 200), 2)
        y_pos += 25
        
        cv2.putText(frame, f"Total Gestures: {stats['total_gestures']}", 
                   (10, y_pos), self.font, 0.6, (200, 200, 200), 2)
        y_pos += 25
        
        cv2.putText(frame, f"Unique: {stats['unique_gestures']}", 
                   (10, y_pos), self.font, 0.6, (200, 200, 200), 2)
        y_pos += 35
        
        # Top gestures
        cv2.putText(frame, "Top Gestures:", 
                   (10, y_pos), self.font, 0.6, (255, 255, 255), 2)
        y_pos += 20
        
        top_gestures = self.statistics_manager.get_top_gestures(5)
        for gesture, count in top_gestures:
            cv2.putText(frame, f"{gesture}: {count}", 
                       (10, y_pos), self.font, 0.5, (180, 180, 180), 1)
            y_pos += 18
    
    def _draw_controls_help(self, frame):
        """Draw controls help"""
        h, w = frame.shape[:2]
        help_text = ["Controls:", "Q - Quit", "S - Save Stats", "R - Reset", "D - Debug"]
        
        for i, text in enumerate(help_text):
            color = (255, 255, 255) if i == 0 else (200, 200, 200)
            thickness = 2 if i == 0 else 1
            cv2.putText(frame, text, (w-150, h-100+i*20), 
                       self.font, 0.5, color, thickness)
    
    def _cleanup(self, cap):
        """Clean up resources"""
        cap.release()
        cv2.destroyAllWindows()
        self.hand_tracker.cleanup()
        
        # Final statistics
        final_stats = self.statistics_manager.get_session_stats()
        print(f"\nSession Summary:")
        print(f"Duration: {final_stats['session_duration_formatted']}")
        print(f"Total Gestures: {final_stats['total_gestures']}")
        print(f"Average FPS: {final_stats['average_fps']}")
        
        # Auto-save if enabled
        if self.config['logging']['save_statistics']:
            filename = self.statistics_manager.save_statistics()
            if filename:
                print(f"Final statistics saved to: {filename}")
    
    def _get_startup_message(self):
        """Get formatted startup message"""
        return f"""
{'='*60}
NETRAVAANI HAND GESTURE RECOGNITION SYSTEM
Computer Vision & Machine Learning Demo
{'='*60}

Configuration:
- Camera: {self.config['camera']['width']}x{self.config['camera']['height']} @ {self.config['camera']['fps']} FPS
- Detection Confidence: {self.config['mediapipe']['detection_confidence']}
- Max Hands: {self.config['mediapipe']['max_hands']}
- Gesture Smoothing: {self.config['gesture_recognition']['smoothing_window']} frames

Supported Gestures:
- Fist           - Point (Index)    - Peace (Victory)
- Three Fingers  - Four Fingers     - Stop/High Five  
- Thumbs Up      - Rock On          - Custom Patterns

        Technical Features:
- Processing (30+ FPS)
- MediaPipe hand tracking
- Gesture classification
- Temporal smoothing algorithms
- Statistical analysis
- Modular design
{'='*60}
        """

def main():
    parser = argparse.ArgumentParser(
        description='NetraVaani Hand Gesture Recognition Demo',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
    python demo.py                      # Standard demo
    python demo.py --debug             # Enable debug logging
    python demo.py --config custom.json # Use custom configuration
        """
    )
    
    parser.add_argument('--config', default='config.json',
                       help='Configuration file path (default: config.json)')
    parser.add_argument('--debug', action='store_true',
                       help='Enable debug mode')
    parser.add_argument('--version', action='version', version='NetraVaani v1.0.0')
    
    args = parser.parse_args()
    
    try:
        system = GestureRecognitionSystem(args.config, args.debug)
        system.run()
    except Exception as e:
        print(f"Error: {e}")
        if args.debug:
            import traceback
            traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

