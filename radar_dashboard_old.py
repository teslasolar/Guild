# Guild Radar Dashboard - Hogwarts Style
# Local development server with mystical interface

from flask import Flask, render_template, jsonify, request, redirect, url_for
import json
import os
from datetime import datetime
import sys
import asyncio

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from content.mystical_content_pipeline import MysticalContentPipeline
    _pipeline_available = True
except (ImportError, ModuleNotFoundError) as e:
    _pipeline_available = False
    print(f"⚠️ Content pipeline not available: {e}")

try:
    from sources.google_trends import GoogleTrendsScanner
    _trends_available = True
except (ImportError, ModuleNotFoundError) as e:
    _trends_available = False
    print(f"⚠️ Google Trends scanner not available: {e}")

app = Flask(__name__,
           template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
           static_folder=os.path.join(os.path.dirname(__file__), 'static'))

# In-memory store so scan results survive across requests on the same instance
_scan_cache = {}
_newspaper_cache = ""

# Global variables for demo data
latest_scan_data = {}
latest_newspaper = ""
magical_seal = "🦉✨"

@app.route('/')
def index():
    return redirect(url_for('dashboard'))

@app.route('/daily-brief')
def dashboard():
    """Main dashboard with Hogwarts aesthetic"""
    
    # Load latest scan results if available
    scan_data = load_latest_scan()
    
    # Load latest newspaper
    newspaper_content = load_latest_newspaper()
    
    return render_template('dashboard.html', 
                         scan_data=scan_data,
                         newspaper_content=newspaper_content,
                         magical_seal=magical_seal,
                         current_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

@app.route('/api/scan')
def scan_trends():
    """API endpoint to trigger trend scan"""
    try:
        if not _trends_available:
            return jsonify({'success': False, 'error': 'Google Trends scanner not available (missing dependencies)'})

        scanner = GoogleTrendsScanner()
        trends = scanner.scan_ai_trends()

        # Cache the results
        global _scan_cache
        _scan_cache = {
            'scan_time': datetime.now().isoformat(),
            'trends': trends,
            'trend_count': len(trends)
        }

        # Save to disk
        try:
            os.makedirs('output', exist_ok=True)
            with open('output/latest_scan.json', 'w') as f:
                json.dump(_scan_cache, f, indent=2)
        except Exception as e:
            print(f"⚠️ Failed to save scan results: {e}")

        return jsonify({
            'success': True,
            'trends_found': len(trends),
            'timestamp': datetime.now().isoformat(),
            'data': trends
        })

    except Exception as e:
        print(f"❌ Scan error: {e}")
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/generate-content')
def generate_content():
    """API endpoint to generate mystical content"""
    global _newspaper_cache
    try:
        trends = load_latest_scan().get('trends', [])

        if not trends:
            return jsonify({'success': False, 'error': 'No trends available. Run Scan first.'})

        if not _pipeline_available:
            return jsonify({'success': False, 'error': 'Content pipeline not available (missing dependencies)'})

        import asyncio
        pipeline = MysticalContentPipeline()
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        processed = loop.run_until_complete(pipeline.process_trend_batch(trends[:3]))
        newspaper_html = loop.run_until_complete(pipeline.generate_daily_newspaper(processed))
        loop.close()

        # Cache the newspaper content so it shows on page reload
        if isinstance(newspaper_html, str):
            _newspaper_cache = newspaper_html
        else:
            # If it returned a file path, try to read it
            try:
                with open(newspaper_html, 'r') as f:
                    _newspaper_cache = f.read()
            except Exception:
                _newspaper_cache = f"<p>✨ Generated content for {len(processed)} trends.</p>"

        return jsonify({
            'success': True,
            'content_generated': len(processed),
            'newspaper_html': _newspaper_cache,
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/status')
def system_status():
    """API endpoint for system status"""
    return jsonify({
        'system': 'Guild Radar Mystical Engine',
        'status': '🔮 OPERATIONAL',
        'last_scan': load_latest_scan().get('scan_time', 'Never'),
        'components': {
            'google_trends': '✨ Online',
            'reddit_scanner': '🌟 Online',
            'holographic_generator': '🔮 Online',
            'content_pipeline': '✨ Online'
        },
        'magical_energy': 'High',
        'crystal_ball_clarity': 'Excellent'
    })

def load_latest_scan():
    """Load latest scan results from cache or disk fallback"""
    if _scan_cache:
        return _scan_cache
    try:
        if os.path.exists('output/latest_scan.json'):
            with open('output/latest_scan.json', 'r') as f:
                return json.load(f)
    except Exception:
        pass
    
    # Return demo data if no scan available
    return {
        'scan_time': '2024-01-15T10:30:00',
        'trends': [
            {
                'title': '✨ AI Crystal Ball Technology ✨',
                'volume': 15000,
                'growth_rate': 75,
                'magical_signature': '🔮 Crystal ball shows rising energy',
                'prediction': '🚀 Ascending to stratosphere'
            },
            {
                'title': '🌟 Mystical Neural Networks 🌟',
                'volume': 8000,
                'growth_rate': 45,
                'magical_signature': '⚡ Lightning bolt of innovation detected',
                'prediction': '📈 Rising rapidly - CONTENT NEEDED'
            }
        ]
    }

def load_latest_newspaper():
    """Load latest newspaper from cache"""
    if _newspaper_cache:
        return _newspaper_cache
    return """
    <div class="demo-newspaper">
        <h2>🔮 Run a Scan then Generate Content to see the Daily Brief here!</h2>
        <p>The Guild Radar is monitoring magical AI patterns across multiple platforms.</p>
    </div>
    """

def save_scan_results(trends):
    """Save scan results to cache and disk"""
    global _scan_cache
    _scan_cache = {
        'scan_time': datetime.now().isoformat(),
        'trends': trends,
        'trend_count': len(trends)
    }
    try:
        os.makedirs('output', exist_ok=True)
        with open('output/latest_scan.json', 'w') as f:
            json.dump(_scan_cache, f, indent=2)
    except Exception:
        pass
    print(f"🔮 Cached scan results: {len(trends)} trends")

if __name__ == '__main__':
    # Create output directories
    os.makedirs('output/daily_newspaper', exist_ok=True)
    os.makedirs('output/magical_gifs', exist_ok=True)

    port = 8888  # Use 8888 instead of 5000 (which is used by Airplay on macOS)

    print("🔮 Starting Guild Radar Dashboard...")
    print(f"🌟 Visit http://localhost:{port} to access the mystical interface")
    print("✨ Available endpoints:")
    print(f"   GET  http://localhost:{port}/daily-brief - Dashboard")
    print(f"   GET  http://localhost:{port}/api/scan - Trigger trend scan")
    print(f"   GET  http://localhost:{port}/api/generate-content - Generate mystical content")
    print(f"   GET  http://localhost:{port}/api/status - System status")
    print("")

    app.run(host='0.0.0.0', debug=False, port=port)
