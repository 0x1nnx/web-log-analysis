import csv
import random
from datetime import datetime, timedelta, timezone

OUTPUT = "data/logs.csv"
TOTAL_NORMAL = 1000
TOTAL_ATTACK = 900

normal_ips = [
    "192.168.1.10",
    "192.168.1.11",
    "192.168.1.12",
    "192.168.1.13",
]

normal_urls = [
    "/",
    "/home",
    "/products",
    "/about",
    "/contact",
    "/login",
]

user_agents = [
    "Mozilla/5.0 Firefox",
    "Mozilla/5.0 Chrome",
    "Mozilla/5.0 Safari",
]

rows = []
now = datetime.now(timezone.utc)

# Нормален трафик
for _ in range(TOTAL_NORMAL):
    rows.append([
        random.choice(normal_ips),
        now - timedelta(minutes=random.randint(1, 1440)),
        random.choice(["GET", "POST"]),
        random.choice(normal_urls),
        random.choice([200, 200, 200, 301]),
        random.choice(user_agents),
        random.randint(50, 500),
    ])

# Brute-force опити
for _ in range(300):
    rows.append([
        "192.168.1.50",
        now - timedelta(seconds=random.randint(0, 50)),
        "POST",
        "/login",
        401,
        "Python-Requests",
        random.randint(20, 100),
    ])

# SQL Injection опити
for _ in range(300):
    rows.append([
        "192.168.1.60",
        now - timedelta(seconds=random.randint(0, 50)),
        "GET",
        "/search?q=' OR '1'='1",
        400,
        "Python-Requests",
        random.randint(20, 100),
    ])

# Сканиране на уеб директории
for _ in range(300):
    rows.append([
        "192.168.1.70",
        now - timedelta(seconds=random.randint(0, 50)),
        "GET",
        random.choice([
            "/admin",
            "/wp-admin",
            "/phpmyadmin",
            "/.env",
            "/backup",
        ]),
        random.choice([403, 404]),
        "ScannerBot",
        random.randint(20, 100),
    ])

random.shuffle(rows)

with open(OUTPUT, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "ip_address",
        "timestamp",
        "method",
        "url",
        "status_code",
        "user_agent",
        "response_time_ms",
    ])
    writer.writerows(rows)

print(f"Generated {len(rows)} log records.")
print(f"Saved to {OUTPUT}")
