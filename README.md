# Web Log Analysis for Suspicious Activity Detection

**Big Data Course Project**

## Overview

This project focuses on analyzing web server logs to identify suspicious activity and potential security breaches. It uses Python and PostgreSQL to process HTTP log data, detect potentially malicious behavior, calculate risk scores, and visualize security-related findings.

The system analyzes web requests and identifies patterns commonly associated with brute-force attacks, SQL injection attempts, and directory scanning.

## Technologies Used

- **Python** – data processing and analysis
- **PostgreSQL** – database storage and management
- **Pandas** – data manipulation and analysis
- **Matplotlib** – data visualization
- **Psycopg2** – Python-PostgreSQL integration
- **CSV** – log data storage and import

## Project Structure

```text
web-log-analysis/
│
├── data/
│   └── logs.csv
│
├── results/
│   ├── analysis.csv
│   ├── top10_risk.png
│   ├── risk_distribution.png
│   └── detection_indicators.png
│
├── schema.sql
├── generate_logs.py
├── ingest.py
├── analyze.py
├── visualize.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Features

### 1. Synthetic Log Generation
Generates sample HTTP server logs containing both normal and suspicious traffic patterns.

### 2. Database Storage
Uses PostgreSQL to store HTTP logs in a structured database table called `http_logs`.

### 3. Data Ingestion
Imports CSV log records into PostgreSQL using Python and Psycopg2.

### 4. Suspicious Activity Detection

The analysis identifies several suspicious behaviors:

- **Brute-force attempts** – unusually high numbers of failed HTTP authentication requests (401).
- **SQL Injection attempts** – suspicious URL patterns associated with SQL injection.
- **Directory scanning** – requests targeting sensitive paths such as `/admin`, `/wp-admin`, `/phpmyadmin`, `/.env`, and `/backup`.
- **High request volume** – IP addresses generating more than 50 requests.

### 5. Risk Scoring

Each IP address receives a risk score based on detected indicators.

| Detection Indicator | Risk Points |
|---|---:|
| More than 50 requests | +20 |
| More than 10 failed requests (401/403) | +30 |
| SQL Injection detected | +30 |
| Sensitive directory scanning | +20 |

The maximum risk score is 100.

### Risk Levels

| Risk Score | Risk Level |
|---|---|
| 0–20 | Low |
| 21–40 | Medium |
| 41–70 | High |
| 71–100 | Critical |

### 6. Data Visualization

The project generates visual reports:

- Top 10 IP addresses with the highest risk scores.
- Distribution of IP addresses by risk level.
- Distribution of detected suspicious activity indicators.

## Database Schema

The PostgreSQL database contains an `http_logs` table with the following fields:

| Column | Data Type | Description |
|---|---|---|
| log_id | BIGSERIAL | Unique log identifier |
| ip_address | INET | Client IP address |
| timestamp | TIMESTAMPTZ | Request timestamp |
| method | VARCHAR(10) | HTTP method |
| url | TEXT | Requested URL |
| status_code | INTEGER | HTTP response status |
| user_agent | TEXT | Client user agent |
| response_time_ms | INTEGER | Response time in milliseconds |

## Installation and Setup

### Requirements

- Python 3
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/web-log-analysis.git
cd web-log-analysis
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / Kali Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Create a PostgreSQL database named `logdb` and a user named `loguser`.

Execute the SQL commands in `schema.sql` to create the required table and indexes.

**Database configuration:**

Update the database connection settings in `ingest.py` and `analyze.py` with your local PostgreSQL credentials.

```python
DB_CONFIG = {
    "host": "localhost",
    "database": "logdb",
    "user": "loguser",
    "password": "DB_PASSWORD",  # Replace with your actual password
}
```

### 5. Generate Synthetic Logs

```bash
python generate_logs.py
```

### 6. Import Logs into PostgreSQL

```bash
python ingest.py
```

### 7. Analyze Web Logs

```bash
python analyze.py
```

The analysis results are saved to:

```text
results/analysis.csv
```

### 8. Generate Visualizations

```bash
python visualize.py
```

The generated charts are saved in the `results/` directory.

## Project Results

The system produces structured analysis results and visual reports that help identify potentially suspicious IP addresses and security-related activity.

Generated visualizations include:

- `top10_risk.png`
- `risk_distribution.png`
- `detection_indicators.png`

## Limitations

- The project uses synthetic log data for testing and demonstration.
- Detection is based on predefined patterns and thresholds.
- Request volume is calculated per IP address across the available dataset, not per minute.
- The system identifies suspicious patterns but does not automatically block IP addresses or prevent attacks.

## Authors

- [@0x1nnx](https://github.com/0x1nnx)
- [@lyubenadeyanova21](https://github.com/lyubenadeyanova21)

Developed as a university project for the **Big Data** course.

## Disclaimer

This project is intended for educational and research purposes only. It demonstrates basic web log analysis and suspicious activity detection techniques.
