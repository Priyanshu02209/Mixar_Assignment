#!/bin/bash

# MIXAR Deployment Script

echo "Deploying MIXAR application..."

# Build Docker image
echo "Building Docker image..."
docker build -t mixar:latest .

# Stop existing container if running
echo "Stopping existing container..."
docker stop mixar-app 2>/dev/null || true
docker rm mixar-app 2>/dev/null || true

# Run new container
echo "Starting new container..."
docker run -d \
    --name mixar-app \
    -p 8000:8000 \
    -v $(pwd)/data:/app/data \
    -v $(pwd)/config.yaml:/app/config.yaml \
    --restart unless-stopped \
    mixar:latest

echo "Deployment completed successfully!"
echo "Application is running on http://localhost:8000"

