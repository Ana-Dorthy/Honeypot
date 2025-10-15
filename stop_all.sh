#!/bin/bash

# HONEYPY Master Stop Script
# This script stops all honeypot services

cd /Users/anagoldina/Downloads/ssh_honeypy-main

echo "🛑 Stopping HONEYPY Services..."
echo "================================"

# Stop SSH Honeypot
echo "1. Stopping SSH Honeypot..."
pkill -f 'honeypy.py.*--ssh' 2>/dev/null || echo "   SSH Honeypot was not running"

# Stop HTTP Honeypot
echo "2. Stopping HTTP Honeypot..."
pkill -f 'honeypy.py.*--http' 2>/dev/null || echo "   HTTP Honeypot was not running"

# Stop Dashboard
echo "3. Stopping Dashboard..."
pkill -f 'python web_app.py' 2>/dev/null || echo "   Dashboard was not running"

echo ""
echo "✅ All services stopped!"
echo "================================"

