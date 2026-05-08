import os

token = os.environ.get("API_TOKEN", "not_set")
masked = token[:4] + "***" if len(token) >= 4 else "***"
print(f"Runtime token: {masked}")
