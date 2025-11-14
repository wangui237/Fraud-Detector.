from fastapi import FastAPI, HTTPException, BackgroundTasks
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
import io
import traceback
import sys
import json
import subprocess
import shutil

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
    data['Class'] = [0] * n_samples  # Initialize as list
    for idx in fraud_indices:
        data['Class'][idx] = 1
        # Make fraud transactions have different patterns
        data['Amount'][idx] = np.random.exponential(200, 1)[0]
        data['V1'][idx] = np.random.normal(-2, 1, 1)[0]
        data['V2'][idx] = np.random.normal(2, 1, 1)[0]
        data['V3'][idx] = np.random.normal(-1, 1, 1)[0]
    
    return pd.DataFrame(data)


def try_load_kaggle_dataset(project_root: str):
    """Try to load a local kaggle_creditcard_dataset.csv or download via Kaggle API/CLI.
    Returns a DataFrame or None on failure.
    """
    dataset_filename = os.path.join(project_root, 'kaggle_creditcard_dataset.csv')
    # If file already exists, load it
    if os.path.exists(dataset_filename):
        try:
            # Read file in a tolerant way: replace undecodable characters so parsing can continue
            with open(dataset_filename, 'r', encoding='utf-8', errors='replace') as fh:
                content = fh.read()
            df = pd.read_csv(io.StringIO(content))
            print(f"\u2705 Loaded existing Kaggle dataset from {dataset_filename}")
            return df
        except Exception as e:
            print(f"Failed to read {dataset_filename}: {e}")

    # Try Kaggle API (python package)
    try:
        from kaggle.api.kaggle_api_extended import KaggleApi
        api = KaggleApi()
        api.authenticate()
        print("\ud83d\udd04 Downloading dataset with Kaggle API...")
        # dataset: mlg-ulb/creditcardfraud -> contains 'creditcard.csv'
        download_path = project_root
        api.dataset_download_file('mlg-ulb/creditcardfraud', file_name='creditcard.csv', path=download_path, unzip=True)
        src = os.path.join(download_path, 'creditcard.csv')
        if os.path.exists(src):
            shutil.move(src, dataset_filename)
            try:
                with open(dataset_filename, 'r', encoding='utf-8', errors='replace') as fh:
                    content = fh.read()
                df = pd.read_csv(io.StringIO(content))
                print(f"\u2705 Kaggle dataset downloaded and saved to {dataset_filename}")
                return df
            except Exception as e:
                print(f"Downloaded dataset present but failed to parse: {e}")
    except Exception as e:
        print(f"Kaggle API download failed or not available: {e}")

    # Fallback: try calling `kaggle` CLI if installed
    try:
        print("\ud83d\udce1 Trying kaggle CLI as fallback...")
        cmd = ['kaggle', 'datasets', 'download', '-d', 'mlg-ulb/creditcardfraud', '-f', 'creditcard.csv', '-p', project_root, '--unzip']
        subprocess.run(cmd, check=True)
        src = os.path.join(project_root, 'creditcard.csv')
        if os.path.exists(src):
            shutil.move(src, dataset_filename)
            try:
                with open(dataset_filename, 'r', encoding='utf-8', errors='replace') as fh:
                    content = fh.read()
                df = pd.read_csv(io.StringIO(content))
                print(f"\u2705 Kaggle dataset downloaded via CLI and saved to {dataset_filename}")
                return df
            except Exception as e:
                print(f"Downloaded dataset present but failed to parse: {e}")
    except Exception as e:
        print(f"kaggle CLI download failed or not available: {e}")

    print("\u26a0 Kaggle dataset not available locally and automatic download failed.")
    return None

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


### Transaction generators used by the frontend auto-scanner buttons ###
import random

def generate_suspicious_transaction():
    """Generate a transaction that's likely to be suspicious or fraudulent"""
    transaction_types = [
        "high_amount_fraud",
        "unusual_time_fraud",
        "pattern_fraud",
        "mixed_risk_fraud"
    ]
    transaction_type = random.choice(transaction_types)
    if transaction_type == "high_amount_fraud":
        return {
            'Time': random.uniform(0, 172792),
            'Amount': random.uniform(1000, 3000),
            **{f'V{i}': random.gauss(-1.0 if i % 2 == 0 else 1.0, 0.8) for i in range(1,29)}
        }
    if transaction_type == "unusual_time_fraud":
        return {
            'Time': random.uniform(0, 3600) if random.random() < 0.5 else random.uniform(86400, 172792),
            'Amount': random.uniform(500, 1500),
            **{f'V{i}': random.gauss(1.0 if i % 3 == 0 else -1.0, 0.8) for i in range(1,29)}
        }
    if transaction_type == "pattern_fraud":
        return {
            'Time': random.uniform(0, 172792),
            'Amount': random.uniform(800, 2000),
            **{f'V{i}': random.gauss(-2.0 if i in (1,3,12,14,16,17) else 1.5, 0.8) for i in range(1,29)}
        }
    # mixed
    return {
        'Time': random.uniform(0, 172792),
        'Amount': random.uniform(300, 1200),
        **{f'V{i}': random.gauss(-0.8 if i % 5 == 0 else 0.6, 0.8) for i in range(1,29)}
    }

