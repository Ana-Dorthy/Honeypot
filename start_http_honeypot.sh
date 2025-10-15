#!/bin/bash

# HONEYPY HTTP Honeypot Startup Script
# This script starts the HTTP honeypot in the background

cd /Users/anagoldina/Downloads/ssh_honeypy-main

# Check if HTTP honeypot is already running
if lsof -i :8080 > /dev/null 2>&1; then
    echo "HTTP Honeypot is already running on port 8080"
    echo "Access it at: http://127.0.0.1:8080"
    echo "To stop it, run: pkill -f 'honeypy.py.*--http'"
    exit 1
fi

# Activate virtual environment
source honeypy_env/bin/activate

# Start HTTP honeypot in background
echo "Starting HTTP Honeypot on port 8080..."
nohup python honeypy.py -a 0.0.0.0 -p 8080 --http > http_honeypot.log 2>&1 &

# Get the PID
PID=$!
echo "HTTP Honeypot started with PID: $PID"
echo "PID saved to http_honeypot.pid"

# Save PID to file for later reference
echo $PID > http_honeypot.pid

echo "HTTP Honeypot is running in the background."
echo "Access it at: http://127.0.0.1:8080"
echo "Default credentials: admin/deeboodah"
echo "To stop it, run: kill \$(cat http_honeypot.pid)"
echo "To view logs: tail -f http_honeypot.log"
