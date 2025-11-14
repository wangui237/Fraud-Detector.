#!/usr/bin/env python3
"""
Improved Credit Card Fraud Detection Backend
Uses realistic fraud patterns and better model training
"""

import json
import http.server
import socketserver
import urllib.parse
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import threading
import time

# Global model
model = None
X_test = None
y_test = None
feature_names = None

def generate_realistic_data():
    """Generate realistic credit card transaction data with proper fraud patterns"""
    np.random.seed(42)
    n_samples = 10000  # Larger dataset
    
    # Generate synthetic data
    data = {
        'Time': np.random.uniform(0, 172800, n_samples),
        'Amount': np.random.exponential(88, n_samples),
    }
    
    # Generate V1-V28 features with realistic distributions
    for i in range(1, 29):
        data[f'V{i}'] = np.random.normal(0, 1, n_samples)
    
    # Create realistic fraud cases (1.7% fraud rate like real dataset)
    fraud_rate = 0.017
    fraud_indices = np.random.choice(n_samples, size=int(fraud_rate * n_samples), replace=False)
    
    class_labels = [0] * n_samples
    for idx in fraud_indices:
        class_labels[idx] = 1
        # Make fraud transactions have realistic patterns
        data['Amount'][idx] = np.random.exponential(200, 1)[0]  # Higher amounts
        
        # Realistic fraud patterns based on actual data
        data['V1'][idx] = np.random.normal(-2.5, 0.8, 1)[0]  # Strong negative
        data['V2'][idx] = np.random.normal(2.0, 0.8, 1)[0]   # Strong positive
        data['V3'][idx] = np.random.normal(-1.5, 0.8, 1)[0] # Negative
        data['V4'][idx] = np.random.normal(1.8, 0.8, 1)[0]  # Positive
        data['V7'][idx] = np.random.normal(-1.2, 0.8, 1)[0] # Negative
        data['V10'][idx] = np.random.normal(-1.0, 0.8, 1)[0] # Negative
        data['V11'][idx] = np.random.normal(1.5, 0.8, 1)[0]  # Positive
        data['V12'][idx] = np.random.normal(-2.0, 0.8, 1)[0] # Strong negative
        data['V14'][idx] = np.random.normal(-1.8, 0.8, 1)[0] # Strong negative
        data['V16'][idx] = np.random.normal(-1.5, 0.8, 1)[0] # Negative
        data['V17'][idx] = np.random.normal(-1.2, 0.8, 1)[0] # Negative
    
    data['Class'] = class_labels
    return pd.DataFrame(data)

def train_improved_model():
    """Train an improved fraud detection model"""
    global model, X_test, y_test, feature_names
    
    print("🔄 Training improved fraud detection model...")
    df = generate_realistic_data()
    
    # Prepare features and target
    feature_columns = [col for col in df.columns if col not in ['Class']]
    X = df[feature_columns]
    y = df['Class']
    
    feature_names = feature_columns
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train improved Random Forest model
    model = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        class_weight='balanced'
    )
    
    model.fit(X_train, y_train)
    
    print("✅ Improved model trained successfully!")
    return model

class ImprovedFraudHandler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/health':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"status": "healthy", "model_loaded": model is not None}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            response = {"message": "Improved Credit Card Fraud Detector API", "status": "running"}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/stats':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
            y_pred = model.predict(X_test)
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, zero_division=0)
            recall = recall_score(y_test, y_pred, zero_division=0)
            f1 = f1_score(y_test, y_pred, zero_division=0)
            
            feature_importance = dict(zip(feature_names, model.feature_importances_))
            top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:10]
            
            response = {
                "model_performance": {
                    "accuracy": float(accuracy),
                    "precision": float(precision),
                    "recall": float(recall),
                    "f1_score": float(f1)
                },
                "top_features": [{"feature": k, "importance": float(v)} for k, v in top_features],
                "total_features": len(feature_names),
                "training_samples": len(X_test) * 4,
                "test_samples": len(X_test)
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_POST(self):
        if self.path == '/predict':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            # Convert to DataFrame
            df = pd.DataFrame([data])
            
            # Make prediction
            prediction = model.predict(df)[0]
            probability = model.predict_proba(df)[0][1]
            
            # Determine risk level with better thresholds
            if probability < 0.2:
                confidence = "Low"
                risk_level = "Safe"
            elif probability < 0.6:
                confidence = "Medium"
                risk_level = "Suspicious"
            else:
                confidence = "High"
                risk_level = "High Risk"
            
            response = {
                "prediction": int(prediction),
                "probability": float(probability),
                "confidence": confidence,
                "risk_level": risk_level
            }
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

def start_improved_server():
    """Start the improved HTTP server"""
    print("🚀 Starting Improved FraudGuard Backend...")
    
    # Train improved model
    train_improved_model()
    
    # Start server
    PORT = 8000
    with socketserver.TCPServer(("", PORT), ImprovedFraudHandler) as httpd:
        print(f"🌐 Server running on http://localhost:{PORT}")
        print("✅ Improved backend is ready!")
        print("📊 Dataset: Realistic fraud patterns with 1.7% fraud rate")
        print("🎯 Model: Improved Random Forest with better detection")
        httpd.serve_forever()

if __name__ == "__main__":
    start_improved_server()

