import json
import firebase_admin
from firebase_admin import credentials, db
import paho.mqtt.client as mqtt
import os

class FirebaseHandler:
    """Handles Firebase operations for cloud storage"""

    def __init__(self, service_account_path=None):
        self.service_account_path = service_account_path or 'config/serviceAccountKey.json'

        # Initialize Firebase if not already initialized
        if not firebase_admin._apps:
            try:
                cred = credentials.Certificate(self.service_account_path)
                firebase_admin.initialize_app(cred, {
                    'databaseURL': 'https://edge-iot-demo-12345-default-rtdb.europe-west1.firebasedatabase.app/'
                })
                print("Firebase initialized successfully")
            except Exception as e:
                print(f"Failed to initialize Firebase: {e}")
                print("Please check your service account key file format")
                raise e

        # Get database reference
        self.db_ref = db.reference()

    def store_sensor_data(self, data):
        """Store sensor data in Firebase"""
        try:
            # Store in sensor_data node with timestamp as key
            db_ref = self.db_ref.child('sensor_data')

            # Use timestamp as key
            timestamp_key = data['timestamp'].replace(':', '_').replace('.', '_')
            db_ref.child(timestamp_key).set(data)

            print(f"Data stored in Firebase: {timestamp_key}")
            return True
        except Exception as e:
            print(f"Failed to store data in Firebase: {e}")
            print("This usually means:")
            print("1. Firebase Realtime Database is not enabled")
            print("2. Database rules are blocking access")
            print("3. Invalid database URL")
            return False

    def get_recent_data(self, limit=10):
        """Retrieve recent sensor data"""
        try:
            db_ref = self.db_ref.child('sensor_data')
            data = db_ref.order_by_child('timestamp').limit_to_last(limit).get()
            return data or {}
        except Exception as e:
            print(f"Failed to retrieve data: {e}")
            print("This usually means:")
            print("1. Firebase Realtime Database is not enabled")
            print("2. Database rules are blocking access")
            print("3. Invalid database URL")
            return {}

class MQTTSubscriber:
    """MQTT subscriber that forwards data to Firebase"""

    def __init__(self, broker="test.mosquitto.org", port=1883):
        self.broker = broker
        self.port = port
        self.firebase = FirebaseHandler()
        self.client = mqtt.Client()
        self.client.on_connect = self.on_connect
        self.client.on_message = self.on_message

        # Topics to subscribe to
        self.data_topics = ["iot/edge/sensor_data", "iot/edge/alerts"]

    def on_connect(self, client, userdata, flags, rc):
        if rc == 0:
            print("Connected to MQTT Broker!")
            # Subscribe to topics
            for topic in self.data_topics:
                client.subscribe(topic)
                print(f"Subscribed to topic: {topic}")
        else:
            print(f"Failed to connect, return code {rc}")

    def on_message(self, client, userdata, msg):
        """Process incoming MQTT messages"""
        try:
            payload = json.loads(msg.payload.decode())
            print(f"Received message on topic '{msg.topic}': {payload}")

            # Update topic in data
            payload['mqtt_topic'] = msg.topic

            # Store in Firebase
            self.firebase.store_sensor_data(payload)

        except json.JSONDecodeError as e:
            print(f"Invalid JSON received: {e}")
        except Exception as e:
            print(f"Error processing message: {e}")

    def connect(self):
        """Connect to MQTT broker"""
        try:
            self.client.connect(self.broker, self.port, 60)
            return True
        except Exception as e:
            print(f"MQTT Connection failed: {e}")
            return False

    def start(self):
        """Start the MQTT subscriber"""
        if self.connect():
            print("Starting MQTT subscriber loop...")
            self.client.loop_start()
            # Keep the main thread alive
            try:
                while True:
                    import time
                    time.sleep(1)
            except KeyboardInterrupt:
                print("Stopping MQTT subscriber...")
                self.client.loop_stop()
                self.client.disconnect()
        else:
            print("Failed to start MQTT subscriber")

def main():
    """Main function to run cloud handler"""

    print("Starting Firebase cloud handler...")

    # Check if service account key exists
    if not os.path.exists('config/serviceAccountKey.json'):
        print("Error: serviceAccountKey.json not found in config/ directory")
        print("Please:")
        print("1. Create a Firebase project")
        print("2. Enable Realtime Database")
        print("3. Generate a service account key")
        print("4. Place it as config/serviceAccountKey.json")
        print("5. Update the databaseURL in firebase_handler.py")
        return

    try:
        # Test Firebase connection first
        firebase = FirebaseHandler()
        print("V Firebase handler initialized successfully")

        # Test storing sample data
        sample_data = {
            'timestamp': '2025-12-02T14:42:00.000Z',
            'temperature': 25.5,
            'humidity': 60.0,
            'pressure': 1013.25,
            'mqtt_topic': 'test/sample'
        }

        if firebase.store_sensor_data(sample_data):
            print("V Sample data stored successfully")
        else:
            print("X Failed to store sample data")

        # Test retrieving data
        recent_data = firebase.get_recent_data(5)
        print(f"V Retrieved {len(recent_data)} records from Firebase")

        print("\nFirebase handler is ready!")
        print("To start MQTT subscriber, run: subscriber = MQTTSubscriber(); subscriber.start()")

    except Exception as e:
        print(f"X Firebase initialization failed: {e}")
        print("Please check your service account key and Firebase configuration")
        print("\nNOTE: The service account key in config/serviceAccountKey.json is a placeholder.")
        print("You need to:")
        print("1. Go to Firebase Console")
        print("2. Create a new project or select existing")
        print("3. Go to Project Settings > Service Accounts")
        print("4. Generate new private key")
        print("5. Replace the content of config/serviceAccountKey.json with the downloaded JSON")
        print("\nIMPORTANT: You also need to:")
        print("6. Enable Realtime Database in Firebase Console")
        print("7. Set database rules to allow read/write access for testing:")
        print('   { "rules": { ".read": true, ".write": true } }')

if __name__ == "__main__":
    main()
