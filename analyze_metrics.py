import pandas as pd

# Read system monitoring dataset
df = pd.read_csv("data/system_metrics.csv")

# Display first 5 rows
print(df.head())

# Display statistical summary
print(df.describe())

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Convert timestamp into datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Create graph
plt.figure(figsize=(12, 6))

plt.plot(df["timestamp"], df["cpu_usage"], label="CPU Usage")
plt.plot(df["timestamp"], df["ram_usage"], label="RAM Usage")
plt.plot(df["timestamp"], df["disk_usage"], label="Disk Usage")

plt.xlabel("Time")
plt.ylabel("Usage (%)")
plt.title("IntelliOps AI - System Health Monitoring")

plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("data/system_health_graph.png")