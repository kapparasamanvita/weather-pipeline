import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def get_connection():
    """Create and return a PostgreSQL connection."""
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "weather"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD")
    )


def create_table(conn):
    """Create the weather_readings table if it doesn't exist."""
    with conn.cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS weather_readings (
                id          SERIAL PRIMARY KEY,
                city        VARCHAR(100) NOT NULL,
                country     VARCHAR(10),
                temp_celsius    FLOAT,
                feels_like      FLOAT,
                humidity_pct    INT,
                condition       TEXT,
                wind_speed_ms   FLOAT,
                fetched_at      TIMESTAMP WITH TIME ZONE
            )
        """)
        conn.commit()
    print("Table ready: weather_readings")


def load_records(records: list):
    """Insert transformed records into PostgreSQL."""
    conn = get_connection()
    create_table(conn)

    with conn.cursor() as cur:
        for r in records:
            cur.execute("""
                INSERT INTO weather_readings
                    (city, country, temp_celsius, feels_like,
                     humidity_pct, condition, wind_speed_ms, fetched_at)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                r["city"], r["country"], r["temp_celsius"],
                r["feels_like"], r["humidity_pct"], r["condition"],
                r["wind_speed_ms"], r["fetched_at"]
            ))
        conn.commit()

    print(f"Loaded {len(records)} records into weather_readings")
    conn.close()
