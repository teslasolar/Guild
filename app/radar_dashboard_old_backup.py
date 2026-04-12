#!/usr/bin/env python3
"""Simple Guild Radar Dashboard - No complex templates."""

from flask import Flask, jsonify
import json
import os
from datetime import datetime
import subprocess

app = Flask(__name__)

@app.route('/')
def dashboard():
    """Serve a simple inline HTML dashboard."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>🔮 Guild Radar Dashboard</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }

            body {
                background: linear-gradient(135deg, #1a1a2e 0%, #2c1810 100%);
                font-family: 'Garamond', serif;
                color: #f4e4c1;
                padding: 20px;
                min-height: 100vh;
            }

            .container {
                max-width: 1200px;
                margin: 0 auto;
            }

            .header {
                background: linear-gradient(135deg, #8b4513 0%, #2c1810 100%);
                border: 2px solid #8b4513;
                border-radius: 15px;
                padding: 30px;
                text-align: center;
                margin-bottom: 30px;
                box-shadow: 0 0 30px rgba(0,0,0,0.3);
            }

            .header h1 {
                font-size: 48px;
                margin-bottom: 10px;
                animation: glow 2s infinite;
            }

            @keyframes glow {
                from { text-shadow: 0 0 10px rgba(255,215,0,0.3); }
                to { text-shadow: 0 0 20px rgba(255,215,0,0.6); }
            }

            .controls {
                text-align: center;
                margin-bottom: 30px;
            }

            button {
                background: linear-gradient(135deg, #8b4513 0%, #2c1810 100%);
                color: #f4e4c1;
                border: 2px solid #8b4513;
                padding: 15px 30px;
                margin: 10px;
                font-size: 16px;
                font-family: 'Garamond', serif;
                border-radius: 10px;
                cursor: pointer;
                transition: all 0.3s;
            }

            button:hover {
                transform: translateY(-2px);
                box-shadow: 0 0 25px rgba(255,215,0,0.3);
                background: linear-gradient(135deg, #a0522d 0%, #3d2414 100%);
            }

            .status-panel {
                background: rgba(139, 69, 19, 0.2);
                border: 2px solid #8b4513;
                border-radius: 10px;
                padding: 20px;
                margin-bottom: 30px;
                text-align: center;
            }

            .status-item {
                display: inline-block;
                margin: 10px 20px;
                padding: 10px;
                background: rgba(0,0,0,0.3);
                border-radius: 5px;
            }

            .trends {
                background: rgba(139, 69, 19, 0.1);
                border: 2px solid #8b4513;
                border-radius: 10px;
                padding: 20px;
                margin: 20px 0;
            }

            .trend-item {
                background: rgba(0,0,0,0.3);
                border: 1px solid #8b4513;
                border-radius: 5px;
                padding: 15px;
                margin: 10px 0;
            }

            .trend-title {
                color: #ffd700;
                font-size: 18px;
                font-weight: bold;
                margin-bottom: 5px;
            }

            .message {
                padding: 15px;
                margin: 10px 0;
                border-radius: 5px;
                text-align: center;
            }

            .success { background: rgba(0,100,0,0.3); color: #90ee90; }
            .error { background: rgba(139,0,0,0.3); color: #ff6b6b; }
            .loading { background: rgba(0,0,0,0.3); color: #ffd700; }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🔮 Guild Radar Dashboard ✨</h1>
                <p>Mystical AI Trend Detection System</p>
                <p>Current Time: <span id="current-time">-</span></p>
            </div>

            <div class="status-panel">
                <div class="status-item">
                    <strong>System Status:</strong> <span id="system-status">Loading...</span>
                </div>
                <div class="status-item">
                    <strong>Last Scan:</strong> <span id="last-scan">Never</span>
                </div>
                <div class="status-item">
                    <strong>Trends Found:</strong> <span id="trends-count">0</span>
                </div>
            </div>

            <div class="controls">
                <button onclick="scanTrends()">🔮 Scan Trends</button>
                <button onclick="generateContent()">📰 Generate Content</button>
                <button onclick="refreshStatus()">🔄 Refresh Status</button>
            </div>

            <div id="message-area"></div>

            <div class="trends">
                <h2>🌟 Latest Scan Results</h2>
                <div id="trends-container">
                    <p style="color: #aaa;">Click "Scan Trends" to fetch data...</p>
                </div>
            </div>

            <div style="background: rgba(249,246,226,0.1); border: 2px solid #8b4513; border-radius: 10px; padding: 20px; margin: 20px 0;">
                <h2 style="color: #ffd700;">📰 Daily Brief</h2>
                <div id="brief-container" style="color: #f4e4c1;">
                    <p style="color: #aaa;">Click "Generate Content" after scanning to create the daily brief...</p>
                </div>
            </div>
        </div>

        <script>
            async function scanTrends() {
                showMessage('🔮 Scanning mystical patterns...', 'loading');
                try {
                    const response = await fetch('/api/scan');
                    const data = await response.json();

                    if (data.success) {
                        showMessage(`✨ Found ${data.trends_found} trends!`, 'success');
                        const container = document.getElementById('trends-container');
                        container.innerHTML = '';

                        if (data.data && data.data.length) {
                            data.data.forEach(trend => {
                                container.innerHTML += `
                                    <div class="trend-item">
                                        <div class="trend-title">${trend.title}</div>
                                        <div>📊 Volume: ${trend.volume || 0} | 📈 Growth: ${trend.growth_rate || 0}%</div>
                                        <div>🔮 ${trend.magical_signature || 'Unknown'}</div>
                                        <div>🚀 ${trend.prediction || 'Monitoring...'}</div>
                                    </div>
                                `;
                            });
                        }
                        document.getElementById('trends-count').textContent = data.trends_found;
                    } else {
                        showMessage(`❌ Scan failed: ${data.error}`, 'error');
                    }
                } catch (e) {
                    showMessage(`❌ Error: ${e.message}`, 'error');
                }
            }

            async function generateContent() {
                showMessage('📰 Generating mystical brief...', 'loading');
                try {
                    const response = await fetch('/api/generate-content');
                    const data = await response.json();

                    if (data.success) {
                        showMessage(`✨ Generated brief for ${data.content_generated} trends!`, 'success');
                        const briefContainer = document.getElementById('brief-container');
                        briefContainer.innerHTML = data.brief_html || '<p>Brief generated but content missing.</p>';
                    } else {
                        showMessage(`❌ Generation failed: ${data.error}`, 'error');
                    }
                } catch (e) {
                    showMessage(`❌ Error: ${e.message}`, 'error');
                }
            }

            async function refreshStatus() {
                try {
                    const response = await fetch('/api/status');
                    const data = await response.json();
                    document.getElementById('system-status').textContent = data.status || '?';
                    document.getElementById('current-time').textContent = new Date().toLocaleString();
                } catch (e) {
                    console.error('Status error:', e);
                }
            }

            function showMessage(msg, type) {
                const area = document.getElementById('message-area');
                area.innerHTML = `<div class="message ${type}">${msg}</div>`;
                setTimeout(() => { area.innerHTML = ''; }, 5000);
            }

            // Initialize on load
            window.addEventListener('load', refreshStatus);
        </script>
    </body>
    </html>
    """
    return html