def generate_normal_transaction():
    """Generate a normal, legitimate transaction"""
    return {
        'Time': random.uniform(3600, 86400),
        'Amount': random.uniform(20, 200),
        **{f'V{i}': random.gauss(0, 0.5) for i in range(1,29)}
    }


@app.get('/generate-suspicious')
async def api_generate_suspicious():
    return {"transaction": generate_suspicious_transaction(), "type": "suspicious"}


@app.get('/generate-normal')
async def api_generate_normal():
    return {"transaction": generate_normal_transaction(), "type": "normal"}

@app.on_event("startup")
async def startup_event():
    """Initialize the model on startup"""
    global model
    # Try to load a real Kaggle dataset from repo root, otherwise fall back to synthetic data
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    kaggle_df = try_load_kaggle_dataset(project_root)
    if kaggle_df is not None:
        try:
            print("\u2728 Training model on Kaggle dataset...")
            # Prepare features and train on kaggle_df
            feature_columns = [col for col in kaggle_df.columns if col not in ['Class']]
            X = kaggle_df[feature_columns]
            y = kaggle_df['Class']
            feature_names_local = feature_columns
            X_train_local, X_test_local, y_train_local, y_test_local = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
            from sklearn.ensemble import RandomForestClassifier
            m = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
            m.fit(X_train_local, y_train_local)
            model = m
            # Assign global test/train for stats endpoint
            globals()['X_train'] = X_train_local
            globals()['X_test'] = X_test_local
            globals()['y_train'] = y_train_local
            globals()['y_test'] = y_test_local
            globals()['feature_names'] = feature_names_local
            print("\u2705 Model trained on Kaggle dataset and ready!")
            return
        except Exception as e:
            print(f"Failed to train on Kaggle dataset: {e}")

    # Fall back to internal synthetic training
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

    # Ensure columns are in the same order as the model was trained on
    try:
        if feature_names is not None:
            missing = [f for f in feature_names if f not in df.columns]
            if missing:
                # Fill any missing features with zeros
                for m in missing:
                    df[m] = 0
            # Reorder columns to match training
            df = df[feature_names]

        # Make prediction
        prediction = model.predict(df)[0]
        probability = model.predict_proba(df)[0][1]  # Probability of fraud
    except Exception:
        # Log full traceback for debugging
        print("Error during prediction:", file=sys.stderr)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Prediction failed on server")
    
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


@app.get('/model_info')
async def model_info():
    """Return current model state and expected feature names for debugging."""
    return {
        'model_loaded': model is not None,
        'feature_names': feature_names,
        'num_features': len(feature_names) if feature_names is not None else 0
    }

@app.post("/batch_predict")
async def batch_predict(transactions: List[TransactionData]):
    """Predict fraud for multiple transactions"""
    if model is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Convert to DataFrame
    transaction_dicts = [t.dict() for t in transactions]
    df = pd.DataFrame(transaction_dicts)

    # Ensure same feature ordering as training
    try:
        if feature_names is not None:
            missing = [f for f in feature_names if f not in df.columns]
            if missing:
                for m in missing:
                    df[m] = 0
            df = df[feature_names]

        # Make predictions
        predictions = model.predict(df)
        probabilities = model.predict_proba(df)[:, 1]
    except Exception:
        print("Error during batch prediction:", file=sys.stderr)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail="Batch prediction failed on server")
    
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


@app.post('/download_kaggle')
async def download_kaggle_endpoint(background_tasks: BackgroundTasks):
    """Trigger Kaggle dataset download in the background (uses scripts/fetch_kaggle.py)."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    script_path = os.path.join(project_root, 'scripts', 'fetch_kaggle.py')
    if not os.path.exists(script_path):
        raise HTTPException(status_code=500, detail='fetch_kaggle.py not found')

    def run_fetch():
        try:
            subprocess.run(["python", script_path], check=True)
        except Exception as e:
            print(f"fetch_kaggle.py failed: {e}")

    background_tasks.add_task(run_fetch)
    return {"status": "started", "message": "Kaggle download started in background"}


@app.post('/retrain')
async def retrain_endpoint(background_tasks: BackgroundTasks):
    """Trigger retraining of the model using the local kaggle dataset (if present) in a background task."""
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dataset_filename = os.path.join(project_root, 'kaggle_creditcard_dataset.csv')

    if not os.path.exists(dataset_filename):
        raise HTTPException(status_code=404, detail='Kaggle dataset not found. Please download it first.')

    def do_retrain():
        global model, X_train, X_test, y_train, y_test, feature_names
        try:
            # Load dataset tolerant to encoding issues
            with open(dataset_filename, 'r', encoding='utf-8', errors='replace') as fh:
                content = fh.read()
            kaggle_df = pd.read_csv(io.StringIO(content))

            feature_columns = [col for col in kaggle_df.columns if col not in ['Class']]
            X = kaggle_df[feature_columns]
            y = kaggle_df['Class']

            X_train_local, X_test_local, y_train_local, y_test_local = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
            m = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
            m.fit(X_train_local, y_train_local)

            # publish globals
            model = m
            X_train = X_train_local
            X_test = X_test_local
            y_train = y_train_local
            y_test = y_test_local
            feature_names = feature_columns
            print("\u2705 Model retrained on Kaggle dataset and ready!")
        except Exception as e:
            print(f"Retrain failed: {e}")
            traceback.print_exc()

    background_tasks.add_task(do_retrain)
    return {"status": "retrain_started", "message": "Retraining started in background"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

