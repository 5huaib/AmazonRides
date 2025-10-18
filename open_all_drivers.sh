#!/bin/bash

echo "========================================"
echo "  Opening All Driver URLs in Browser"
echo "========================================"
echo ""

# macOS uses 'open', Linux uses 'xdg-open'
if [[ "$OSTYPE" == "darwin"* ]]; then
    OPENER="open"
else
    OPENER="xdg-open"
fi

echo "Opening 5 driver tabs in your default browser..."
echo ""

for i in {1..5}; do
    port=$((3000 + i))
    echo "Opening Driver $i: http://localhost:$port"
    $OPENER "http://localhost:$port" 2>/dev/null
    sleep 0.5
done

echo ""
echo "========================================"
echo "  ✅ All Driver URLs Opened!"
echo "========================================"
echo ""
echo "You should now have 5 browser tabs open,"
echo "one for each driver (d1 to d5)."
echo ""
echo "========================================"
