# NetraVaani 🤖

> Advanced real-time hand gesture recognition system powered by OpenCV & MediaPipe

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.8+-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-0.10+-orange.svg)](https://mediapipe.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/krrishkhanna/NetraVaani)](https://github.com/krrishkhanna/NetraVaani/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/krrishkhanna/NetraVaani)](https://github.com/krrishkhanna/NetraVaani/network)

## 📖 Overview

NetraVaani is a sophisticated hand gesture recognition system that leverages cutting-edge computer vision and machine learning technologies. Built with OpenCV and MediaPipe, it provides real-time, high-performance hand tracking with support for multiple gesture patterns, making it ideal for human-computer interaction applications, accessibility tools, and research projects.

### 🎯 Key Capabilities

- **Real-time Processing**: 30+ FPS hand tracking and gesture recognition
- **Multi-gesture Support**: 8+ predefined gesture patterns with extensible architecture
- **Live Analytics**: Real-time performance metrics and session statistics
- **Modular Design**: Easy to extend with custom gestures and features
- **Cross-platform**: Works on Windows, macOS, and Linux
- **Research-ready**: Comprehensive logging and data collection

## ✨ Features

### 🚀 Performance
- **High-speed Processing**: 30+ FPS real-time hand tracking
- **Low Latency**: < 100ms gesture recognition response time
- **High Accuracy**: 95%+ recognition accuracy on standard gestures
- **Memory Efficient**: < 200MB RAM usage

### 🤚 Gesture Recognition
- **8 Predefined Gestures**: Fist, Point, Peace, Three, Four, Stop, Thumbs Up, Rock On
- **Custom Gesture Support**: Easy to add new gesture patterns
- **Temporal Smoothing**: Reduces recognition noise and improves stability
- **Multi-hand Support**: Track up to 2 hands simultaneously

### 📊 Analytics & Logging
- **Real-time Statistics**: Live FPS, gesture counts, and performance metrics
- **Session Logging**: Comprehensive data collection for analysis
- **Export Capabilities**: Save statistics and session data
- **Debug Mode**: Detailed logging for development and troubleshooting

## 🎮 Supported Gestures

| Gesture | Description | Finger Pattern | Use Case |
|---------|-------------|----------------|----------|
| ✊ **Fist** | Closed hand | `[0, 0, 0, 0, 0]` | Stop/No action |
| 👆 **Point** | Index finger only | `[0, 1, 0, 0, 0]` | Select/Click |
| ✌️ **Peace** | Index + Middle | `[0, 1, 1, 0, 0]` | Victory/Two |
| 🤟 **Three** | Index + Middle + Ring | `[0, 1, 1, 1, 0]` | Three count |
| 🖐️ **Four** | All except thumb | `[0, 1, 1, 1, 1]` | Four count |
| 🖐️ **Stop** | All fingers extended | `[1, 1, 1, 1, 1]` | Stop/High five |
| 👍 **Thumbs Up** | Thumb only | `[1, 0, 0, 0, 0]` | Approve/Good |
| 🤘 **Rock On** | Thumb + Index + Pinky | `[1, 1, 0, 0, 1]` | Rock gesture |

## 🚀 Quick Start

### Prerequisites

- **Python**: 3.10 or higher
- **Webcam**: Access to camera device
- **Git**: For cloning the repository
- **OS**: Windows, macOS, or Linux

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/krrishkhanna/NetraVaani.git
   cd NetraVaani
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the demo**
   ```bash
   python demo.py
   ```

### Usage Examples

```bash
# Standard demo
python demo.py

# Debug mode with detailed logging
python demo.py --debug

# Custom configuration file
python demo.py --config custom.json

# Check version
python demo.py --version
```

## 🎯 Application Controls

| Key | Action |
|-----|--------|
| **Q** | Quit the application |
| **S** | Save current statistics |
| **R** | Reset all statistics |
| **D** | Toggle debug mode |

## 🏗️ System Architecture

```
NetraVaani/
├── demo.py                    # Main application entry point
├── config.json               # Configuration settings
├── requirements.txt          # Python dependencies
├── setup.py                  # Package installation
├── src/                      # Core source code
│   ├── hand_tracker.py      # MediaPipe hand detection & tracking
│   ├── gesture_recognizer.py # Gesture pattern recognition
│   ├── statistics_manager.py # Analytics & data management
│   └── utils.py             # Utility functions
├── data/                     # Data storage
│   ├── session_logs/        # Session log files
│   └── gesture_stats.json   # Statistics data
├── docs/                     # Documentation
│   ├── DEMO_GUIDE.md        # Demo instructions
│   └── TECHNICAL_DETAILS.md # Technical documentation
├── tests/                    # Test suite
│   └── test_gestures.py     # Gesture recognition tests
└── assets/                   # Assets & media
    └── demo_screenshots/     # Demo images
```

## ⚙️ Configuration

The system is highly configurable through `config.json`:

```json
{
    "camera": {
        "device_id": 0,
        "width": 1280,
        "height": 720,
        "fps": 30
    },
    "mediapipe": {
        "detection_confidence": 0.7,
        "tracking_confidence": 0.5,
        "max_hands": 2
    },
    "gesture_recognition": {
        "smoothing_window": 5,
        "confidence_threshold": 0.8,
        "gesture_hold_time": 0.5
    },
    "display": {
        "show_landmarks": true,
        "show_statistics": true,
        "show_fps": true,
        "font_scale": 1.0
    },
    "logging": {
        "save_statistics": true,
        "session_logs": true,
        "debug_mode": false
    }
}
```

## 🔧 Technical Implementation

### Core Technologies

- **MediaPipe Hands**: Google's hand tracking solution for real-time landmark detection
- **OpenCV**: Computer vision library for image processing and camera handling
- **NumPy**: Numerical computing for gesture analysis
- **Custom Algorithms**: Finger state analysis and gesture pattern matching

### Architecture Components

1. **Hand Tracker** (`hand_tracker.py`)
   - MediaPipe integration for hand detection
   - Real-time landmark extraction
   - Multi-hand support

2. **Gesture Recognizer** (`gesture_recognizer.py`)
   - Finger state analysis
   - Pattern matching algorithms
   - Temporal smoothing

3. **Statistics Manager** (`statistics_manager.py`)
   - Performance metrics collection
   - Session data management
   - Export functionality

4. **Utilities** (`utils.py`)
   - Configuration management
   - Logging setup
   - Helper functions

## 📊 Performance Benchmarks

| Metric | Value | Notes |
|--------|-------|-------|
| **FPS** | 30+ | Real-time processing |
| **Latency** | < 100ms | Gesture recognition time |
| **Accuracy** | 95%+ | On standard gestures |
| **Memory** | < 200MB | RAM usage |
| **CPU** | < 30% | On modern processors |
| **Multi-hand** | 2 hands | Simultaneous tracking |

## 🧪 Testing

Run the test suite to verify functionality:

```bash
# Install test dependencies
pip install pytest pytest-cov

# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test
pytest tests/test_gestures.py
```

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### Quick Contribution Steps

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Development Setup

```bash
# Clone and setup
git clone https://github.com/krrishkhanna/NetraVaani.git
cd NetraVaani

# Install in development mode
pip install -e .[dev]

# Run tests
pytest
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **[MediaPipe](https://mediapipe.dev/)** - Hand tracking and landmark detection
- **[OpenCV](https://opencv.org/)** - Computer vision framework
- **[NAIST](https://www.naist.jp/)** - Research inspiration and academic support

## 📞 Support & Community

- **🐛 Bug Reports**: [GitHub Issues](https://github.com/krrishkhanna/NetraVaani/issues)
- **💬 Discussions**: [GitHub Discussions](https://github.com/krrishkhanna/NetraVaani/discussions)
- **📖 Documentation**: [Wiki](https://github.com/krrishkhanna/NetraVaani/wiki)
- **📧 Contact**: Open an issue for general inquiries

## 🌟 Star History

[![Star History Chart](https://api.star-history.com/svg?repos=krrishkhanna/NetraVaani&type=Date)](https://star-history.com/#krrishkhanna/NetraVaani&Date)

---

<div align="center">
Made with ❤️ by [Krish Khanna](https://github.com/krrishkhanna)

[![GitHub](https://img.shields.io/badge/GitHub-100000?style=for-the-badge&logo=github&logoColor=white)](https://github.com/krrishkhanna)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/krrishkhanna)
</div>