import sqlite3
import pandas as pd
from contextlib import closing
from src.config import DB_PATH
def load(df: pd.DataFrame) -> None:
	with closing(sqlite3.connect(DB_PATH)) as conn:
		with conn:
			conn.execute("""
				CREATE TABLE IF NOT EXISTS weather (
					city TEXT,
					timestamp TEXT,
					temp_c REAL,
					humidity_pct REAL,
					wind_kmh REAL,
					temp_f REAL,
					PRIMARY KEY (city, timestamp)
				)

			""")

			rows = df.assign(timestamp=df["timestamp"].astype(str))[
				["city", "timestamp", "temp_c", "humidity_pct", "wind_kmh", "temp_f"]
			].values.tolist()
			conn.executemany(
				"INSERT OR REPLACE INTO weather VALUES (?,?,?,?,?,?)", rows
			)
