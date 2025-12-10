import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "umbrella.db"
conn = sqlite3.connect(DB_PATH)

rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall()
print("Tables in DB:", rows)
conn.close()
