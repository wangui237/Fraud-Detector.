#!/usr/bin/env python3
"""
Test the fraud detection system directly
"""

import sys
import os
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

def generate_sample_data():
    """Generate sample credit card transaction data"""
    np.random.seed(42)
    n_samples = 1000
    
    # Generate synthetic data
    data = {
        'Time': np.random.uniform(0, 172800, n_samples),  # Time in seconds
        'Amount': np.random.exponential(88, n_samples),   # Transaction amounts
    }
    
    # Generate V1-V28 features (PCA components)
    for i in range(1, 29):
        data[f'V{i}'] = np.random.normal(0, 1, n_samples)
    
    # Create fraud cases (1% of transactions)
    fraud_indices = np.random.choice(n_samples, size=int(0.01 * n_samples), replace=False)
    class_labels = [0] * n_samples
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
    print("🔄 Generating training data...")
    df = generate_sample_data()
    
    # Prepare features and target
    feature_columns = [col for col in df.columns if col not in ['Class']]
    X = df[feature_columns]
    y = df['Class']
    
    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # Train Random Forest model
    print("🔄 Training Random Forest model...")
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42,
        class_weight='balanced'
    )
    model.fit(X_train, y_train)
    
    print("✅ Model trained successfully!")
    return model, X_test, y_test

def predict_fraud(model, transaction_data):
    """Predict if a transaction is fraudulent"""
    # Convert to DataFrame
    df = pd.DataFrame([transaction_data])
    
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
    
    return {
        "prediction": int(prediction),
        "probability": float(probability),
        "confidence": confidence,
        "risk_level": risk_level
    }

def test_fraud_detector():
    """Test the fraud detection system"""
    print("🚀 Testing Credit Card Fraud Detector")
    print("=" * 50)
    
    # Train model
    model, X_test, y_test = train_model()
    
    # Test 1: Safe Transaction
    print("\n🧪 Test 1: Safe Transaction")
    safe_transaction = {
        'Time': 0,
        'Amount': 50.0,
        'V1': 0.5, 'V2': -0.3, 'V3': 0.8, 'V4': -0.2, 'V5': 0.4,
        'V6': -0.1, 'V7': 0.6, 'V8': -0.4, 'V9': 0.3, 'V10': -0.2,
        'V11': 0.5, 'V12': -0.3, 'V13': 0.7, 'V14': -0.1, 'V15': 0.4,
        'V16': -0.2, 'V17': 0.6, 'V18': -0.3, 'V19': 0.5, 'V20': -0.1,
        'V21': 0.4, 'V22': -0.2, 'V23': 0.6, 'V24': -0.3, 'V25': 0.5,
        'V26': -0.1, 'V27': 0.4, 'V28': -0.2
    }
    
    result = predict_fraud(model, safe_transaction)
    print(f"   Amount: ${safe_transaction['Amount']}")
    print(f"   Prediction: {'Fraud' if result['prediction'] == 1 else 'Legitimate'}")
    print(f"   Risk Level: {result['risk_level']}")
    print(f"   Probability: {result['probability']:.3f}")
    print(f"   Confidence: {result['confidence']}")
    
    # Test 2: Suspicious Transaction
    print("\n🧪 Test 2: Suspicious Transaction")
    suspicious_transaction = {
        'Time': 0,
        'Amount': 500.0,  # High amount
        'V1': -1.5, 'V2': 1.2, 'V3': -0.8, 'V4': 0.9, 'V5': -0.6,
        'V6': 0.7, 'V7': -0.5, 'V8': 0.8, 'V9': -0.4, 'V10': 0.6,
        'V11': -0.3, 'V12': 0.5, 'V13': -0.7, 'V14': 0.4, 'V15': -0.6,
        'V16': 0.3, 'V17': -0.5, 'V18': 0.7, 'V19': -0.4, 'V20': 0.6,
        'V21': -0.3, 'V22': 0.5, 'V23': -0.7, 'V24': 0.4, 'V25': -0.6,
        'V26': 0.3, 'V27': -0.5, 'V28': 0.7
    }
    
    result = predict_fraud(model, suspicious_transaction)
    print(f"   Amount: ${suspicious_transaction['Amount']}")
    print(f"   Prediction: {'Fraud' if result['prediction'] == 1 else 'Legitimate'}")
    print(f"   Risk Level: {result['risk_level']}")
    print(f"   Probability: {result['probability']:.3f}")
    print(f"   Confidence: {result['confidence']}")
    
    # Test 3: High Risk Transaction
    print("\n🧪 Test 3: High Risk Transaction")
    high_risk_transaction = {
        'Time': 0,
        'Amount': 1000.0,  # Very high amount
        'V1': -3.0, 'V2': 2.5, 'V3': -2.0, 'V4': 1.8, 'V5': -1.5,
        'V6': 1.2, 'V7': -1.0, 'V8': 1.5, 'V9': -0.8, 'V10': 1.2,
        'V11': -0.6, 'V12': 1.0, 'V13': -1.4, 'V14': 0.8, 'V15': -1.2,
        'V16': 0.6, 'V17': -1.0, 'V18': 1.4, 'V19': -0.8, 'V20': 1.2,
        'V21': -0.6, 'V22': 1.0, 'V23': -1.4, 'V24': 0.8, 'V25': -1.2,
        'V26': 0.6, 'V27': -1.0, 'V28': 1.4
    }
    
    result = predict_fraud(model, high_risk_transaction)
    print(f"   Amount: ${high_risk_transaction['Amount']}")
    print(f"   Prediction: {'Fraud' if result['prediction'] == 1 else 'Legitimate'}")
    print(f"   Risk Level: {result['risk_level']}")
    print(f"   Probability: {result['probability']:.3f}")
    print(f"   Confidence: {result['confidence']}")
    
    # Test 4: Model Performance
    print("\n📊 Model Performance Analysis")
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    
    print(f"   Accuracy: {accuracy:.3f} ({accuracy*100:.1f}%)")
    print(f"   Precision: {precision:.3f} ({precision*100:.1f}%)")
    print(f"   Recall: {recall:.3f} ({recall*100:.1f}%)")
    print(f"   F1-Score: {f1:.3f} ({f1*100:.1f}%)")
    
    # Feature Importance
    print("\n🔍 Top 5 Most Important Features:")
    feature_importance = dict(zip(X_test.columns, model.feature_importances_))
    top_features = sorted(feature_importance.items(), key=lambda x: x[1], reverse=True)[:5]
    
    for i, (feature, importance) in enumerate(top_features, 1):
        print(f"   {i}. {feature}: {importance:.3f} ({importance*100:.1f}%)")
    
    print("\n🎉 Fraud Detection System Test Complete!")
    print("\n💡 How the System Works:")
    print("   • Uses Random Forest machine learning algorithm")
    print("   • Analyzes 30 features (Time, Amount, V1-V28)")
    print("   • V1-V28 are PCA components from original transaction data")
    print("   • Model is trained on 1000 synthetic transactions")
    print("   • Achieves high accuracy in fraud detection")
    print("   • Provides risk levels: Safe/Suspicious/High Risk")

if __name__ == "__main__":
    try:
        test_fraud_detector()
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("💡 Install required packages:")
        print("   python -m pip install pandas scikit-learn numpy")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Make sure all dependencies are installed")

