import json
import paho.mqtt.client as mqtt
from edge_processor import EdgeProcessor
import time

class MQTTPublisher:
    """Handles MQTT communication for edge node"""

    def __init__(self, broker="test.mosquitto.org", port=1883):
        self.broker = broker
        self.port = port
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_publish = self.on_publish

        # Topics
        self.data_topic = "iot/edge/sensor_data"
        self.alert_topic = "iot/edge/alerts"

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
        else:
            print(f"Failed to connect, return code {rc}")

    def on_publish(self, client, userdata, mid):
        print(f"Message {mid} published.")

    def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client.connect(self.broker, self.port, 60)
        except Exception as e:
            print(f"Connection failed: {e}")
            return False
        return True

    def publish_data(self, data, is_alert=False):
        """Publish data to appropriate topic"""
        topic = self.alert_topic if is_alert else self.data_topic
        payload = json.dumps(data)

        result = self.client.publish(topic, payload, qos=1)
        return result[0] == mqtt.MQTT_ERR_SUCCESS

    def start(self):
        """Start the MQTT client"""
        if self.connect():
            self.client.loop_start()
            return True
        return False

    def stop(self):
        """Stop the MQTT client"""
        self.client.loop_stop()
        self.client.disconnect()

def main():
    """Main function to run edge node with MQTT publishing"""
    publisher = MQTTPublisher()
    processor = EdgeProcessor()

    if not publisher.start():
        print("Failed to start MQTT publisher")
        return

    print("Starting edge node with MQTT communication...")
    try:
        cycle_count = 0
        while cycle_count < 20:  # Run for 20 cycles
            data, should_transmit = processor.process_cycle()

            if should_transmit:
                is_alert = data.get('anomalies', {}).get('high_priority', False)

                if publisher.publish_data(data, is_alert):
                    print(f"Successfully published to {'alert' if is_alert else 'data'} topic")
                else:
                    print("Failed to publish data")

            cycle_count += 1
            time.sleep(3)  # 3 second intervals

    except KeyboardInterrupt:
        print("Stopping edge node...")
    finally:
        publisher.stop()

if __name__ == "__main__":
    main()
