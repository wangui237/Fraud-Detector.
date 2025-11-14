# 🚀 Quick Start Guide - FraudGuard

## The Issue
You're using Python 3.14, which is very new and has compatibility issues with some packages. Let me show you the **easiest way** to get this working.

## ✅ Solution: Use the Batch Files

I've created simple batch files that will handle everything for you:

### Step 1: Start Backend
```bash
# Double-click this file or run in terminal:
run_backend.bat
```

### Step 2: Start Frontend (New Terminal)
```bash
# Double-click this file or run in terminal:
run_frontend.bat
```

## 🔧 Alternative: Manual Setup

If the batch files don't work, here's the manual approach:

### Backend (Terminal 1)
```bash
cd backend
python -m pip install fastapi uvicorn pandas scikit-learn numpy
python app_simple.py
```

### Frontend (Terminal 2)
```bash
cd frontend
npm install
npm start
```

## 🎯 What You'll See

1. **Backend**: Should show "Model trained and ready!" and "Uvicorn running on http://0.0.0.0:8000"
2. **Frontend**: Should open browser to `http://localhost:3000` with the FraudGuard interface
3. **Test**: Click "Generate Random Transaction" → "Detect Fraud" to see results

## 🚨 If You Get Errors

### Python 3.14 Compatibility Issues
The warning about Pydantic V1 is just a warning - the app should still work. If it doesn't:

1. **Try Python 3.11 or 3.12** (more stable with these packages)
2. **Or ignore the warnings** - they don't break functionality

### Port Already in Use
- Backend: Change port 8000 in `app_simple.py` line 150
- Frontend: React will suggest another port automatically

### Missing Dependencies
```bash
# Install minimal requirements
python -m pip install fastapi uvicorn pandas scikit-learn numpy
```

## 🎮 Testing the App

1. **Open** `http://localhost:3000`
2. **Click** "Generate Random Transaction" 
3. **Click** "Detect Fraud"
4. **See** the risk level and confidence
5. **Click** "Model Statistics" tab to see charts

## 📊 Expected Results

- **Safe Transaction**: Green "Safe" with low probability
- **Suspicious Transaction**: Yellow "Suspicious" with medium probability  
- **High Risk Transaction**: Red "High Risk" with high probability

## 🎉 Success!

When everything works, you'll see:
- Beautiful fraud detection interface
- Real-time analysis results
- Interactive charts and statistics
- Professional risk assessment

The warnings about Python 3.14 are just compatibility notices - the core functionality will work fine!

