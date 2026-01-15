#!/bin/bash

echo "🚀 ETS2 Controller - Quick Setup"
echo "=================================="
echo ""
echo "Opening 2 terminal windows for you..."
echo ""

# Check if backend server is running
if ! pgrep -f "python websocket_server.py" > /dev/null; then
    echo "Starting Backend Server..."
    cd backend
    python websocket_server.py &
    sleep 2
    echo "✓ Backend started (pid: $!)"
else
    echo "✓ Backend already running"
fi

echo ""
echo "Starting Frontend Dev Server..."
cd frontend-new/src
npm run dev