@app.route('/api/status')
def status():
    return jsonify({
        'status': '🔮 OPERATIONAL',
        'system': 'Guild Radar Mystical Engine',
        'components': {
            'google_trends': '✨ Online',
            'reddit_scanner': '🌟 Online',
            'holographic_generator': '🔮 Online',
            'content_pipeline': '✨ Online'
        }
    })

@app.route('/api/scan')
def scan():
    """Scan all sources for trends."""
    try:
        all_trends = []

        # Try Google Trends
        try:
            from sources.google_trends import GoogleTrendsScanner
            scanner = GoogleTrendsScanner()
            trends = scanner.scan_ai_trends()
            all_trends.extend(trends)
            print(f"✅ Google Trends: {len(trends)} trends")
        except Exception as e:
            print(f"⚠️ Google Trends failed: {e}")

        # Try Reddit
        try:
            from sources import reddit
            if hasattr(reddit, 'scrape'):
                reddit_trends = reddit.scrape()
                all_trends.extend(reddit_trends)
                print(f"✅ Reddit: {len(reddit_trends)} trends")
        except Exception as e:
            print(f"⚠️ Reddit failed: {e}")

        # Try Hacker News
        try:
            from sources import hackernews
            if hasattr(hackernews, 'scrape'):
                hn_trends = hackernews.scrape()
                all_trends.extend(hn_trends)
                print(f"✅ Hacker News: {len(hn_trends)} trends")
        except Exception as e:
            print(f"⚠️ Hacker News failed: {e}")

        # Try arXiv
        try:
            from sources import arxiv
            if hasattr(arxiv, 'scrape'):
                arxiv_trends = arxiv.scrape()
                all_trends.extend(arxiv_trends)
                print(f"✅ arXiv: {len(arxiv_trends)} trends")
        except Exception as e:
            print(f"⚠️ arXiv failed: {e}")

        # Deduplicate by title
        seen = set()
        unique_trends = []
        for trend in all_trends:
            title = trend.get('title', '')
            if title not in seen:
                seen.add(title)
                unique_trends.append(trend)

        # Save to disk for later use
        try:
            os.makedirs('output', exist_ok=True)
            with open('output/latest_scan.json', 'w') as f:
                json.dump({
                    'timestamp': datetime.now().isoformat(),
                    'trends': unique_trends,
                    'count': len(unique_trends)
                }, f, indent=2)
            print(f"💾 Saved {len(unique_trends)} trends to output/latest_scan.json")
        except Exception as e:
            print(f"⚠️ Could not save scan results: {e}")

        return jsonify({
            'success': True,
            'trends_found': len(unique_trends),
            'data': unique_trends[:30]
        })
    except Exception as e:
        print(f"❌ Scan error: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/generate-content')
def generate():
    """Generate a daily brief from latest trends."""
    try:
        # Get latest trends from disk if available
        latest_trends = []

        # Try to read from output file
        try:
            with open('output/latest_scan.json', 'r') as f:
                data = json.load(f)
                latest_trends = data.get('trends', [])
        except:
            pass

        if not latest_trends:
            return jsonify({
                'success': False,
                'error': 'No scan data available. Run scan first.'
            })

        # Generate a simple mystical brief
        brief_html = f"""
        <div style="font-family: 'Garamond', serif; color: #f4e4c1;">
            <h2 style="color: #ffd700; border-bottom: 2px solid #8b4513; padding-bottom: 10px;">
                📰 Guild Radar Daily Brief
            </h2>
            <p style="margin: 15px 0; color: #f4e4c1;">
                <strong>Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </p>
            <p style="margin: 15px 0; font-style: italic;">
                The mystical crystal ball has detected {len(latest_trends)} rising AI patterns.
                Here are the most significant discoveries from across the digital realms.
            </p>

            <h3 style="color: #ffd700; margin-top: 20px;">🌟 Top Trends This Hour:</h3>
        """

        # Add top 10 trends
        for i, trend in enumerate(latest_trends[:10], 1):
            brief_html += f"""
            <div style="background: rgba(139,69,19,0.2); border-left: 3px solid #8b4513; padding: 12px; margin: 10px 0;">
                <h4 style="color: #ffd700; margin: 0 0 5px 0;">{i}. {trend.get('title', 'Unknown')}</h4>
                <p style="margin: 5px 0; font-size: 14px;">
                    📊 Volume: {trend.get('volume', 0)} |
                    📈 Growth: {trend.get('growth_rate', 0)}%
                </p>
                <p style="margin: 5px 0; font-style: italic; color: #87ceeb;">
                    🔮 {trend.get('magical_signature', 'Unknown energies')}
                </p>
                <p style="margin: 5px 0; color: #ffd700;">
                    🚀 {trend.get('prediction', 'Monitoring...')}
                </p>
            </div>
            """

        brief_html += """
            <hr style="border: 1px solid #8b4513; margin: 20px 0;">
            <p style="text-align: center; color: #87ceeb; font-style: italic;">
                ✨ *Sealed with mystical approval by the Guild Radar* ✨
            </p>
        </div>
        """

        return jsonify({
            'success': True,
            'content_generated': len(latest_trends),
            'brief_html': brief_html,
            'message': f'Generated brief for {len(latest_trends)} trends'
        })

    except Exception as e:
        print(f"❌ Generate error: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

if __name__ == '__main__':
    port = 8888
    print("🔮 Guild Radar Dashboard")
    print(f"🌟 Visit: http://localhost:{port}")
    print("Press Ctrl+C to stop")
    print()
    app.run(host='0.0.0.0', port=port, debug=False)
