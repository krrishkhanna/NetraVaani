# 🚀 NetraVaani - Quick Start Guide

## **One-Command Setup & Run**

```bash
# Make the script executable (first time only)
chmod +x run.sh

# Run the entire system
./run.sh
```

## **Manual Setup (Alternative)**

```bash
# 1. Create virtual environment
python3 -m venv venv

# 2. Activate virtual environment
source venv/bin/activate  # On macOS/Linux
# OR
venv\Scripts\activate     # On Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the demo
python demo.py
```

## **VS Code Setup**

1. **Open VS Code** in this directory
2. **Select Python interpreter**: `Ctrl+Shift+P` → `Python: Select Interpreter` → Choose `./venv/bin/python`
3. **Run the demo**: Press `F5` or click the run button on `demo.py`

## **Controls**

| Key | Action |
|-----|--------|
| **Q** | Quit the application |
| **S** | Save current statistics |
| **R** | Reset all statistics |
| **D** | Toggle debug mode |

## **Supported Gestures**

- ✊ **Fist** - Closed hand
- 👆 **Point** - Index finger only  
- ✌️ **Peace** - Index + Middle
- 🤟 **Three** - Index + Middle + Ring
- 🖐️ **Four** - All except thumb
- 🖐️ **Stop** - All fingers extended
- 👍 **Thumbs Up** - Thumb only
- 🤘 **Rock On** - Thumb + Index + Pinky

## **Troubleshooting**

### Camera Issues
- Check camera permissions
- Try changing `device_id` in `config.json` (0, 1, 2, etc.)

### Import Errors
- Make sure virtual environment is activated
- Run `pip install -r requirements.txt`

### Performance Issues
- Reduce camera resolution in `config.json`
- Close other applications using camera

## **Project Structure**

```
NetraVaani/
├── demo.py              # Main application
├── config.json          # Configuration settings
├── requirements.txt     # Python dependencies
├── run.sh              # Quick start script
├── src/                # Core source code
│   ├── hand_tracker.py
│   ├── gesture_recognizer.py
│   ├── statistics_manager.py
│   └── utils.py
├── tests/              # Test suite
└── docs/               # Documentation
```

## **Requirements**

- Python 3.10+
- Webcam access
- 4GB+ RAM
- Modern processor (Intel i5/AMD Ryzen 5+)

---

**Ready to run!** 🎯 