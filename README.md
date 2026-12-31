# Weather ETL

A small Python pipeline that pulls hourly weather data from the Open-Meteo API,
transforms it with pandas and loads it into a SQLite database.

## What it does

1. **Extract:** requests hourly temperature, relative humidity and wind speed for
   London, Tokyo and New York, covering the past day and the forecast period.
2. **Transform:** converts the API response into a table and adds temperature in Fahrenheit.
3. **Load:** writes the rows to the `weather` table in `weather.db`.

Re-running the pipeline does not create duplicates: rows are keyed on
`(city, timestamp)` and replaced if they already exist.

## Project structure

```
weather-etl/
├── main.py              # runs the pipeline
├── src/
│   ├── config.py        # cities, API URL, database path
│   ├── extract.py
│   ├── transform.py
│   └── load.py
└── tests/
    └── test_transform.py
```

## Setup (Windows, Command Prompt)

```
git clone https://github.com/Garvit-DE/weather-etl.git
cd weather-etl
python -m venv .venv
.venv\Scripts\activate
pip install requests pandas pytest
```

## Run

```
python main.py
```

## Query the data

```
python -m sqlite3 weather.db "SELECT city, COUNT(*) FROM weather GROUP BY city"
```

The `python -m sqlite3` command needs Python 3.12 or later.

## Test

```
python -m pytest
```
