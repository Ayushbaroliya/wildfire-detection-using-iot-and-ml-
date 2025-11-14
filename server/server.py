from flask import Flask, request, jsonify, render_template
import pandas as pd
from datetime import datetime
import os
app = Flask(__name__)
DATA_FILE = 'wildfire_data.csv'

# Initialize CSV with headers
if not os.path.exists(DATA_FILE):
    columns = [
        'timestamp', 'node_id',
        'temperature', 'humidity', 'air_quality', 'flame',
        'pred_normal', 'pred_risk', 'pred_fire'
    ]
    pd.DataFrame(columns=columns).to_csv(DATA_FILE, index=False)

@app.route('/')
def dashboard():
    return render_template('dashboard.html')
@app.route('/api/data', methods=['POST'])
def handle_data():
    try:
        data = request.json
        new_row = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'node_id': data['node_id'],
            'temperature': data['temperature'],
            'humidity': data['humidity'],
            'air_quality': data['air_quality'],
            'flame': data['flame'],
            'pred_normal': data['predictions'][0],
            'pred_risk': data['predictions'][1],
            'pred_fire': data['predictions'][2]
        }
        #Append to CSV
        pd.DataFrame([new_row]).to_csv(
            DATA_FILE, 
            mode='a', 
            header=False, 
            index=False
        )
        return jsonify({"status": "success"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})
@app.route('/api/latest')
def get_latest():
    try:
        df = pd.read_csv(DATA_FILE)
        latest = df.iloc[-1].to_dict()
        return jsonify(latest)
    except:
        return jsonify({"status": "no data"})
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
    