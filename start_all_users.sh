#!/bin/bash

echo "========================================"
echo "  Starting All 10 Users"
echo "========================================"
echo ""

PYTHON="/Users/shuaib/Desktop/amazonrides1/.venv/bin/python"

# Create logs directory if it doesn't exist
mkdir -p logs

echo "Starting users in background..."
echo ""

for i in {1..10}; do
    port=$((3005 + i))
    echo "Starting User $i on port $port..."
    $PYTHON user/user$i.py > logs/user$i.log 2>&1 &
    sleep 0.3
done

echo ""
echo "========================================"
echo "  ✅ All 10 Users Started!"
echo "========================================"
echo ""
echo "Open these URLs in your browser:"
echo ""

for i in {1..10}; do
    port=$((3005 + i))
    echo "  User $i:  http://localhost:$port"
done

echo ""
echo "========================================"
echo ""
echo "To view logs:"
echo "  tail -f logs/user1.log"
echo ""
echo "To stop all users:"
echo "  pkill -f 'user/user'"
echo "  or run: ./stop.sh"
echo ""
echo "========================================"
