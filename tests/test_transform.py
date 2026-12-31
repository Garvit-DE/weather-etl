from src.transform import to_dataframe

def test_farenhite_conversion():
	raw = {"hourly": {"time": ["2026-01-01T00:00"], "temperature_2m": [0],
			"relative_humidity_2m": [50], "wind_speed_10m": [10]}}

	df = to_dataframe(raw, "Test")
	assert df["temp_f"].iloc[0] == 32