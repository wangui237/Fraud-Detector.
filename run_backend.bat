@echo off
echo Starting FraudGuard Backend...
cd backend
echo Installing Python dependencies...
pip install -r requirements.txt
echo Starting FastAPI server on http://localhost:8000
python app.py
pause

