#!/bin/bash

echo "========================================"
echo "  Opening All User URLs in Browser"
echo "========================================"
echo ""

# macOS uses 'open', Linux uses 'xdg-open'
if [[ "$OSTYPE" == "darwin"* ]]; then
    OPENER="open"
else
    OPENER="xdg-open"
fi

echo "Opening 10 user tabs in your default browser..."
echo ""

for i in {1..10}; do
    port=$((3005 + i))
    echo "Opening User $i: http://localhost:$port"
    $OPENER "http://localhost:$port" 2>/dev/null
    sleep 0.5
done

echo ""
echo "========================================"
echo "  ✅ All User URLs Opened!"
echo "========================================"
echo ""
echo "You should now have 10 browser tabs open,"
echo "one for each user (u1 to u10)."
echo ""
echo "========================================"
