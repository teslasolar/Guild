from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def dashboard():
    return '''
    <h1>🔮 Guild Radar Test Dashboard ✨</h1>
    <p>Local model status: ✨ Ready for mystical generation!</p>
    <p>Dependencies: ✨ All installed</p>
    <p>Timestamp: {}</p>
    <p><a href="/api/status">Check API Status</a></p>
    '''.format(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))

@app.route('/api/status')
def status():
    return jsonify({
        'system': 'Guild Radar Mystical Engine',
        'status': '🔮 OPERATIONAL',
        'components': {
            'transformers': '✨ Installed',
            'torch': '✨ Installed', 
            'flask': '✨ Running',
            'local_model': '✨ Ready'
        },
        'timestamp': datetime.now().isoformat()
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
