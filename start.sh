#!/bin/bash

# Amazon Rides - Startup Script
# This script helps start all components of the application

echo "🚗 Amazon Rides - Startup Helper"
echo "================================"
echo ""

# Check if .venv exists
if [ ! -d ".venv" ]; then
    echo "⚠️  Virtual environment not found. Creating one..."
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
else
    source .venv/bin/activate
fi

echo "Select what to run:"
echo "1) Central Server (port 3000)"
echo "2) Driver 1 (port 3001)"
echo "3) User 1 (port 3006)"
echo "4) Initialize Database"
echo "5) Run all (requires multiple terminals)"
echo ""
read -p "Enter choice [1-5]: " choice

case $choice in
    1)
        echo "🖥️  Starting Central Server on port 3000..."
        python servers/server.py
        ;;
    2)
        echo "🚕 Starting Driver 1 on port 3001..."
        python drivers/driver1.py
        ;;
    3)
        echo "👤 Starting User 1 on port 3006..."
        python user/user1.py
        ;;
    4)
        echo "💾 Initializing Database..."
        python db_utils.py
        ;;
    5)
        echo "📝 To run all components, open separate terminals and run:"
        echo ""
        echo "Terminal 1: python servers/server.py"
        echo "Terminal 2: python drivers/driver1.py"
        echo "Terminal 3: python user/user1.py"
        echo ""
        echo "Then open:"
        echo "- http://localhost:3000 (Central Server)"
        echo "- http://localhost:3001 (Driver 1)"
        echo "- http://localhost:3006 (User 1)"
        ;;
    *)
        echo "❌ Invalid choice"
        exit 1
        ;;
esac
