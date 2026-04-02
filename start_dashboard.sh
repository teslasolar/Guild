#!/bin/bash
# Guild Radar Dashboard Startup Script

set -e

cd "$(dirname "$0")"

echo "🔮 Guild Radar Dashboard Startup"
echo "================================="
echo ""

# Create required directories
mkdir -p output/daily_newspaper output/magical_gifs static/gifs

# Check Python
python --version

# Check Flask
echo "📦 Checking dependencies..."
python -c "
import flask
import jinja2
import requests
import feedparser
print('✅ All core dependencies available')
"

echo ""
echo "🌟 Starting dashboard on http://localhost:8888"
echo ""
echo "📍 Available Routes:"
echo "   🔮 http://localhost:8888/daily-brief → Main dashboard"
echo "   📊 http://localhost:8888/api/scan → Trigger trend scan"
echo "   📰 http://localhost:8888/api/generate-content → Generate content"
echo "   🌟 http://localhost:8888/api/status → System status"
echo ""
echo "✨ Dashboard Controls (via UI):"
echo "   - 🔮 Scan Trends → Collect data from Google Trends, Reddit, HN, arXiv"
echo "   - 📰 Generate Content → Create mystical daily newspaper"
echo "   - 🔄 Refresh Status → Check component health"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python radar_dashboard.py
