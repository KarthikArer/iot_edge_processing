#!/usr/bin/env python3
import json
from datetime import datetime, timedelta

# Create sample sensor data
sample_data = [
    {
        'timestamp': (datetime.now() - timedelta(minutes=5)).isoformat(),
        'temperature': 26.5,
        'moisture': 58.2,
        'device_id': 'edge_node_01'
    },
    {
        'timestamp': (datetime.now() - timedelta(minutes=4)).isoformat(),
        'temperature': 27.1,
        'moisture': 56.8,
        'device_id': 'edge_node_01'
    },
    {
        'timestamp': (datetime.now() - timedelta(minutes=3)).isoformat(),
        'temperature': 25.9,
        'moisture': 60.1,
        'device_id': 'edge_node_01'
    },
    {
        'timestamp': (datetime.now() - timedelta(minutes=2)).isoformat(),
        'temperature': 28.3,
        'moisture': 54.7,
        'device_id': 'edge_node_01'
    },
    {
        'timestamp': (datetime.now() - timedelta(minutes=1)).isoformat(),
        'temperature': 27.8,
        'moisture': 57.3,
        'device_id': 'edge_node_01'
    }
]

# Save to a file
with open('sample_sensor_data.json', 'w') as f:
    json.dump(sample_data, f, indent=2)

print('✅ Sample data created successfully!')
print('📁 File created: sample_sensor_data.json')
print('📊 Sample data points:', len(sample_data))
print()
for i, data in enumerate(sample_data, 1):
    print(f'  {i}. Temp: {data["temperature"]}°C, Moisture: {data["moisture"]}%')
