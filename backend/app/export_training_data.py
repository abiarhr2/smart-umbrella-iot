import sqlite3
from pathlib import Path
import pandas as pd

# Path to umbrella.db (one level above app/)
DB_PATH = Path(__file__).resolve().parent.parent / "umbrella.db"

conn = sqlite3.connect(DB_PATH)

df = pd.read_sql_query(
    "SELECT temperature, humidity, distance_cm FROM sensor_events",
    conn
)

conn.close()

# Drop rows with nulls just in case
df = df.dropna()

# Synthetic label: rain = 1 if high humidity + lower temp, else 0
df["rain"] = ((df["humidity"] > 70) & (df["temperature"] < 22)).astype(int)

# Save training data
out_path = Path(__file__).resolve().parent / "training_data.csv"
df.to_csv(out_path, index=False)

print(f"Saved training data to {out_path}")
