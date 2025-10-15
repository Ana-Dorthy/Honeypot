#!/bin/bash

# HONEYPY Master Startup Script
# This script starts all honeypot services

cd /Users/anagoldina/Downloads/ssh_honeypy-main

echo "🚀 Starting HONEYPY Services..."
echo "================================"

# Start SSH Honeypot
echo "1. Starting SSH Honeypot..."
./start_honeypot.sh

echo ""

# Start HTTP Honeypot
echo "2. Starting HTTP Honeypot..."
./start_http_honeypot.sh

echo ""

# Start Dashboard
echo "3. Starting Dashboard..."
./start_dashboard.sh

echo ""
echo "✅ All services started!"
echo "================================"
echo "SSH Honeypot:    Port 2222 (accepts any credentials)"
echo "HTTP Honeypot:   http://127.0.0.1:8080 (admin/deeboodah)"
echo "Dashboard:       http://127.0.0.1:8050"
echo ""
echo "To stop all services: ./stop_all.sh"
