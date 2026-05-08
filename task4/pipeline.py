import pandas as pd
import json
import sys

data = [
    {"name": "Alice", "sales": 1200, "region": "North"},
    {"name": "Bob", "sales": 950, "region": "South"},
    {"name": "Carol", "sales": 1800, "region": "North"},
    {"name": "Dave", "sales": 700, "region": "West"},
]

df = pd.DataFrame(data)
print("=== Sales Report ===")
print(f"Total sales: {df['sales'].sum()}")
print(f"Average sales: {df['sales'].mean():.1f}")
print("\nBy region:")
print(df.groupby('region')['sales'].agg(['sum', 'mean']).to_string())