# Weather Data Pipeline

Automated ETL pipeline that fetches hourly weather data for 5 Indian cities, validates it, and stores it in PostgreSQL. Runs on a schedule via GitHub Actions.

## Architecture

```
OpenWeatherMap API
        |
    fetch.py       ← hits the API, returns raw JSON
        |
  transform.py     ← cleans + validates data
        |
    load.py        ← inserts into PostgreSQL
        |
    PostgreSQL      ← stores all readings
```

## Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11 |
| Database | PostgreSQL 15 |
| Containerization | Docker + Docker Compose |
| CI / Scheduling | GitHub Actions |
| API | OpenWeatherMap (free tier) |

## Getting started locally

### Prerequisites
- Docker + Docker Compose installed
- Free API key from [openweathermap.org](https://openweathermap.org/api)

### Run it

```bash
git clone https://github.com/YOUR_USERNAME/weather-pipeline
cd weather-pipeline

# Set up your environment
cp .env.example .env
# Edit .env and fill in your API key and a DB password

# Start PostgreSQL + run the pipeline
docker compose up --build
```

### Run tests

```bash
pip install -r requirements.txt
pytest tests/ -v
```

## Example output

```
=== Weather Pipeline Starting ===
Fetched: Hyderabad
Fetched: Mumbai
Fetched: Delhi
Fetched: Bangalore
Fetched: Chennai
Table ready: weather_readings
Validated: 5/5 records
Loaded 5 records into weather_readings
=== Pipeline Complete ===
```

## Query the data

```sql
-- Connect to the DB
docker exec -it <postgres_container> psql -U postgres -d weather

-- See all readings
SELECT city, temp_celsius, humidity_pct, condition, fetched_at
FROM weather_readings
ORDER BY fetched_at DESC;

-- Average temp per city
SELECT city, ROUND(AVG(temp_celsius)::numeric, 1) as avg_temp
FROM weather_readings
GROUP BY city
ORDER BY avg_temp DESC;
```

## CI / CD

GitHub Actions runs on every push:
- **test** job: runs all pytest tests
- **lint** job: checks code style with flake8
- **schedule**: runs the pipeline every hour (add secrets to enable)

To enable scheduled runs, add these to GitHub → Settings → Secrets → Actions:
- `OPENWEATHER_API_KEY`
- `DB_PASSWORD`

## What this demonstrates

- ETL separation of concerns (fetch / transform / load)
- API error handling with `raise_for_status()`
- Data validation before loading
- Docker networking (pipeline container → postgres container)
- Automated testing with pytest
- CI pipeline with GitHub Actions
- Scheduled execution with cron
