import logging
from src.config import CITIES
from src.extract import fetch_weather
from src.transform import to_dataframe
from src.load import load

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")

def run():
	for city, (lat, lon) in CITIES.items():
		try:
			raw = fetch_weather(lat, lon)
			df = to_dataframe(raw, city)
			load(df)
			logging.info("Load %d rows for %s", len(df), city)
		except Exception:
			logging.exception("Failed for %s", city)

if __name__ == "__main__":
	run()