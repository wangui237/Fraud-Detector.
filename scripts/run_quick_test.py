#!/usr/bin/env python3
"""Quick test: train on a subset and fewer trees for fast feedback.
Produces calibrated probabilities for sample payloads using threshold 0.1.
"""
import os, json
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CSV = os.path.join(ROOT, 'kaggle_creditcard_dataset.csv')
P1 = os.path.join(ROOT, 'test_payloads', 'sample_fraud.json')
P2 = os.path.join(ROOT, 'test_payloads', 'sample_legit.json')

def main():
    if not os.path.exists(CSV):
        print('CSV not found at', CSV); return
    df = pd.read_csv(CSV)
    if 'Class' not in df.columns:
        print('CSV missing Class column'); return

    # Subsample for speed but keep class distribution
    try:
        df_sub = df.sample(n=min(5000, len(df)), random_state=42)
    except Exception:
        df_sub = df

    y = df_sub['Class']
    X = df_sub.drop(columns=['Class'])

    # train/test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    base = RandomForestClassifier(n_estimators=50, random_state=42, class_weight='balanced')
    calib = CalibratedClassifierCV(base, method='sigmoid', cv=2)
    print('Training quick calibrated model...')
    calib.fit(X_train, y_train)
    print('Training done.')

    def load_payload(p):
        with open(p,'r',encoding='utf-8') as f:
            return json.load(f)

    fraud = load_payload(P1)
    legit = load_payload(P2)

    for name, payload in [('FRAUD', fraud), ('LEGIT', legit)]:
        dfp = pd.DataFrame([payload])
        prob = float(calib.predict_proba(dfp)[0][1])
        flagged = 1 if prob >= 0.1 else 0
        print(f"{name}: prob={prob:.4f}, flagged={flagged}")

if __name__ == '__main__':
    main()
