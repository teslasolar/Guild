from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>🔮 Guild Radar Minimal Test ✨</h1>
    <p>Testing if Flask can start...</p>
    '''

@app.route('/test')
def test():
    return jsonify({'status': '✨ Working!', 'message': 'Flask is running'})

if __name__ == '__main__':
    print("🔮 Starting minimal dashboard...")
    app.run(host='0.0.0.0', port=5000, debug=True)
