#!/usr/bin/env python3
"""Guild Radar Dashboard - Integrated with existing pipeline."""

from flask import Flask, jsonify, render_template_string, request
import os
import subprocess
import json
from datetime import datetime
from pathlib import Path

app = Flask(__name__)

# Load .env
env_file = Path(__file__).parent / ".env"
if env_file.exists():
    for line in env_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, _, val = line.partition("=")
            os.environ.setdefault(key.strip(), val.strip())

@app.route('/')
def index():
    """Main dashboard."""
    return render_template_string("""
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
            .container { max-width: 1200px; margin: 0 auto; }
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
                display: flex;
                gap: 10px;
                justify-content: center;
                flex-wrap: wrap;
            }
            button {
                background: linear-gradient(135deg, #8b4513 0%, #2c1810 100%);
                color: #f4e4c1;
                border: 2px solid #8b4513;
                padding: 15px 30px;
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
            button:disabled {
                opacity: 0.5;
                cursor: not-allowed;
            }
            .panel {
                background: rgba(139, 69, 19, 0.2);
                border: 2px solid #8b4513;
                border-radius: 10px;
                padding: 20px;
                margin: 20px 0;
            }
            .status-item {
                display: inline-block;
                margin: 10px 20px;
                padding: 10px;
                background: rgba(0,0,0,0.3);
                border-radius: 5px;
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
            .brief-content {
                background: #f9f6e2;
                color: #2c1810;
                padding: 20px;
                border-radius: 10px;
                white-space: pre-wrap;
                font-family: 'Courier New', monospace;
                max-height: 600px;
                overflow-y: auto;
                font-size: 12px;
                line-height: 1.4;
            }
            .action-buttons {
                display: flex;
                gap: 10px;
                margin-top: 15px;
                flex-wrap: wrap;
            }
            .action-buttons button {
                flex: 1;
                min-width: 150px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🔮 Guild Radar Dashboard ✨</h1>
                <p>Connected to Discord & Static Site</p>
            </div>

            <div class="controls">
                <button onclick="generateBrief()" id="btn-generate">📊 Generate Today's Brief</button>
                <button onclick="viewBriefs()" id="btn-view">📜 View Briefs</button>
                <button onclick="refreshStatus()" id="btn-status">🔄 Status</button>
            </div>

            <div class="panel">
                <div class="status-item">
                    <strong>Status:</strong> <span id="status">Ready</span>
                </div>
                <div class="status-item">
                    <strong>Last Brief:</strong> <span id="last-brief">-</span>
                </div>
            </div>

            <div id="message-area"></div>

            <div class="panel">
                <h2>📰 Latest Brief</h2>
                <div id="brief-display"></div>
                <div class="action-buttons" id="action-buttons" style="display: none;">
                    <button onclick="postToDiscord()">📢 Post to Discord</button>
                    <button onclick="publishSite()">🌐 Publish Site</button>
                </div>
            </div>
        </div>

        <script>
            let currentBriefDate = null;
            let currentBriefContent = null;

            async function generateBrief() {
                const btn = document.getElementById('btn-generate');
                btn.disabled = true;
                showMessage('🔮 Scraping sources, ranking topics, generating brief...', 'loading');

                try {
                    const response = await fetch('/api/generate-brief');
                    const data = await response.json();

                    if (data.success) {
                        currentBriefDate = data.date;
                        currentBriefContent = data.content;
                        showMessage(`✨ Brief generated for ${data.date}! (${data.topic_count} topics)`, 'success');
                        displayBrief(data.content);
                        document.getElementById('action-buttons').style.display = 'flex';
                        document.getElementById('last-brief').textContent = data.date;
                    } else {
                        showMessage(`❌ ${data.error}`, 'error');
                    }
                } catch (e) {
                    showMessage(`❌ Error: ${e.message}`, 'error');
                } finally {
                    btn.disabled = false;
                }
            }

            async function viewBriefs() {
                try {
                    const response = await fetch('/api/briefs-list');
                    const data = response.json();

                    // Just show last brief
                    const response2 = await fetch('/api/latest-brief');
                    const briefData = await response2.json();

                    if (briefData.content) {
                        currentBriefDate = briefData.date;
                        currentBriefContent = briefData.content;
                        displayBrief(briefData.content);
                        document.getElementById('action-buttons').style.display = 'flex';
                        document.getElementById('last-brief').textContent = briefData.date;
                    }
                } catch (e) {
                    showMessage(`Error loading briefs: ${e.message}`, 'error');
                }
            }

            async function postToDiscord() {
                if (!currentBriefDate) {
                    showMessage('❌ No brief loaded', 'error');
                    return;
                }

                showMessage('📢 Posting to Discord...', 'loading');
                try {
                    const response = await fetch(`/api/post-discord?date=${currentBriefDate}`);
                    const data = await response.json();

                    if (data.success) {
                        showMessage('✨ Posted to Discord!', 'success');
                    } else {
                        showMessage(`❌ ${data.error}`, 'error');
                    }
                } catch (e) {
                    showMessage(`Error: ${e.message}`, 'error');
                }
            }

            async function publishSite() {
                showMessage('🌐 Publishing static site...', 'loading');
                try {
                    const response = await fetch('/api/publish-site');
                    const data = await response.json();

                    if (data.success) {
                        showMessage('✨ Site published!', 'success');
                    } else {
                        showMessage(`❌ ${data.error}`, 'error');
                    }
                } catch (e) {
                    showMessage(`Error: ${e.message}`, 'error');
                }
            }

            async function refreshStatus() {
                try {
                    const response = await fetch('/api/status');
                    const data = await response.json();
                    document.getElementById('status').textContent = data.status;
                    document.getElementById('last-brief').textContent = data.last_brief || '-';
                } catch (e) {
                    console.error('Status error:', e);
                }
            }

            function displayBrief(content) {
                document.getElementById('brief-display').innerHTML =
                    '<div class="brief-content">' + escapeHtml(content) + '</div>';
            }

            function escapeHtml(text) {
                const map = {
                    '&': '&amp;',
                    '<': '&lt;',
                    '>': '&gt;',
                    '"': '&quot;',
                    "'": '&#039;'
                };
                return text.replace(/[&<>"']/g, m => map[m]);
            }

            function showMessage(msg, type) {
                const area = document.getElementById('message-area');
                area.innerHTML = `<div class="message ${type}">${msg}</div>`;
                setTimeout(() => {
                    if (area.innerHTML.includes(msg)) {
                        area.innerHTML = '';
                    }
                }, 6000);
            }

            // Initialize
            window.addEventListener('load', refreshStatus);
        </script>
    </body>
    </html>
    """)

