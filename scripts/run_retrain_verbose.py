#!/usr/bin/env python3
"""Verbose retrain runner: trains calibrated RF on local CSV and prints metrics + sample payload predictions.
"""
import os
import json
import time
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.calibration import CalibratedClassifierCV
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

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
    # try multiple encodings then fallback to replace
    encs = ('utf-8', 'utf-8-sig', 'latin-1', 'cp1252', 'utf-16')
    last_err = None
    for e in encs:
        try:
            df = pd.read_csv(csv_path, encoding=e)
            print(f"Loaded CSV with encoding={e}")
            return df
        except Exception as ex:
            last_err = ex
    # fallback
    with open(csv_path, 'rb') as fh:
        raw = fh.read()
    text = raw.decode('utf-8', errors='replace')
    df = pd.read_csv(pd.compat.StringIO(text))
    print('Loaded CSV via binary-decoding fallback (errors replaced)')
    return df


def train_and_report():
    csv = find_csv()
    print('Using CSV:', csv)
    df = load_data(csv)
    if 'Class' not in df.columns:
        raise RuntimeError('CSV missing Class column')
    feature_columns = [c for c in df.columns if c != 'Class']
    X = df[feature_columns]
    y = df['Class']
    print('Samples:', X.shape[0], 'Features:', X.shape[1])

    print('Splitting dataset...')
    try:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    except Exception:
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    print('Train samples:', len(X_train), 'Test samples:', len(X_test))

    print('Training calibrated RandomForest (may take 1-2 minutes)...')
    start = time.time()
    base = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
    try:
        model = CalibratedClassifierCV(base, method='sigmoid', cv=3)
        model.fit(X_train, y_train)
        print('Calibrated model trained')
    except Exception as e:
        print('Calibration failed, training base model:', e)
        base.fit(X_train, y_train)
        model = base
    elapsed = time.time() - start
    print(f'Training finished in {elapsed:.1f}s')

    # metrics
    try:
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred, zero_division=0)
        rec = recall_score(y_test, y_pred, zero_division=0)
        f1 = f1_score(y_test, y_pred, zero_division=0)
        print('Test metrics: accuracy={:.4f}, precision={:.4f}, recall={:.4f}, f1={:.4f}'.format(acc, prec, rec, f1))
    except Exception as e:
        print('Failed to compute metrics:', e)

    # feature importances if available
    fi = None
    if hasattr(model, 'feature_importances_'):
        fi = model.feature_importances_
    else:
        try:
            if hasattr(model, 'calibrated_classifiers_') and len(model.calibrated_classifiers_)>0:
                est = model.calibrated_classifiers_[0]
                base_est = getattr(est, 'base_estimator', None) or getattr(est, 'estimator', None) or est
                fi = getattr(base_est, 'feature_importances_', None)
        except Exception:
            fi = None
    if fi is not None:
        fmap = dict(zip(feature_columns, fi))
        top = sorted(fmap.items(), key=lambda x: x[1], reverse=True)[:10]
        print('Top features:')
        for f, v in top:
            print(f'  {f}: {v:.4f}')
    else:
        print('No feature importances available for this model')

    # sample payloads
    fpath = os.path.join(ROOT, 'test_payloads', 'sample_fraud.json')
    lpath = os.path.join(ROOT, 'test_payloads', 'sample_legit.json')
    if os.path.exists(fpath) and os.path.exists(lpath):
        with open(fpath, 'r', encoding='utf-8') as fh:
            fraud = json.load(fh)
        with open(lpath, 'r', encoding='utf-8') as fh:
            legit = json.load(fh)
        for name, payload in [('FRAUD', fraud), ('LEGIT', legit)]:
            pdx = pd.DataFrame([payload])
            try:
                prob = float(model.predict_proba(pdx)[0][1])
            except Exception:
                prob = float(model.predict(pdx)[0])
            flagged = 1 if prob >= 0.1 else 0
            print(f'{name}: probability={prob:.4f}, flagged={flagged}')
    else:
        print('Sample payloads not found; skipping sample predictions')


if __name__ == '__main__':
    train_and_report()
