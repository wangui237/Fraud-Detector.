#!/usr/bin/env python3
"""Train a calibrated RandomForest on the local Kaggle CSV (if present) and test sample payloads.

This script intentionally avoids importing the FastAPI app so it can run in environments
without FastAPI installed.
"""
import os
import json
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split


ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CSV_CANDIDATES = [
    os.path.join(ROOT, 'data', 'kaggle_creditcard_dataset.csv'),
    os.path.join(ROOT, 'kaggle_creditcard_dataset.csv'),
]


def find_csv():
    for p in CSV_CANDIDATES:
        if os.path.exists(p):
            return p
    raise FileNotFoundError('Kaggle CSV not found. Looked at: ' + ','.join(CSV_CANDIDATES))


def load_data(csv_path):
    df = pd.read_csv(csv_path)
    if 'Class' not in df.columns:
        raise RuntimeError('CSV missing Class column')
    feature_columns = [c for c in df.columns if c != 'Class']
    X = df[feature_columns]
    y = df['Class']
    return X, y


def train_calibrated_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    base = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    calib = CalibratedClassifierCV(base, method='sigmoid', cv=3)
    calib.fit(X_train, y_train)
    return calib


def load_payload(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)


def main():
    csv = find_csv()
    print('Using CSV:', csv)
    X, y = load_data(csv)
    print('Samples:', X.shape[0], 'Features:', X.shape[1])

    print('Training calibrated RandomForest (may take a minute)...')
    model = train_calibrated_model(X, y)
    print('Training complete.')

    # Load test payloads
    fraud_path = os.path.join(ROOT, 'test_payloads', 'sample_fraud.json')
    legit_path = os.path.join(ROOT, 'test_payloads', 'sample_legit.json')
    fraud = load_payload(fraud_path)
    legit = load_payload(legit_path)

    import pandas as pd
    for name, payload in [('FRAUD', fraud), ('LEGIT', legit)]:
        df = pd.DataFrame([payload])
        prob = float(model.predict_proba(df)[0][1])
        pred_flag = 1 if prob >= 0.1 else 0
        print(f"{name}: probability={prob:.4f}, flagged_as_fraud={pred_flag}")


if __name__ == '__main__':
    main()
