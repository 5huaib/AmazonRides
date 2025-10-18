#!/bin/bash

echo "Stopping all Amazon Rides servers..."

# Kill all Python processes related to the application
pkill -f "servers/server.py"
pkill -f "drivers/driver"
pkill -f "user/user"

echo "✅ All servers stopped"
