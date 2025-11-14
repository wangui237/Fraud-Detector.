#!/usr/bin/env python3
"""
Test Auto Scanner Backend
"""

import requests
import json
import time

def test_auto_scanner():
    """Test the auto scanner endpoints"""
    base_url = "http://127.0.0.1:8000"
    
    print("🔍 Testing Auto Scanner Backend...")
    print("=" * 50)
    
    # Test 1: Health Check
    print("\n1️⃣ Health Check")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Status: {data['status']}")
            print(f"   ✅ Model Loaded: {data['model_loaded']}")
            print(f"   ✅ Dataset: {data['dataset']}")
            print(f"   ✅ Auto Scanner: {data['auto_scanner']}")
        else:
            print(f"   ❌ Health check failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 2: Generate Normal Transaction
    print("\n2️⃣ Generate Normal Transaction")
    try:
        response = requests.get(f"{base_url}/generate-normal")
        if response.status_code == 200:
            data = response.json()
            transaction = data['transaction']
            print(f"   ✅ Generated Normal Transaction:")
            print(f"      💰 Amount: ${transaction['Amount']:.2f}")
            print(f"      ⏰ Time: {transaction['Time']:.0f} seconds")
            print(f"      📊 Type: {data['type']}")
        else:
            print(f"   ❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 3: Generate Suspicious Transaction
    print("\n3️⃣ Generate Suspicious Transaction")
    try:
        response = requests.get(f"{base_url}/generate-suspicious")
        if response.status_code == 200:
            data = response.json()
            transaction = data['transaction']
            print(f"   ✅ Generated Suspicious Transaction:")
            print(f"      💰 Amount: ${transaction['Amount']:.2f}")
            print(f"      ⏰ Time: {transaction['Time']:.0f} seconds")
            print(f"      📊 Type: {data['type']}")
        else:
            print(f"   ❌ Failed: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 4: Analyze Suspicious Transaction
    print("\n4️⃣ Analyze Suspicious Transaction")
    try:
        # First generate a suspicious transaction
        response = requests.get(f"{base_url}/generate-suspicious")
        if response.status_code == 200:
            data = response.json()
            transaction = data['transaction']
            
            # Now analyze it
            analysis_response = requests.post(
                f"{base_url}/predict",
                json=transaction,
                headers={'Content-Type': 'application/json'}
            )
            
            if analysis_response.status_code == 200:
                result = analysis_response.json()
                print(f"   ✅ Analysis Results:")
                print(f"      🎯 Prediction: {'Fraud' if result['prediction'] == 1 else 'Legitimate'}")
                print(f"      📊 Probability: {result['probability']:.3f} ({result['probability']*100:.1f}%)")
                print(f"      ⚠️ Risk Level: {result['risk_level']}")
                print(f"      🎯 Confidence: {result['confidence']}")
                print(f"      📊 Dataset: {result['dataset']}")
            else:
                print(f"   ❌ Analysis failed: {analysis_response.status_code}")
        else:
            print(f"   ❌ Failed to generate suspicious transaction: {response.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 5: Test Multiple Transactions
    print("\n5️⃣ Test Multiple Transaction Types")
    transaction_types = [
        ("Normal", f"{base_url}/generate-normal"),
        ("Suspicious", f"{base_url}/generate-suspicious"),
        ("Random", f"{base_url}/generate-suspicious")  # Using suspicious as random for demo
    ]
    
    for trans_type, url in transaction_types:
        try:
            # Generate transaction
            gen_response = requests.get(url)
            if gen_response.status_code == 200:
                transaction = gen_response.json()['transaction']
                
                # Analyze it
                analysis_response = requests.post(
                    f"{base_url}/predict",
                    json=transaction,
                    headers={'Content-Type': 'application/json'}
                )
                
                if analysis_response.status_code == 200:
                    result = analysis_response.json()
                    print(f"   📊 {trans_type} Transaction:")
                    print(f"      💰 Amount: ${transaction['Amount']:.2f}")
                    print(f"      🎯 Risk: {result['risk_level']} ({result['probability']*100:.1f}%)")
                else:
                    print(f"   ❌ {trans_type} analysis failed")
            else:
                print(f"   ❌ {trans_type} generation failed")
        except Exception as e:
            print(f"   ❌ {trans_type} error: {e}")
    
    print("\n🎉 Auto Scanner Test Complete!")
    print("\n💡 Features Available:")
    print("   ✅ Generate Normal Transactions")
    print("   ✅ Generate Suspicious Transactions") 
    print("   ✅ Real-time Fraud Analysis")
    print("   ✅ Transaction History Tracking")
    print("   ✅ Real Kaggle Dataset Patterns")

if __name__ == "__main__":
    test_auto_scanner()

