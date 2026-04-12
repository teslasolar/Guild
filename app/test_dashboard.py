#!/usr/bin/env python3
"""Minimal test dashboard to diagnose white screen issue."""

from flask import Flask, render_template
import os

app = Flask(__name__,
           template_folder=os.path.join(os.path.dirname(__file__), 'templates'),
           static_folder=os.path.join(os.path.dirname(__file__), 'static'))

@app.route('/')
def test_page():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Guild Radar - Test</title>
        <style>
            * { margin: 0; padding: 0; }
            body {
                background: #1a1a2e;
                color: #f4e4c1;
                font-family: Arial, sans-serif;
                padding: 40px;
            }
            h1 {
                color: #ffd700;
                text-align: center;
                margin: 20px 0;
            }
            .test-container {
                background: rgba(139, 69, 19, 0.3);
                border: 2px solid #8b4513;
                padding: 20px;
                border-radius: 10px;
                margin: 20px auto;
                max-width: 600px;
            }
            .status { margin: 10px 0; }
            .ok { color: #90ee90; }
            .err { color: #ff6b6b; }
            button {
                background: #8b4513;
                color: #f4e4c1;
                border: 2px solid #8b4513;
                padding: 10px 20px;
                margin: 10px;
                cursor: pointer;
                border-radius: 5px;
            }
            button:hover { background: #a0522d; }
        </style>
    </head>
    <body>
        <h1>🔮 Guild Radar - Diagnostic Test</h1>

        <div class="test-container">
            <h2>System Status</h2>
            <div class="status ok">✅ Page loaded successfully</div>
            <div class="status ok">✅ CSS styling applied</div>
            <div class="status ok">✅ JavaScript enabled</div>

            <h2>Test Buttons</h2>
            <button onclick="testAPI()">Test API</button>
            <button onclick="clearConsole()">Clear Console</button>

            <h2>Console Output</h2>
            <pre id="console" style="background: #000; color: #0f0; padding: 10px; height: 200px; overflow-y: auto; border-radius: 5px;"></pre>
        </div>

        <script>
            function log(msg) {
                const console = document.getElementById('console');
                console.textContent += msg + '\\n';
                console.scrollTop = console.scrollHeight;
            }

            function clearConsole() {
                document.getElementById('console').textContent = '';
            }

            async function testAPI() {
                log('Testing /api/status...');
                try {
                    const response = await fetch('/api/status');
                    const data = await response.json();
                    log('✅ API responded: ' + JSON.stringify(data, null, 2));
                } catch(e) {
                    log('❌ API error: ' + e.message);
                }
            }

            // Test on load
            window.addEventListener('load', function() {
                log('Page fully loaded');
                log('Testing /api/status automatically...');
                testAPI();
            });
        </script>
    </body>
    </html>
    '''

@app.route('/api/status')
def status():
    from flask import jsonify
    return jsonify({
        'status': 'WORKING',
        'test': 'API endpoint responding'
    })

if __name__ == '__main__':
    print("🧪 Starting diagnostic dashboard on http://localhost:8888")
    app.run(host='0.0.0.0', port=8888, debug=False)
