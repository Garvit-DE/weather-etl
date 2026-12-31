import requests
from src.config import API_URL

def fetch_weather(lat: float, lon: float) -> dict:
	params = {
		"latitude": lat,
		"longitude": lon,
		"hourly": "temperature_2m,relative_humidity_2m,wind_speed_10m",
		"past_days": 1,
	}
	response = requests.get(API_URL, params=params, timeout=10)
	response.raise_for_status()
	return response.json()