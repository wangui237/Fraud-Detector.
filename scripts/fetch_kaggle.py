#!/usr/bin/env python3
"""
Attempt to fetch the Kaggle credit card dataset using the Kaggle API or CLI.
Saves file as '../kaggle_creditcard_dataset.csv' relative to repo root when successful.
"""
import os
import subprocess
import shutil
from pathlib import Path

repo_root = Path(__file__).resolve().parents[1]
dataset_filename = repo_root / 'kaggle_creditcard_dataset.csv'

def main():
	# If already exists, exit
	if dataset_filename.exists():
		print(f"Dataset already exists at {dataset_filename}")
		return

	# Try Kaggle Python API
	try:
		from kaggle.api.kaggle_api_extended import KaggleApi
		api = KaggleApi()
		api.authenticate()
		print("Downloading with Kaggle API...")
		api.dataset_download_file('mlg-ulb/creditcardfraud', file_name='creditcard.csv', path=str(repo_root), unzip=True)
		src = repo_root / 'creditcard.csv'
		if src.exists():
			shutil.move(str(src), str(dataset_filename))
			print(f"Saved dataset to {dataset_filename}")
			return
	except Exception as e:
		print(f"Kaggle API download failed: {e}")

	# Fallback to kaggle CLI
	try:
		print("Trying kaggle CLI...")
		cmd = ['kaggle', 'datasets', 'download', '-d', 'mlg-ulb/creditcardfraud', '-f', 'creditcard.csv', '-p', str(repo_root), '--unzip']
		subprocess.run(cmd, check=True)
		src = repo_root / 'creditcard.csv'
		if src.exists():
			shutil.move(str(src), str(dataset_filename))
			print(f"Saved dataset to {dataset_filename}")
			return
	except Exception as e:
		print(f"kaggle CLI failed: {e}")

	print("Failed to download Kaggle dataset automatically. Please install kaggle package and configure API credentials or download manually from https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud")

if __name__ == '__main__':
	main()
