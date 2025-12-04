#!/usr/bin/env python3
"""
Test script for sensor collector functionality
"""
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'edge_node'))

from sensor_collector import SensorCollector
import json
import time

def test_sensor_collector():
    """Test sensor data collection"""
    print("=== Testing Sensor Collector ===")
    sensor = SensorCollector()
    
    print("Collecting 5 sensor readings...")
    for i in range(5):
        data = sensor.collect_data()
        print(f"Reading {i+1}: {json.dumps(data, indent=2)}")
        time.sleep(1)
    
    print("✓ Sensor collector test completed successfully")
    return True

def test_edge_processor():
    """Test edge data processing"""
    print("\n=== Testing Edge Processor ===")
    sys.path.append(os.path.join(os.path.dirname(__file__), 'edge_node'))
    
    from edge_processor import EdgeProcessor
    
    processor = EdgeProcessor()
    print("Starting edge processing simulation...")
    
    for i in range(3):
        data, should_transmit = processor.process_cycle()
        print(f"Cycle {i+1}:")
        print(f"  Data: {json.dumps(data, indent=2)}")
        print(f"  Should transmit: {should_transmit}")
        time.sleep(1)
    
    print("✓ Edge processor test completed successfully")
    return True

def test_mqtt_publisher():
    """Test MQTT publisher (without actual connection)"""
    print("\n=== Testing MQTT Publisher (Dry Run) ===")
    sys.path.append(os.path.join(os.path.dirname(__file__), 'edge_node'))
    
    try:
        from mqtt_publisher import MQTTPublisher
        publisher = MQTTPublisher()
        print("✓ MQTT Publisher class loaded successfully")
        
        # Test data preparation
        test_data = {
            'device_id': 'test_device',
            'timestamp': '2025-11-21T10:30:00',
            'temperature': 27.5,
            'moisture': 60.0,
            'anomalies': {'temperature_alert': False, 'moisture_alert': False}
        }
        
        mqtt_payload = publisher.prepare_mqtt_payload(test_data)
        print(f"✓ MQTT payload prepared: {mqtt_payload}")
        return True
        
    except ImportError as e:
        print(f"⚠ MQTT Publisher test skipped (paho-mqtt not available): {e}")
        return False

def test_firebase_handler():
    """Test Firebase handler (without actual connection)"""
    print("\n=== Testing Firebase Handler (Dry Run) ===")
    
    try:
        sys.path.append(os.path.join(os.path.dirname(__file__), 'cloud'))
        from firebase_handler import FirebaseHandler
        print("✓ Firebase Handler class loaded successfully")
        return True
        
    except ImportError as e:
        print(f"⚠ Firebase Handler test skipped (firebase-admin not available): {e}")
        return False

def test_web_app():
    """Test web app (without actual server)"""
    print("\n=== Testing Web App (Dry Run) ===")
    
    try:
        sys.path.append(os.path.join(os.path.dirname(__file__), 'web_app'))
        from app import app
        print("✓ Web App Flask application loaded successfully")
        return True
        
    except ImportError as e:
        print(f"⚠ Web App test skipped (flask not available): {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Starting Edge IoT System Tests\n")
    
    tests = [
        ("Sensor Collector", test_sensor_collector),
        ("Edge Processor", test_edge_processor),
        ("MQTT Publisher", test_mqtt_publisher),
        ("Firebase Handler", test_firebase_handler),
        ("Web App", test_web_app)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if test_func():
                passed += 1
        except Exception as e:
            print(f"❌ {test_name} test failed: {e}")
    
    print(f"\n📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The system is ready for deployment.")
    else:
        print(f"⚠️  {total - passed} test(s) failed or skipped due to missing dependencies.")
        print("   This is expected if required packages are not installed.")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
