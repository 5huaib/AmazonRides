#!/bin/bash

echo "========================================"
echo "  Starting All 5 Drivers"
echo "========================================"
echo ""

PYTHON="/Users/shuaib/Desktop/amazonrides1/.venv/bin/python"

# Create logs directory if it doesn't exist
mkdir -p logs

echo "Starting drivers in background..."
echo ""

for i in {1..5}; do
    port=$((3000 + i))
    echo "Starting Driver $i on port $port..."
    $PYTHON drivers/driver$i.py > logs/driver$i.log 2>&1 &
    sleep 0.3
done

echo ""
echo "========================================"
echo "  ✅ All 5 Drivers Started!"
echo "========================================"
echo ""
echo "Open these URLs in your browser:"
echo ""

for i in {1..5}; do
    port=$((3000 + i))
    echo "  Driver $i:  http://localhost:$port"
done

echo ""
echo "========================================"
echo ""
echo "To view logs:"
echo "  tail -f logs/driver1.log"
echo ""
echo "To stop all drivers:"
echo "  pkill -f 'drivers/driver'"
echo "  or run: ./stop.sh"
echo ""
echo "========================================"
