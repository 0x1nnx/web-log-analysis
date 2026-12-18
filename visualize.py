import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

Path("results").mkdir(exist_ok=True)

df = pd.read_csv("results/analysis.csv")

# Графика 1: Топ 10 IP адреса по риск
top10 = df.head(10).sort_values("risk_score")

plt.figure(figsize=(10, 6))
plt.barh(top10["ip_address"], top10["risk_score"])
plt.xlabel("Risk Score")
plt.ylabel("IP Address")
plt.title("Top 10 Suspicious IP Addresses")
plt.tight_layout()
plt.savefig("results/top10_risk.png")
plt.close()

# Графика 2: Разпределение на нивата на риск
risk_counts = df["risk_level"].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(
    risk_counts.values,
    labels=risk_counts.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Distribution of Risk Levels")
plt.tight_layout()
plt.savefig("results/risk_distribution.png")
plt.close()

# Графика 3: Видове подозрителна активност
indicators = {
    "Failed Logins": df["failed_requests"].sum(),
    "SQL Injection": df["sqli_attempts"].sum(),
    "Scanning": df["scanning_attempts"].sum(),
}

plt.figure(figsize=(8, 5))
plt.bar(indicators.keys(), indicators.values())
plt.ylabel("Number of Events")
plt.title("Detected Suspicious Activity")
plt.tight_layout()
plt.savefig("results/detection_indicators.png")
plt.close()

print("Charts generated successfully.")
print("Check the results/ folder.")
