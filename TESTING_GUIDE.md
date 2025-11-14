# FraudGuard Testing Guide

This guide will walk you through running and testing the credit card fraud detection system.

## 🚀 Quick Start (3 Steps)

### Step 1: Start the Backend
```bash
# Open Command Prompt or PowerShell
cd "C:\Users\Ryan\Desktop\fraud detector\backend"
pip install -r requirements.txt
python app.py
```

**Expected Output:**
```
INFO:     Started server process [1234]
INFO:     Waiting for application startup.
Model trained and ready!
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Start the Frontend (New Terminal)
```bash
# Open a NEW Command Prompt or PowerShell
cd "C:\Users\Ryan\Desktop\fraud detector\frontend"
npm install
npm start
```

**Expected Output:**
```
Compiled successfully!
You can now view fraud-detector-frontend in the browser.
Local:            http://localhost:3000
```

### Step 3: Test the Application
1. Open your browser and go to `http://localhost:3000`
2. You should see the FraudGuard interface

## 🧪 Testing Scenarios

### Test 1: Basic Functionality
1. **Open the app** at `http://localhost:3000`
2. **Click "Generate Random Transaction"** to populate the form
3. **Click "Detect Fraud"** to analyze the transaction
4. **Verify results** show risk level and confidence

### Test 2: API Health Check
```bash
# Test backend is running
curl http://localhost:8000/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "model_loaded": true
}
```

### Test 3: Direct API Testing
```bash
# Test fraud prediction API
curl -X POST http://localhost:8000/predict ^
  -H "Content-Type: application/json" ^
  -d "{\"Time\": 0, \"Amount\": 100, \"V1\": -1.5, \"V2\": 0.5, \"V3\": 1.2, \"V4\": -0.8, \"V5\": 0.3, \"V6\": -0.5, \"V7\": 0.8, \"V8\": -0.2, \"V9\": 0.4, \"V10\": -0.6, \"V11\": 0.7, \"V12\": -0.3, \"V13\": 0.9, \"V14\": -0.4, \"V15\": 0.6, \"V16\": -0.7, \"V17\": 0.2, \"V18\": -0.8, \"V19\": 0.5, \"V20\": -0.1, \"V21\": 0.3, \"V22\": -0.9, \"V23\": 0.4, \"V24\": -0.2, \"V25\": 0.6, \"V26\": -0.5, \"V27\": 0.8, \"V28\": -0.3}"
```

### Test 4: Model Statistics
```bash
# Get model performance metrics
curl http://localhost:8000/stats
```

## 🎯 Frontend Testing Checklist

### ✅ Interface Tests
- [ ] Header displays "FraudGuard" with icons
- [ ] Navigation tabs work (Fraud Detection / Model Statistics)
- [ ] Transaction form loads with all fields
- [ ] "Generate Random Transaction" button works
- [ ] "Detect Fraud" button triggers analysis
- [ ] Results display with risk level and confidence
- [ ] Model Statistics tab shows charts and metrics

### ✅ Functionality Tests
- [ ] Form validation works
- [ ] Loading states display during analysis
- [ ] Error handling works (try with backend stopped)
- [ ] Random data generation populates all fields
- [ ] Risk level colors change based on prediction
- [ ] Charts render in Model Statistics tab

## 🔧 Troubleshooting

### Backend Issues

**Problem: "Module not found" errors**
```bash
# Solution: Install dependencies
cd backend
pip install -r requirements.txt
```

**Problem: "Port 8000 already in use"**
```bash
# Solution: Kill process using port 8000
netstat -ano | findstr :8000
taskkill /PID <PID_NUMBER> /F
```

**Problem: "Model not loaded"**
- Check console for error messages
- Ensure all dependencies are installed
- Restart the backend server

### Frontend Issues

**Problem: "npm command not found"**
```bash
# Solution: Install Node.js from https://nodejs.org
# Then run:
npm install
```

**Problem: "Port 3000 already in use"**
- React will automatically suggest another port (e.g., 3001)
- Or kill the process using port 3000

**Problem: "API connection failed"**
- Ensure backend is running on port 8000
- Check browser console for CORS errors
- Verify both services are running

## 📊 Expected Results

### Successful Backend Startup
```
INFO:     Started server process [1234]
INFO:     Waiting for application startup.
Model trained and ready!
INFO:     Application startup complete.
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Successful Frontend Startup
```
Compiled successfully!

You can now view fraud-detector-frontend in the browser.

  Local:            http://localhost:3000
  On Your Network:  http://192.168.1.100:3000
```

### Sample API Response
```json
{
  "prediction": 0,
  "probability": 0.15,
  "confidence": "Low",
  "risk_level": "Safe"
}
```

## 🎮 Interactive Testing

### Test Different Scenarios

1. **Safe Transaction**: Use random generator (usually safe)
2. **Suspicious Transaction**: Manually enter high amount (>$500)
3. **High Risk Transaction**: Enter negative V1 values and high amounts

### Test Model Statistics
1. Click "Model Statistics" tab
2. Verify charts load correctly
3. Check feature importance rankings
4. Confirm performance metrics display

## 🚨 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Backend won't start | Check Python version (3.8+), install dependencies |
| Frontend won't start | Check Node.js version (16+), run `npm install` |
| API connection failed | Ensure backend is running, check ports |
| Charts not loading | Check browser console, ensure Recharts is installed |
| CORS errors | Backend has CORS enabled for localhost:3000 |

## 📈 Performance Testing

### Load Testing
```bash
# Test multiple requests
for /L %i in (1,1,10) do curl -X POST http://localhost:8000/predict -H "Content-Type: application/json" -d "{\"Time\": 0, \"Amount\": 100, \"V1\": -1.5, \"V2\": 0.5, \"V3\": 1.2, \"V4\": -0.8, \"V5\": 0.3, \"V6\": -0.5, \"V7\": 0.8, \"V8\": -0.2, \"V9\": 0.4, \"V10\": -0.6, \"V11\": 0.7, \"V12\": -0.3, \"V13\": 0.9, \"V14\": -0.4, \"V15\": 0.6, \"V16\": -0.7, \"V17\": 0.2, \"V18\": -0.8, \"V19\": 0.5, \"V20\": -0.1, \"V21\": 0.3, \"V22\": -0.9, \"V23\": 0.4, \"V24\": -0.2, \"V25\": 0.6, \"V26\": -0.5, \"V27\": 0.8, \"V28\": -0.3}"
```

## ✅ Success Indicators

You'll know everything is working when:

1. ✅ Backend shows "Model trained and ready!"
2. ✅ Frontend compiles without errors
3. ✅ Browser opens to `http://localhost:3000`
4. ✅ You can generate random transactions
5. ✅ Fraud detection returns results
6. ✅ Model statistics show charts
7. ✅ No console errors in browser
8. ✅ API responds to health checks

## 🎯 Next Steps

Once everything is working:

1. **Explore the Interface**: Try different transaction amounts and values
2. **Check Model Stats**: View performance metrics and feature importance
3. **Test Edge Cases**: Try extreme values to see how the model responds
4. **Customize**: Modify the model parameters or add new features

The system is now ready for fraud detection! 🚀

