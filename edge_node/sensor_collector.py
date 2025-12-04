import time
import random
import json
from datetime import datetime

class SensorCollector:
    """Simulates temperature and moisture sensors"""

    def __init__(self):
        self.temperature_range = (20.0, 35.0)  # Celsius
        self.moisture_range = (30.0, 80.0)      # Percentage

    def read_temperature(self):
        """Simulate temperature reading with some noise"""
        base_temp = 25.0 + 5 * random.random()  # Normal range around 25-30°C
        noise = random.uniform(-2, 2)
        return round(max(self.temperature_range[0], min(self.temperature_range[1], base_temp + noise)), 2)

    def read_moisture(self):
        """Simulate moisture reading with some noise"""
        base_moisture = 50.0 + 20 * random.random()  # Normal range around 50-70%
        noise = random.uniform(-10, 10)
        return round(max(self.moisture_range[0], min(self.moisture_range[1], base_moisture + noise)), 2)

    def collect_data(self):
        """Collect data from all sensors"""
        return {
            'timestamp': datetime.now().isoformat(),
            'temperature': self.read_temperature(),
            'moisture': self.read_moisture(),
            'device_id': 'edge_node_01'
        }

if __name__ == "__main__":
    sensor = SensorCollector()

    # Test data collection
    for _ in range(5):
        data = sensor.collect_data()
        print(json.dumps(data, indent=2))
        time.sleep(1)
