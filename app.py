from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

@app.route('/ping', methods=['GET'])
def ping():
    return 'pong'

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow().isoformat() + 'Z'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)