import pandas as pd
def to_dataframe(raw: dict, city: str) -> pd.DataFrame:
	df = pd.DataFrame(raw["hourly"])
	df = df.rename(columns={
		"time": "timestamp",
		"temperature_2m": "temp_c",
		"relative_humidity_2m": "humidity_pct",
		"wind_speed_10m": "wind_kmh",
	})
	df["timestamp"] = pd.to_datetime(df["timestamp"])
	df["city"] = city
	df = df.dropna()
	df["temp_f"] = df["temp_c"] * 9 /5 + 32
	return df