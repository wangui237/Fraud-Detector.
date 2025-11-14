#!/usr/bin/env python3
import os
import json
import pandas as pd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CSV_PATHS = [
    os.path.join(ROOT, 'kaggle_creditcard_dataset.csv'),
    os.path.join(ROOT, 'data', 'kaggle_creditcard_dataset.csv'),
]

def find_csv():
    for p in CSV_PATHS:
        if os.path.exists(p):
            return p
    raise FileNotFoundError('Kaggle CSV not found. Looked at: ' + ','.join(CSV_PATHS))

def main():
    csv = find_csv()
    df = pd.read_csv(csv)
    if 'Class' not in df.columns:
        raise RuntimeError('CSV missing Class column')

    fraud = df[df['Class'] == 1].iloc[0].drop(labels=['Class']).to_dict()
    legit = df[df['Class'] == 0].iloc[0].drop(labels=['Class']).to_dict()

    out_dir = os.path.join(ROOT, 'test_payloads')
    os.makedirs(out_dir, exist_ok=True)
    fraud_path = os.path.join(out_dir, 'sample_fraud.json')
    legit_path = os.path.join(out_dir, 'sample_legit.json')

    with open(fraud_path, 'w', encoding='utf-8') as f:
        json.dump(fraud, f, indent=2)
    with open(legit_path, 'w', encoding='utf-8') as f:
        json.dump(legit, f, indent=2)

    print('Wrote sample payloads:')
    print('  ' + fraud_path)
    print('  ' + legit_path)

if __name__ == '__main__':
    main()
