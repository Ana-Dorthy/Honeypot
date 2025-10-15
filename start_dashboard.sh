#!/bin/bash

# HONEYPY Dashboard Startup Script
# This script starts the web dashboard

cd /Users/anagoldina/Downloads/ssh_honeypy-main

# Check if dashboard is already running
if lsof -i :8050 > /dev/null 2>&1; then
    echo "Dashboard is already running on port 8050"
    echo "Access it at: http://127.0.0.1:8050"
    echo "To stop it, run: pkill -f 'python web_app.py'"
    exit 1
fi

# Activate virtual environment
source honeypy_env/bin/activate

echo "Starting HONEYPY Dashboard..."
echo "Dashboard will be available at: http://127.0.0.1:8050"
echo "Press Ctrl+C to stop the dashboard"

# Start dashboard
python web_app.py

