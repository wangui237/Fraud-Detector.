import requests
import sys

try:
    r = requests.post('http://127.0.0.1:8000/retrain', timeout=600)
    print(r.status_code)
    print(r.text)
except Exception as e:
    print('ERROR', e)
    sys.exit(2)
