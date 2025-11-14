from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import joblib
import os
from typing import List, Dict, Any
import json

app = FastAPI(title="Credit Card Fraud Detector API", version="1.0.0")

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for model and data
model = None
X_train = None
X_test = None
y_train = None
y_test = None
feature_names = None

class TransactionData(BaseModel):
    Time: float
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float

class PredictionResponse(BaseModel):
    prediction: int
    probability: float
    confidence: str
    risk_level: str

def generate_sample_data():
    """Generate sample credit card transaction data for demonstration"""
    np.random.seed(42)
    n_samples = 1000
    
    # Generate synthetic data that mimics credit card transaction patterns
    data = {
        'Time': np.random.uniform(0, 172800, n_samples),  # Time in seconds
        'Amount': np.random.exponential(88, n_samples),   # Transaction amounts
    }
    
    # Generate V1-V28 features (PCA components)
    for i in range(1, 29):
        data[f'V{i}'] = np.random.normal(0, 1, n_samples)
    
    # Create class imbalance (fraud is rare)
    fraud_indices = np.random.choice(n_samples, size=int(0.01 * n_samples), replace=False)
    class_labels = [0] * n_samples  # Initialize as list
    for idx in fraud_indices:
        class_labels[idx] = 1
        # Make fraud transactions have different patterns
        data['Amount'][idx] = np.random.exponential(200, 1)[0]
        data['V1'][idx] = np.random.normal(-2, 1, 1)[0]
        data['V2'][idx] = np.random.normal(2, 1, 1)[0]
        data['V3'][idx] = np.random.normal(-1, 1, 1)[0]
    
    data['Class'] = class_labels
    return pd.DataFrame(data)

def train_model():
    """Train the fraud detection model"""
    global model, X_train, X_test, y_train, y_test, feature_names
    
    # Generate sample data
    df = generate_sample_data()
    
    # Prepare features and target
    feature_columns = [col for col in df.columns if col not in ['Class']]
    X = df[feature_columns]
    y = df['Class']
    
    feature_names = feature_columns
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train Random Forest model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight='balanced'
    )
    model.fit(X_train, y_train)
    
    return model

# Initialize model on startup
print("Training model...")
model = train_model()
print("Model trained and ready!")

@app.get("/")
async def root():
    return {"message": "Credit Card Fraud Detector API", "status": "running"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "model_loaded": model is not None}

@app.post("/predict", response_model=PredictionResponse)
async def predict_fraud(transaction: TransactionData):
    """Predict if a transaction is fraudulent"""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Convert to DataFrame
    transaction_dict = transaction.dict()
    df = pd.DataFrame([transaction_dict])
    
    # Make prediction
    prediction = model.predict(df)[0]
    probability = model.predict_proba(df)[0][1]  # Probability of fraud
    
    # Determine confidence and risk level
    if probability < 0.3:
        confidence = "Low"
        risk_level = "Safe"
    elif probability < 0.7:
        confidence = "Medium"
        risk_level = "Suspicious"
    else:
        confidence = "High"
        risk_level = "High Risk"
    
    return PredictionResponse(
        prediction=int(prediction),
        probability=float(probability),
        confidence=confidence,
        risk_level=risk_level
    )

@app.get("/stats")
async def get_model_stats():
    """Get model performance statistics"""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Make predictions on test set
    y_pred = model.predict(X_test)
    
    # Calculate metrics
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    # Get feature importance
    feature_importance = dict(zip(feature_names, model.feature_importances_))
    top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:10]
    
    return {
        "model_performance": {
            "accuracy": float(accuracy),
            "precision": float(precision),
            "recall": float(recall),
            "f1_score": float(f1)
        },
        "top_features": [{"feature": k, "importance": float(v)} for k, v in top_features],
        "total_features": len(feature_names),
        "training_samples": len(X_train),
        "test_samples": len(X_test)
    }

@app.post("/batch_predict")
async def batch_predict(transactions: List[TransactionData]):
    """Predict fraud for multiple transactions"""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Convert to DataFrame
    transaction_dicts = [t.dict() for t in transactions]
    df = pd.DataFrame(transaction_dicts)
    
    # Make predictions
    predictions = model.predict(df)
    probabilities = model.predict_proba(df)[:, 1]
    
    results = []
    for i, (pred, prob) in enumerate(zip(predictions, probabilities)):
        if prob < 0.3:
            confidence = "Low"
            risk_level = "Safe"
        elif prob < 0.7:
            confidence = "Medium"
            risk_level = "Suspicious"
        else:
            confidence = "High"
            risk_level = "High Risk"
        
        results.append({
            "transaction_id": i,
            "prediction": int(pred),
            "probability": float(prob),
            "confidence": confidence,
            "risk_level": risk_level
        })
    
    return {"results": results, "total_transactions": len(transactions)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

