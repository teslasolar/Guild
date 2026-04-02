#!/bin/bash
# Guild Radar Dashboard - Connected Pipeline Launcher

cd "$(dirname "$0")" || exit

echo "🔮 Guild Radar Dashboard"
echo "========================"
echo ""
echo "Killing any existing instances..."
pkill -f "radar_dashboard\|dashboard_integrated" 2>/dev/null || true
sleep 1

echo "Starting integrated dashboard server..."
echo "📍 Visit: http://localhost:8888"
echo ""
python3 dashboard_integrated.py

