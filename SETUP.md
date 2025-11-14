# FraudGuard Setup Instructions

This guide will help you set up and run the Credit Card Fraud Detection system.

## Prerequisites

- Python 3.8+ 
- Node.js 16+ and npm
- Git (optional)

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Run the FastAPI server
python app.py
```

The backend will be available at `http://localhost:8000`

### 2. Frontend Setup

```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install Node.js dependencies
npm install

# Start the React development server
npm start
```

The frontend will be available at `http://localhost:3000`

## Detailed Setup

### Backend (Python + FastAPI)

The backend provides a REST API for fraud detection with the following features:

- **Real-time fraud prediction** using Random Forest classifier
- **Model performance metrics** and statistics
- **Batch prediction** for multiple transactions
- **CORS enabled** for frontend communication

#### API Endpoints:

- `GET /` - API status
- `GET /health` - Health check
- `POST /predict` - Single transaction prediction
- `GET /stats` - Model performance statistics
- `POST /batch_predict` - Multiple transaction predictions

#### Key Features:

- **Machine Learning Model**: Random Forest with balanced class weights
- **Synthetic Data Generation**: Creates realistic credit card transaction data
- **Feature Engineering**: 28 PCA components (V1-V28) plus Time and Amount
- **Performance Metrics**: Accuracy, Precision, Recall, F1-Score
- **Feature Importance**: Top 10 most important features for fraud detection

### Frontend (React + TypeScript)

The frontend provides a beautiful, modern interface with:

- **Transaction Form**: Input transaction details for fraud analysis
- **Real-time Results**: Instant fraud detection with confidence levels
- **Model Statistics**: Performance metrics and feature importance
- **Responsive Design**: Works on desktop and mobile devices
- **Interactive Charts**: Data visualization using Recharts

#### Key Components:

- **TransactionForm**: Input form with random transaction generator
- **PredictionResult**: Displays fraud analysis with risk levels
- **ModelStats**: Shows model performance and feature importance
- **Header**: Navigation and branding

## Usage

### 1. Single Transaction Analysis

1. Open the application at `http://localhost:3000`
2. Fill in transaction details (Time, Amount, and PCA features V1-V28)
3. Click "Generate Random Transaction" for demo data
4. Click "Detect Fraud" to analyze the transaction
5. View the results with risk level and confidence

### 2. Model Statistics

1. Click on "Model Statistics" tab
2. View performance metrics (Accuracy, Precision, Recall, F1-Score)
3. Explore feature importance rankings
4. Analyze data distribution charts

### 3. API Testing

You can test the API directly using curl or Postman:

```bash
# Health check
curl http://localhost:8000/health

# Get model statistics
curl http://localhost:8000/stats

# Predict fraud (example)
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "Time": 0,
    "Amount": 149.62,
    "V1": -1.359807134,
    "V2": -0.072781173,
    "V3": 2.536346738,
    "V4": 1.378155224,
    "V5": -0.338261018,
    "V6": 0.462387778,
    "V7": 0.239598554,
    "V8": 0.098697901,
    "V9": 0.36378697,
    "V10": 0.090794172,
    "V11": -0.551599533,
    "V12": -0.617800856,
    "V13": -0.991389847,
    "V14": -0.311169354,
    "V15": 1.468176972,
    "V16": -0.470400525,
    "V17": 0.207971242,
    "V18": 0.02579058,
    "V19": 0.40399396,
    "V20": 0.251412098,
    "V21": -0.018306778,
    "V22": 0.277837576,
    "V23": -0.11047391,
    "V24": 0.066928075,
    "V25": 0.128539358,
    "V26": -0.189114844,
    "V27": 0.133558377,
    "V28": -0.021053053
  }'
```

## Troubleshooting

### Backend Issues

1. **Port 8000 already in use**: Change the port in `app.py` (line 150)
2. **Python dependencies not found**: Run `pip install -r requirements.txt`
3. **Model not loading**: Check console for error messages

### Frontend Issues

1. **Port 3000 already in use**: React will automatically suggest another port
2. **API connection failed**: Ensure backend is running on port 8000
3. **Build errors**: Run `npm install` to ensure all dependencies are installed

### Common Solutions

1. **CORS errors**: Backend has CORS enabled for localhost:3000
2. **Network issues**: Check firewall settings and port availability
3. **Dependency conflicts**: Use virtual environments for Python

## Development

### Adding New Features

1. **Backend**: Add new endpoints in `app.py`
2. **Frontend**: Create new components in `src/components/`
3. **API Integration**: Update `src/services/api.ts`

### Customizing the Model

1. **Change Algorithm**: Modify the model in `train_model()` function
2. **Add Features**: Update the feature generation in `generate_sample_data()`
3. **Tune Parameters**: Adjust Random Forest hyperparameters

## Production Deployment

### Backend Deployment

1. Use a production WSGI server (Gunicorn)
2. Set up environment variables
3. Configure reverse proxy (Nginx)

### Frontend Deployment

1. Build the production bundle: `npm run build`
2. Serve static files with a web server
3. Configure API endpoints for production

## Support

For issues and questions:
1. Check the console logs for error messages
2. Verify all dependencies are installed
3. Ensure both backend and frontend are running
4. Check network connectivity between services

## License

MIT License - Feel free to use and modify for your projects.

