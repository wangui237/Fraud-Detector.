#!/usr/bin/env python3
"""
Simple test script to verify the fraud detection backend works
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

try:
    from backend.app_simple import app, train_model, generate_sample_data
    print("✅ Backend imports successful")
    
    # Test data generation
    print("🔄 Testing data generation...")
    df = generate_sample_data()
    print(f"✅ Generated {len(df)} samples with {df['Class'].sum()} fraud cases")
    
    # Test model training
    print("🔄 Testing model training...")
    model = train_model()
    print("✅ Model trained successfully")
    
    # Test prediction
    print("🔄 Testing prediction...")
    sample_transaction = {
        'Time': 0,
        'Amount': 100,
        'V1': -1.5, 'V2': 0.5, 'V3': 1.2, 'V4': -0.8, 'V5': 0.3,
        'V6': -0.5, 'V7': 0.8, 'V8': -0.2, 'V9': 0.4, 'V10': -0.6,
        'V11': 0.7, 'V12': -0.3, 'V13': 0.9, 'V14': -0.4, 'V15': 0.6,
        'V16': -0.7, 'V17': 0.2, 'V18': -0.8, 'V19': 0.5, 'V20': -0.1,
        'V21': 0.3, 'V22': -0.9, 'V23': 0.4, 'V24': -0.2, 'V25': 0.6,
        'V26': -0.5, 'V27': 0.8, 'V28': -0.3
    }
    
    import pandas as pd
    df_test = pd.DataFrame([sample_transaction])
    prediction = model.predict(df_test)[0]
    probability = model.predict_proba(df_test)[0][1]
    
    print(f"✅ Prediction: {'Fraud' if prediction == 1 else 'Legitimate'}")
    print(f"✅ Probability: {probability:.3f}")
    
    print("\n🎉 All tests passed! Backend is ready to run.")
    print("\nTo start the backend server, run:")
    print("cd backend")
    print("python app_simple.py")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print("\nTroubleshooting:")
    print("1. Make sure you're in the project root directory")
    print("2. Install dependencies: cd backend && python -m pip install -r requirements.txt")
    print("3. Check Python version: python --version")

