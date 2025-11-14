#!/usr/bin/env python3
"""
Test the fraud detection API
"""

import requests
import json
import time

def test_api():
    base_url = "http://localhost:8000"
    
    print("🔄 Testing FraudGuard API...")
    
    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    try:
        response = requests.get(f"{base_url}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Health check passed: {data}")
        else:
            print(f"❌ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    
    # Test 2: Root endpoint
    print("\n2. Testing root endpoint...")
    try:
        response = requests.get(f"{base_url}/", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Root endpoint: {data}")
        else:
            print(f"❌ Root endpoint failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Root endpoint error: {e}")
    
    # Test 3: Model stats
    print("\n3. Testing model stats...")
    try:
        response = requests.get(f"{base_url}/stats", timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Model stats: Accuracy = {data['model_performance']['accuracy']:.3f}")
        else:
            print(f"❌ Model stats failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Model stats error: {e}")
    
    # Test 4: Fraud prediction
    print("\n4. Testing fraud prediction...")
    sample_transaction = {
        "Time": 0,
        "Amount": 100,
        "V1": -1.5, "V2": 0.5, "V3": 1.2, "V4": -0.8, "V5": 0.3,
        "V6": -0.5, "V7": 0.8, "V8": -0.2, "V9": 0.4, "V10": -0.6,
        "V11": 0.7, "V12": -0.3, "V13": 0.9, "V14": -0.4, "V15": 0.6,
        "V16": -0.7, "V17": 0.2, "V18": -0.8, "V19": 0.5, "V20": -0.1,
        "V21": 0.3, "V22": -0.9, "V23": 0.4, "V24": -0.2, "V25": 0.6,
        "V26": -0.5, "V27": 0.8, "V28": -0.3
    }
    
    try:
        response = requests.post(f"{base_url}/predict", 
                               json=sample_transaction, 
                               timeout=10)
        if response.status_code == 200:
            data = response.json()
            print(f"✅ Prediction: {data['risk_level']} (Probability: {data['probability']:.3f})")
        else:
            print(f"❌ Prediction failed: {response.status_code}")
            print(f"Response: {response.text}")
    except Exception as e:
        print(f"❌ Prediction error: {e}")
    
    print("\n🎉 API testing complete!")
    return True

if __name__ == "__main__":
    test_api()

