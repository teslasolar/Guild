# Guild Radar Dashboard - Hogwarts Style
# Local development server with mystical interface

from flask import Flask, render_template, jsonify, request, redirect, url_for
import json
import os
from datetime import datetime
import asyncio
try:
    from content.mystical_content_pipeline import MysticalContentPipeline
    _pipeline_available = True
except (ImportError, ModuleNotFoundError):
    _pipeline_available = False
try:
    from sources.google_trends import GoogleTrendsScanner
    _trends_available = True
except (ImportError, ModuleNotFoundError):
    _trends_available = False

app = Flask(__name__)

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
        # Run scan asynchronously
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        if not _trends_available:
            return jsonify({'success': False, 'error': 'Google Trends scanner not available (missing dependencies)'})
        # Initialize scanner
        scanner = GoogleTrendsScanner()
        trends = loop.run_until_complete(scanner.scan_ai_trends())
        
        # Save results
        save_scan_results(trends)
        
        return jsonify({
            'success': True,
            'trends_found': len(trends),
            'timestamp': datetime.now().isoformat(),
            'data': trends
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/generate-content')
def generate_content():
    """API endpoint to generate mystical content"""
    try:
        # Get latest trends
        trends = load_latest_scan().get('trends', [])
        
        if not trends:
            return jsonify({
                'success': False,
                'error': 'No trends available. Run scan first.'
            })
        
        # Generate content
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        if not _pipeline_available:
            return jsonify({'success': False, 'error': 'Content pipeline not available (webllm not installed)'})
        # Initialize pipeline (using WebLLM)
        pipeline = MysticalContentPipeline("Phi-3-mini-4k-instruct")
        processed = loop.run_until_complete(pipeline.process_trend_batch(trends[:5]))  # Top 5 trends
        
        # Generate newspaper
        newspaper_path = loop.run_until_complete(pipeline.generate_daily_newspaper(processed))
        
        return jsonify({
            'success': True,
            'content_generated': len(processed),
            'newspaper_path': newspaper_path,
            'timestamp': datetime.now().isoformat()
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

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
    """Load latest scan results"""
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
    """Load latest newspaper content"""
    try:
        # Find latest newspaper file
        newspaper_dir = 'output/daily_newspaper'
        if os.path.exists(newspaper_dir):
            files = [f for f in os.listdir(newspaper_dir) if f.endswith('.html')]
            if files:
                latest_file = sorted(files)[-1]
                with open(os.path.join(newspaper_dir, latest_file), 'r') as f:
                    return f.read()
    except Exception:
        pass
    
    # Return demo newspaper content
    return """
    <div class="demo-newspaper">
        <h2>🔮 Demo: Mystical Trend Detection Active</h2>
        <p>The Guild Radar is monitoring magical AI patterns across multiple platforms.</p>
        <p>Run a scan to generate real mystical content with holographic effects!</p>
    </div>
    """

def save_scan_results(trends):
    """Save scan results"""
    os.makedirs('output', exist_ok=True)
    
    scan_data = {
        'scan_time': datetime.now().isoformat(),
        'trends': trends,
        'trend_count': len(trends)
    }
    
    with open('output/latest_scan.json', 'w') as f:
        json.dump(scan_data, f, indent=2)
    
    print(f"🔮 Saved scan results: {len(trends)} trends")

if __name__ == '__main__':
    # Create output directories
    os.makedirs('output/daily_newspaper', exist_ok=True)
    os.makedirs('output/magical_gifs', exist_ok=True)
    
    print("🔮 Starting Guild Radar Dashboard...")
    print("🌟 Visit http://localhost:5000 to access the mystical interface")
    print("✨ Available endpoints:")
    print("   GET  /api/scan - Trigger trend scan")
    print("   GET  /api/generate-content - Generate mystical content")
    print("   GET  /api/status - System status")
    
    app.run(host='0.0.0.0', debug=False, port=5000)
