from flask import Flask, render_template, jsonify
import sys
import os
import json
from datetime import datetime

# Add parent directory to path to import cloud modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from cloud.firebase_handler import FirebaseHandler

app = Flask(__name__, template_folder='templates', static_folder='static')

firebase = None

def initialize_firebase():
    """Initialize Firebase connection"""
    global firebase
    if firebase is None:
        firebase = FirebaseHandler()
    return firebase

def get_sample_data():
    """Get sample data from local file for demo purposes"""
    try:
        with open('sample_sensor_data.json', 'r') as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        # Return empty list if file doesn't exist
        return []

@app.route('/')
def dashboard():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/sensor_data')
def get_sensor_data():
    """API endpoint to get sensor data"""
    # Try to get sample data first (for demo)
    sample_data = get_sample_data()
    
    if sample_data:
        # Use sample data for demo
        data_list = sample_data
        # Sort by timestamp (newest first)
        data_list.sort(key=lambda x: x.get('timestamp', ''), reverse=True)
    else:
        # Fall back to Firebase if sample data not available
        firebase = initialize_firebase()
        data = firebase.get_recent_data(limit=50)  # Get last 50 readings

        # Convert to list for easier processing in frontend
        data_list = []
        if data:
            for key, value in data.items():
                data_list.append(value)

        # Sort by timestamp
        data_list.sort(key=lambda x: x.get('timestamp', ''), reverse=True)

    return jsonify({
        'data': data_list,
        'total_count': len(data_list),
        'source': 'sample_data' if sample_data else 'firebase'
    })

@app.route('/api/latest_reading')
def get_latest_reading():
    """API endpoint for latest sensor reading"""
    # Try to get sample data first (for demo)
    sample_data = get_sample_data()
    
    if sample_data:
        # Get the most recent entry from sample data
        latest = max(sample_data, key=lambda x: x.get('timestamp', ''))
        return jsonify(latest)
    else:
        # Fall back to Firebase if sample data not available
        firebase = initialize_firebase()
        data = firebase.get_recent_data(limit=1)

        if data:
            # Get the most recent entry
            latest = max(data.values(), key=lambda x: x.get('timestamp', ''))
            return jsonify(latest)
        else:
            return jsonify({'error': 'No data available'}), 404

if __name__ == '__main__':
    print("Starting Flask web application...")
    print("Note: Make sure Firebase is properly configured in cloud/firebase_handler.py")
    app.run(debug=True, host='0.0.0.0', port=5000)
