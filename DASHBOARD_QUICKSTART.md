# 🔮 Guild Radar Dashboard — Quick Start

## Running the Dashboard

### Option 1: Simple Start
```bash
cd /Users/kellyhohman/Guild-repo
python radar_dashboard.py
```

### Option 2: Using Shell Script
```bash
cd /Users/kellyhohman/Guild-repo
chmod +x start_dashboard.sh
./start_dashboard.sh
```

## Access

Once running, visit: **http://localhost:8888/daily-brief**

## Features

### Dashboard Interface
- **Mystical UI** with Hogwarts-style styling (dark theme, golden text)
- Real-time status monitoring
- Trend display with magical signatures
- Daily Prophet Report generation

### API Endpoints

#### `/daily-brief` (GET)
Main dashboard view with trend data and newspaper.

#### `/api/scan` (GET)
Triggers a full trend scan across all sources:
- Google Trends (trending AI topics)
- Reddit (r/MachineLearning, r/ChatGPT, etc.)
- Hacker News (top AI stories)
- arXiv (academic papers)

Returns:
```json
{
  "success": true,
  "trends_found": 8,
  "timestamp": "2026-04-01T19:30:00",
  "data": [
    {
      "title": "✨ artificial intelligence ✨",
      "volume": 1,
      "growth_rate": 0,
      "magical_signature": "🔮 Crystal ball shows rising energy",
      "prediction": "📜 Dormant magical energy - PATIENT OBSERVATION",
      "source": "google_trends"
    }
  ]
}
```

#### `/api/generate-content` (GET)
Generates mystical content using the MysticalContentPipeline.
- Takes top trends from latest scan
- Generates daily newspaper with Mistral AI
- Formats with Guild styling

#### `/api/status` (GET)
System health check and component status.

Returns:
```json
{
  "system": "Guild Radar Mystical Engine",
  "status": "🔮 OPERATIONAL",
  "last_scan": "2026-04-01T19:25:00",
  "components": {
    "google_trends": "✨ Online",
    "reddit_scanner": "🌟 Online",
    "holographic_generator": "🔮 Online",
    "content_pipeline": "✨ Online"
  },
  "magical_energy": "High",
  "crystal_ball_clarity": "Excellent"
}
```

## Dashboard Workflow

1. **Click "🔮 Scan Trends"** → Collects data from all sources
2. **View Results** → See top trends with magical signatures and predictions
3. **Click "📰 Generate Content"** → Creates mystical daily newspaper
4. **View Report** → Prophet Report section updates with generated content

## Troubleshooting

### Port Already in Use
If port 8888 is taken, edit `radar_dashboard.py`:
```python
port = 9999  # Change to any available port
```

### Import Errors
Install dependencies:
```bash
pip install -r requirements.txt
```

### Google Trends Fails
The scanner has fallback data. If pytrends fails:
- Check internet connection
- Rate limiting may apply (wait 30 seconds between scans)
- Fallback data will be used automatically

### Content Pipeline Missing
If `/api/generate-content` fails:
- MysticalContentPipeline may be loading
- Check that Mistral AI key is available (uses MISTRAL_API_KEY env var)
- Content generation is optional; dashboard still works without it

## Files

- `radar_dashboard.py` — Flask app (main dashboard server)
- `templates/dashboard.html` — Frontend UI
- `sources/` — Data collectors (google_trends, reddit, hackernews, arxiv)
- `scoring/` — Trend ranking system
- `content/` — Mystical content generation

## Next Steps

1. Access the dashboard
2. Click "🔮 Scan Trends"
3. Once complete, click "📰 Generate Content"
4. View the Prophet Report

---

**Status**: ✅ Fully Operational
**Port**: 8888
**Access**: http://localhost:8888/daily-brief
