@echo off
echo 🧪 Testing Edge IoT System...
echo.

echo Step 1: Opening project folder...
start "" "c:\Users\karth\Desktop\capstone\edge processing"

echo Step 2: Opening standalone dashboard (No setup required!)...
start "" "c:\Users\karth\Desktop\capstone\edge processing\standalone_dashboard.html"

echo Step 3: Testing Python components (if available)...
echo.

cd "c:\Users\karth\Desktop\capstone\edge processing"

echo Testing Sensor Collector...
python edge_node/sensor_collector.py
echo.

echo Testing Edge Processor...
python edge_node/edge_processor.py
echo.

echo Testing Web Application...
start "" http://localhost:5000
python web_app/app.py

echo.
echo 🎯 Test Complete!
echo.
echo What to check:
echo 1. Standalone dashboard opened in browser
echo 2. Charts are updating in real-time
echo 3. Alert system working (wait 30-60 seconds)
echo 4. Temperature: 25-30°C, Moisture: 50-60%
echo.
echo If Python failed, that's OK! Use standalone dashboard only.
echo.
echo Press any key to exit...
pause >nul
