import json
import time
from collections import deque
from sensor_collector import SensorCollector

class EdgeProcessor:
    """Processes data at the edge node"""

    def __init__(self, buffer_size=10):
        self.sensor = SensorCollector()
        self.data_buffer = deque(maxlen=buffer_size)
        self.temperature_threshold = 30.0  # Alert if above
        self.moisture_threshold_low = 40.0  # Alert if below
        self.processing_interval = 5  # seconds

    def collect_and_filter(self):
        """Collect sensor data and apply basic filtering"""
        raw_data = self.sensor.collect_data()
        self.data_buffer.append(raw_data)

        # Simple moving average filtering (if buffer has data)
        if len(self.data_buffer) >= 3:
            temps = [d['temperature'] for d in self.data_buffer]
            moistures = [d['moisture'] for d in self.data_buffer]

            filtered_data = raw_data.copy()
            filtered_data['temperature'] = sum(temps) / len(temps)
            filtered_data['moisture'] = sum(moistures) / len(moistures)
            filtered_data['filtered'] = True

            return filtered_data

        return raw_data

    def detect_anomalies(self, data):
        """Detect anomalies based on thresholds"""
        temp_alert = data['temperature'] > self.temperature_threshold
        moisture_alert = data['moisture'] < self.moisture_threshold_low

        return {
            'temperature_alert': temp_alert,
            'moisture_alert': moisture_alert,
            'high_priority': temp_alert or moisture_alert
        }

    def prepare_transmission_data(self, data, anomalies):
        """Prepare data for cloud transmission"""
        processed_data = {
            'device_id': data['device_id'],
            'timestamp': data['timestamp'],
            'processed_temperature': round(data['temperature'], 2),
            'processed_moisture': round(data['moisture'], 2),
            'anomalies': anomalies,
            'data_quality': 'filtered' if data.get('filtered') else 'raw'
        }

        # Add insights
        if anomalies['high_priority']:
            processed_data['insights'] = 'Alert: Anomalous conditions detected'
        else:
            processed_data['insights'] = 'Normal operating conditions'

        return processed_data

    def process_cycle(self):
        """Complete processing cycle"""
        # Collect and filter data
        filtered_data = self.collect_and_filter()

        # Detect anomalies
        anomalies = self.detect_anomalies(filtered_data)

        # Prepare transmission
        transmission_data = self.prepare_transmission_data(filtered_data, anomalies)

        # Decision: Send immediately if high priority, otherwise periodically
        if anomalies['high_priority']:
            print("High priority data - immediate transmission")
            return transmission_data, True
        else:
            # Send every 5 readings for low priority
            if len(self.data_buffer) % 5 == 0:
                print("Periodic transmission")
                return transmission_data, True

        return transmission_data, False

if __name__ == "__main__":
    processor = EdgeProcessor()

    print("Starting edge processing simulation...")
    cycle_count = 0

    while cycle_count < 10:
        data, should_transmit = processor.process_cycle()

        if should_transmit:
            print(f"Transmission Data: {json.dumps(data, indent=2)}")

        cycle_count += 1
        time.sleep(2)
