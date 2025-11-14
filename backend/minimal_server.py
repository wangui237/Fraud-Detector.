#!/usr/bin/env python3
"""
Minimal fraud detection server using only built-in libraries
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

def generate_data():
    """Generate sample data"""
    np.random.seed(42)
    n_samples = 1000
    
    data = {
        'Time': np.random.uniform(0, 172800, n_samples),
        'Amount': np.random.exponential(88, n_samples),
    }
    
    for i in range(1, 29):
        data[f'V{i}'] = np.random.normal(0, 1, n_samples)
    
    fraud_indices = np.random.choice(n_samples, size=int(0.01 * n_samples), replace=False)
    class_labels = [0] * n_samples
    for idx in fraud_indices:
        class_labels[idx] = 1
        data['Amount'][idx] = np.random.exponential(200, 1)[0]
        data['V1'][idx] = np.random.normal(-2, 1, 1)[0]
        data['V2'][idx] = np.random.normal(2, 1, 1)[0]
        data['V3'][idx] = np.random.normal(-1, 1, 1)[0]
    
    data['Class'] = class_labels
    return pd.DataFrame(data)

def train_model():
    """Train the model"""
    global model, X_test, y_test
    
    print("🔄 Training model...")
    df = generate_data()
    
    feature_columns = [col for col in df.columns if col not in ['Class']]
    X = df[feature_columns]
    y = df['Class']
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    model.fit(X_train, y_train)
    
    print("✅ Model trained!")
    return model

class FraudDetectionHandler(http.server.BaseHTTPRequestHandler):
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
            response = {"message": "Credit Card Fraud Detector API", "status": "running"}
            self.wfile.write(json.dumps(response).encode())
        elif self.path == '/stats':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
            y_pred = model.predict(X_test)
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred)
            recall = recall_score(y_test, y_pred)
            f1 = f1_score(y_test, y_pred)
            
            feature_importance = dict(zip(X_test.columns, model.feature_importances_))
            top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:10]
            
            response = {
                "model_performance": {
                    "accuracy": float(accuracy),
                    "precision": float(precision),
                    "recall": float(recall),
                    "f1_score": float(f1)
                },
                "top_features": [{"feature": k, "importance": float(v)} for k, v in top_features],
                "total_features": len(X_test.columns),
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
            
            # Determine risk level
            if probability < 0.3:
                confidence = "Low"
                risk_level = "Safe"
            elif probability < 0.7:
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

def start_server():
    """Start the HTTP server"""
    print("🚀 Starting FraudGuard Backend...")
    
    # Train model
    train_model()
    
    # Start server
    PORT = 8000
    with socketserver.TCPServer(("", PORT), FraudDetectionHandler) as httpd:
        print(f"🌐 Server running on http://localhost:{PORT}")
        print("✅ Backend is ready!")
        httpd.serve_forever()

if __name__ == "__main__":
    start_server()

