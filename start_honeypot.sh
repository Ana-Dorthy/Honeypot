#!/bin/bash

# HONEYPY Startup Script for macOS
# This script starts the SSH honeypot in the background

cd /Users/anagoldina/Downloads/ssh_honeypy-main

# Check if SSH honeypot is already running
if lsof -i :2222 > /dev/null 2>&1; then
    echo "SSH Honeypot is already running on port 2222"
    echo "To stop it, run: pkill -f 'honeypy.py.*--ssh'"
    exit 1
fi

# Activate virtual environment
source honeypy_env/bin/activate

# Start SSH honeypot in background
echo "Starting SSH Honeypot on port 2222..."
nohup python honeypy.py -a 0.0.0.0 -p 2222 --ssh > honeypot.log 2>&1 &

# Get the PID
PID=$!
echo "SSH Honeypot started with PID: $PID"
echo "PID saved to honeypot.pid"

# Save PID to file for later reference
echo $PID > honeypot.pid

echo "SSH Honeypot is running in the background."
echo "To stop it, run: kill \$(cat honeypot.pid)"
echo "To view logs: tail -f honeypot.log"

