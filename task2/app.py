import os
import requests
from datetime import datetime

response = requests.get("https://httpbin.org/json")
print(f"Status: {response.status_code}")
print(f"Timestamp: {datetime.now().isoformat()}")
print(f"ENV: {os.environ.get('APP_ENV', 'dev')}")
print("app.py was modified")