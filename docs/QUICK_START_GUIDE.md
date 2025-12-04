# Quick Start Guide - Edge IoT Project

## 🚀 **Step-by-Step Commands**

### **Option 1: Instant Demo (Recommended - No Setup Required)**
Open your Command Prompt and run these commands:

```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
start standalone_dashboard.html
```

**What happens:**
- Opens the dashboard in your browser immediately
- Shows real-time charts and data
- No Python or Firebase setup needed

---

### **Option 2: Full System (3-Terminal Setup)**

#### **Terminal 1: Cloud Handler**
```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
python cloud/firebase_handler.py
```

#### **Terminal 2: Edge Node**
```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
python edge_node/mqtt_publisher.py
```

#### **Terminal 3: Web Dashboard**
```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
python web_app/app.py
```

**Then open:** http://localhost:5000

---

### **Option 3: Automated Test (One Command)**
```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
TEST_NOW.bat
```

---

## 📋 **What You Should See**

### **Instant Demo (Option 1):**
- Browser opens with dashboard
- Charts showing temperature and moisture
- Live data updates every 2 seconds
- Alert system working

### **Full System (Option 2):**
- **Terminal 1**: "Firebase initialized successfully"
- **Terminal 2**: "Transmission Data: {...}"
- **Terminal 3**: "Running on http://0.0.0.0:5000"
- **Browser**: Live dashboard at http://localhost:5000

### **Automated Test (Option 3):**
- Opens dashboard automatically
- Tests all components
- Shows success messages

---

## 🔧 **If Python Commands Don't Work**

**Don't worry! Use the standalone dashboard instead - it works perfectly without Python!**

### **Quick Fix - Use Standalone Dashboard:**
```cmd
cd "c:\Users\karth\Desktop\capstone\edge processing"
start standalone_dashboard.html
```

### **Or try these Python alternatives:**

```cmd
# Try with python3
python3 cloud/firebase_handler.py

# Or use full path (check your Python version)
C:\Users\karth\AppData\Local\Python\Python314\python.exe cloud/firebase_handler.py

# Or check Python installation
where python
python --version

# Or try direct path
py cloud/firebase_handler.py
```

### **If Python still fails:**
1. **Use standalone dashboard only** - it shows all the features!
2. **Or install Python** from https://python.org
3. **Or use the batch file** - it handles everything automatically

---

## 🎯 **Quick Verification Commands**

Test individual components:

```cmd
# Test sensor simulation
python edge_node/sensor_collector.py

# Test data processing
python edge_node/edge_processor.py

# Test web app
python web_app/app.py

# Test Firebase (if configured)
python cloud/firebase_handler.py
```

---

## 📞 **Troubleshooting**

**If nothing opens:**
1. Check you're in the right folder: `cd "c:\Users\karth\Desktop\capstone\edge processing"`
2. Try: `dir` to see if files exist
3. Try: `start standalone_dashboard.html`

**If Python fails:**
1. Try: `python --version` to check installation
2. Try: `pip install -r requirements.txt` to install dependencies
3. Use the standalone dashboard instead

**If web app doesn't start:**
1. Check port 5000 is free
2. Try: `python web_app/app.py` in a new terminal
3. Open: http://localhost:5000

---

## 🎉 **Success Indicators**

✅ **Dashboard loads with charts**
✅ **Temperature shows 25-30°C**
✅ **Moisture shows 50-60%**
✅ **Charts update every 2 seconds**
✅ **Alert system triggers for anomalies**

---

## 📝 **Copy-Paste Ready Commands**

```cmd
# Quick demo (instant)
cd "c:\Users\karth\Desktop\capstone\edge processing"
start standalone_dashboard.html

# OR Full system (3 commands in 3 terminals)
cd "c:\Users\karth\Desktop\capstone\edge processing"
python cloud/firebase_handler.py

cd "c:\Users\karth\Desktop\capstone\edge processing"
python edge_node/mqtt_publisher.py

cd "c:\Users\karth\Desktop\capstone\edge processing"
python web_app/app.py

# OR Automated test
cd "c:\Users\karth\Desktop\capstone\edge processing"
TEST_NOW.bat
```

---

**Choose Option 1 for immediate results, or Option 2 for full system demonstration!** 🚀
