# Credit Card Fraud Detector

A modern web application for detecting credit card fraud using machine learning. Built with React frontend and Python backend.

## Features

- 🎯 Real-time fraud detection
- 📊 Beautiful data visualization
- 🔍 Transaction analysis
- 📈 Model performance metrics
- 🎨 Modern, responsive UI

## Tech Stack

- **Frontend**: React, TypeScript, Tailwind CSS, Chart.js
- **Backend**: Python, FastAPI, scikit-learn, pandas
- **ML Model**: Random Forest Classifier
- **Dataset**: Credit Card Fraud Detection from Kaggle

## Quick Start

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
python app.py
```

### Using the real Kaggle dataset

If you want the backend to use the real Kaggle credit card dataset, follow these steps:

1. Install the Kaggle CLI and set up credentials:

```powershell
pip install kaggle
# Place your kaggle.json at %USERPROFILE%\.kaggle\kaggle.json or set KAGGLE_USERNAME and KAGGLE_KEY env vars
```

2. From the project root run the helper script to download the dataset into `data/`:

```powershell
python scripts\fetch_kaggle.py --download
```

3. Start the backend. On startup the backend will prefer `data/kaggle_creditcard_dataset.csv` if present and train the model on it.

Alternatively you can trigger a server-side download (if the server has kaggle credentials) by calling the endpoint POST /download_kaggle.


### Frontend Setup
```bash
cd frontend
npm install
npm start
```

## Project Structure

```
fraud-detector/
├── backend/          # Python FastAPI backend
├── frontend/         # React TypeScript frontend
├── data/            # Sample datasets
└── README.md        # This file
```

## API Endpoints

- `POST /predict` - Predict fraud probability
- `GET /stats` - Get model statistics
- `POST /upload` - Upload CSV for batch prediction

## License

MIT License