@app.route('/api/status')
def status():
    """System status."""
    briefs_dir = Path('output/briefs')
    last_brief = '-'

    if briefs_dir.exists():
        briefs = sorted(briefs_dir.glob('*.md'), reverse=True)
        if briefs:
            last_brief = briefs[0].stem

    return jsonify({
        'status': '🔮 OPERATIONAL',
        'last_brief': last_brief
    })

@app.route('/api/generate-brief')
def generate_brief():
    """Generate today's brief using the full pipeline."""
    try:
        print("🔮 Starting brief generation pipeline...")
        repo_dir = Path(__file__).parent
        result = subprocess.run(
            ['python3', 'run_daily_brief.py'],
            cwd=str(repo_dir),
            capture_output=True,
            text=True,
            timeout=120
        )

        if result.returncode == 0:
            # Find the generated brief
            today = datetime.now().strftime('%Y-%m-%d')
            brief_path = repo_dir / 'output' / 'briefs' / f'{today}.md'

            if brief_path.exists():
                content = brief_path.read_text()
                lines = content.split('\n')
                topic_count = len([l for l in lines if l.startswith('**')])

                return jsonify({
                    'success': True,
                    'date': today,
                    'content': content,
                    'topic_count': topic_count
                })
            else:
                return jsonify({'success': False, 'error': 'Brief file not created'})
        else:
            return jsonify({
                'success': False,
                'error': f'Pipeline failed: {result.stderr[:200]}'
            })

    except subprocess.TimeoutExpired:
        return jsonify({'success': False, 'error': 'Generation timed out (>2 min)'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/latest-brief')
def latest_brief():
    """Get the latest brief."""
    briefs_dir = Path('output/briefs')

    if not briefs_dir.exists():
        return jsonify({'content': None, 'date': None})

    briefs = sorted(briefs_dir.glob('*.md'), reverse=True)
    if not briefs:
        return jsonify({'content': None, 'date': None})

    brief = briefs[0]
    return jsonify({
        'content': brief.read_text(),
        'date': brief.stem
    })

@app.route('/api/post-discord')
def post_discord():
    """Post brief to Discord."""
    date = request.args.get('date')
    webhook = os.environ.get('DISCORD_WEBHOOK_URL', '')

    if not webhook:
        return jsonify({'success': False, 'error': 'Discord webhook not configured'})

    try:
        repo_dir = Path(__file__).parent
        brief_path = repo_dir / 'output' / 'briefs' / f'{date}.md'
        if not brief_path.exists():
            return jsonify({'success': False, 'error': f'Brief not found for {date}'})

        content = brief_path.read_text()

        result = subprocess.run(
            ['python3', 'deliver_brief.py', date],
            cwd=str(repo_dir),
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return jsonify({'success': True, 'message': 'Posted to Discord'})
        else:
            return jsonify({'success': False, 'error': result.stderr[:200]})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/publish-site')
def publish_site():
    """Publish to static site."""
    try:
        repo_dir = Path(__file__).parent
        result = subprocess.run(
            ['python3', 'publish_pages.py'],
            cwd=str(repo_dir),
            capture_output=True,
            text=True,
            timeout=30
        )

        if result.returncode == 0:
            return jsonify({'success': True, 'message': 'Site published'})
        else:
            return jsonify({'success': False, 'error': result.stderr[:200]})

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/briefs-list')
def briefs_list():
    """List all briefs."""
    briefs_dir = Path('output/briefs')
    briefs = []

    if briefs_dir.exists():
        for f in sorted(briefs_dir.glob('*.md'), reverse=True):
            briefs.append(f.stem)

    return jsonify({'briefs': briefs})

if __name__ == '__main__':
    print("🔮 Guild Radar Dashboard — Connected Pipeline")
    print("Visit: http://localhost:8888")
    app.run(host='0.0.0.0', port=8888, debug=False)
