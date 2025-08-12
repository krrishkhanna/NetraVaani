# NetraVaani - Usage Instructions

## Quick Start

NetraVaani is now set up and ready to use. Here's how to get started:

### 1. Run the Demo
```bash
# Standard demo
python3 demo.py

# Debug mode (more detailed logging)
python3 demo.py --debug

# With custom configuration
python3 demo.py --config custom.json
```

### 2. Demo Controls
- **Q** - Quit the application
- **S** - Save current statistics
- **R** - Reset statistics
- **D** - Toggle debug mode

### 3. Supported Gestures
The system recognizes these hand gestures in real-time:

| Gesture | Description | Finger Pattern |
|---------|-------------|----------------|
| **Fist** | Closed hand | [0, 0, 0, 0, 0] |
| **Point** | Index finger only | [0, 1, 0, 0, 0] |
| **Peace** | Index + Middle | [0, 1, 1, 0, 0] |
| **Three** | Index + Middle + Ring | [0, 1, 1, 1, 0] |
| **Four** | All fingers except thumb | [0, 1, 1, 1, 1] |
| **Stop** | All fingers extended | [1, 1, 1, 1, 1] |
| **Thumbs Up** | Thumb only | [1, 0, 0, 0, 0] |
| **Rock On** | Thumb + Index + Pinky | [1, 1, 0, 0, 1] |

### 4. System Requirements
- Python 3.10+
- OpenCV 4.8+
- MediaPipe 0.10+
- NumPy 1.24+
- Webcam access

### 5. Features
- **Real-time Processing**: 30+ FPS hand tracking
- **Advanced Recognition**: 8+ gesture patterns
- **Gesture Smoothing**: Reduces recognition noise
- **Statistics Tracking**: Session analytics and logging
- **Modular Design**: Easy to extend and customize

### 6. Configuration
The system uses `config.json` for settings:
- Camera resolution and FPS
- MediaPipe detection confidence
- Gesture recognition parameters
- Display options

### 7. Troubleshooting

#### Camera Issues
- Ensure your webcam is not being used by another application
- Check camera permissions in System Preferences
- Try different camera device IDs in config.json

#### Performance Issues
- Lower camera resolution in config.json
- Reduce MediaPipe confidence thresholds
- Close other applications using the camera

#### Import Errors
- Ensure all dependencies are installed: `pip3 install -r requirements.txt`
- Check Python version compatibility

### 8. Advanced Usage

#### Custom Gestures
Add new gestures in `src/gesture_recognizer.py`:
```python
self.gesture_patterns['custom_gesture'] = [1, 0, 1, 0, 1]
```

#### Custom Configuration
Create `custom.json` with your settings:
```json
{
    "camera": {
        "device_id": 1,
        "width": 640,
        "height": 480,
        "fps": 60
    }
}
```

#### Logging and Statistics
- Session logs: `data/session_logs/`
- Gesture statistics: `data/gesture_stats_*.json`
- Debug logs: Check console output with `--debug` flag

## What You'll See

When you run the demo:
1. **Camera window** opens showing your webcam feed
2. **Hand landmarks** are drawn on detected hands
3. **Current gesture** is displayed prominently
4. **Real-time statistics** show session information
5. **FPS counter** displays performance metrics

## Technical Details

- **Hand Tracking**: MediaPipe Hands API
- **Gesture Recognition**: Custom finger state analysis
- **Smoothing**: Temporal filtering for stability
- **Statistics**: Real-time session analytics
- **Design**: Modular and extensible

## Project Structure

```
NetraVaani/
├── demo.py                 # Main demo application
├── config.json            # Configuration file
├── requirements.txt       # Python dependencies
├── src/                   # Source code
│   ├── hand_tracker.py   # Hand detection & tracking
│   ├── gesture_recognizer.py # Gesture recognition
│   ├── statistics_manager.py # Statistics & logging
│   └── utils.py          # Utility functions
├── data/                  # Data storage
│   ├── session_logs/     # Session logs
│   └── gesture_stats.json # Statistics
└── assets/               # Assets & screenshots
    └── demo_screenshots/ # Demo images
```

## Ready to Go!

Your NetraVaani system is configured and ready to use. Simply run `python3 demo.py` and start making hand gestures in front of your camera.

For questions or issues, check the debug output with the `--debug` flag or review the session logs in the `data/` directory. 