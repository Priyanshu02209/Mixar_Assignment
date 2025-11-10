#!/bin/bash

# MIXAR Setup Script

echo "Setting up MIXAR project..."

# Create virtual environment
echo "Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Create necessary directories
echo "Creating directories..."
mkdir -p data/input
mkdir -p data/output
mkdir -p data/logs
mkdir -p docs

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "Please edit .env file with your configuration"
fi

echo "Setup completed successfully!"
echo "To activate the virtual environment, run: source venv/bin/activate"

