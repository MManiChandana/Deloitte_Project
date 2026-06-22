import pandas as pd
import json

print("Loading JSON...")

with open("daikibo-telemetry-data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("Flattening JSON...")

df = pd.json_normalize(data, sep="_")

df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    unit="ms"
)

print(df.head())

df.to_csv(
    "daikibo-telemetry-data_flattened.csv",
    index=False
)

print("CSV created successfully!")