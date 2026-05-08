import os
import json
from datetime import datetime

data = {
    "timestamp": datetime.now().isoformat(),
    "message": "Hello from Docker!",
    "env": os.environ.get("APP_ENV", "development"),
    "author": os.environ.get("AUTHOR", "unknown")
}

print(json.dumps(data, indent=2))
