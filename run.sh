#!/bin/bash

# NetraVaani - Hand Gesture Recognition System
# Quick start script

echo "🤖 NetraVaani - Hand Gesture Recognition System"
echo "================================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.10+ first."
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create data directory if it doesn't exist
mkdir -p data

echo "✅ Setup complete!"
echo ""
echo "🚀 Starting NetraVaani..."
echo "Controls: Q=Quit, S=Save Stats, R=Reset, D=Debug"
echo ""

# Run the demo
python demo.py 