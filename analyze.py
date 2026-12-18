import pandas as pd
import psycopg2
from urllib.parse import unquote_plus, urlsplit

DB_CONFIG = {
    "host": "localhost",
    "database": "logdb",
    "user": "loguser",
    "password": "DB_PASSWORD",
}

connection = psycopg2.connect(**DB_CONFIG)

query = """
SELECT
    ip_address::text AS ip_address,
    timestamp,
    method,
    url,
    status_code,
    user_agent,
    response_time_ms
FROM http_logs
"""

df = pd.read_sql_query(query, connection)
connection.close()

# Броят заявки от всеки IP
request_counts = df.groupby("ip_address").size()

# Неуспешни заявки – HTTP 401 и 403
failed_counts = (
    df[df["status_code"].isin([401, 403])]
    .groupby("ip_address")
    .size()
)

# Проверка за SQL Injection
sqli_patterns = [
    "' or ",
    "union select",
    "drop table",
    "select *",
    "information_schema",
]

def contains_sqli(url):
    decoded = unquote_plus(str(url)).lower()
    return any(pattern in decoded for pattern in sqli_patterns)

df["is_sqli"] = df["url"].apply(contains_sqli)

sqli_counts = (
    df[df["is_sqli"]]
    .groupby("ip_address")
    .size()
)

# Проверка за сканиране на чувствителни пътища
suspicious_paths = [
    "/admin",
    "/wp-admin",
    "/phpmyadmin",
    "/.env",
    "/backup",
]

def is_scanning(url):
    path = urlsplit(str(url)).path.lower()
    return path in suspicious_paths

df["is_scanning"] = df["url"].apply(is_scanning)

scanning_counts = (
    df[df["is_scanning"]]
    .groupby("ip_address")
    .size()
)

# Събиране на резултатите
all_ips = set(request_counts.index)

results = []

for ip in all_ips:
    total = int(request_counts.get(ip, 0))
    failed = int(failed_counts.get(ip, 0))
    sqli = int(sqli_counts.get(ip, 0))
    scanning = int(scanning_counts.get(ip, 0))

    risk_score = 0

    if total > 50:
        risk_score += 20

    if failed > 10:
        risk_score += 30

    if sqli > 0:
        risk_score += 30

    if scanning > 0:
        risk_score += 20

    risk_score = min(risk_score, 100)

    if risk_score <= 20:
        risk_level = "Low"
    elif risk_score <= 40:
        risk_level = "Medium"
    elif risk_score <= 70:
        risk_level = "High"
    else:
        risk_level = "Critical"

    results.append({
        "ip_address": ip,
        "total_requests": total,
        "failed_requests": failed,
        "sqli_attempts": sqli,
        "scanning_attempts": scanning,
        "risk_score": risk_score,
        "risk_level": risk_level,
    })

result_df = pd.DataFrame(results)
result_df = result_df.sort_values(
    by="risk_score",
    ascending=False
)

result_df.to_csv(
    "results/analysis.csv",
    index=False
)

print("\nTOP 10 SUSPICIOUS IP ADDRESSES")
print(result_df.head(10).to_string(index=False))

print("\nRISK LEVEL SUMMARY")
print(result_df["risk_level"].value_counts())

print("\nAnalysis saved to results/analysis.csv")
