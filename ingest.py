import csv
import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "database": "logdb",
    "user": "loguser",
    "password": "DB_PASSWORD",
}

CSV_FILE = "data/logs.csv"

connection = psycopg2.connect(**DB_CONFIG)
cursor = connection.cursor()

insert_query = """
INSERT INTO http_logs (
    ip_address,
    timestamp,
    method,
    url,
    status_code,
    user_agent,
    response_time_ms
)
VALUES (%s, %s, %s, %s, %s, %s, %s)
"""

with open(CSV_FILE, "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    records = [
        (
            row["ip_address"],
            row["timestamp"],
            row["method"],
            row["url"],
            int(row["status_code"]),
            row["user_agent"],
            int(row["response_time_ms"]),
        )
        for row in reader
    ]

cursor.executemany(insert_query, records)
connection.commit()

print(f"Imported {len(records)} records successfully.")

cursor.close()
connection.close()
