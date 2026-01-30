#!/bin/bash
# Script to create Python virtual environment and run API documentation generator

set -e  # Exit on error

PYTHON_PATH="/d/python/3.13.7/x64/python.exe"
VENV_DIR=".venv"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

cd "$SCRIPT_DIR"

echo "==================================="
echo "API Documentation Generator Setup"
echo "==================================="
echo ""

# Check if Python exists
if [ ! -f "$PYTHON_PATH" ]; then
    echo "Error: Python not found at $PYTHON_PATH"
    exit 1
fi

echo "Using Python: $PYTHON_PATH"
"$PYTHON_PATH" --version
echo ""

# Create virtual environment if it doesn't exist
if [ ! -d "$VENV_DIR" ]; then
    echo "Creating virtual environment in $VENV_DIR..."
    "$PYTHON_PATH" -m venv "$VENV_DIR"
    echo "✓ Virtual environment created"
    echo ""
else
    echo "✓ Virtual environment already exists"
    echo ""
fi

# Activate virtual environment
echo "Activating virtual environment..."
source "$VENV_DIR/Scripts/activate"
echo "✓ Virtual environment activated"
echo ""

# Install/upgrade dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "✓ Dependencies installed"
echo ""

# Run the API documentation generator
echo "==================================="
echo "Running API Documentation Generator"
echo "==================================="
echo ""

# Pass all command line arguments to the script
python generate_api_docs.py "$@"

echo ""
echo "==================================="
echo "Done!"
echo "==================================="
