import pandas as pd
from sklearn.ensemble import IsolationForest

# Load system monitoring dataset
df = pd.read_csv("data/system_metrics.csv")

# Select system metrics
features = df[["cpu_usage", "ram_usage", "disk_usage"]]

# Create Isolation Forest model
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

# Train model and detect anomalies
df["anomaly"] = model.fit_predict(features)

# Display anomaly results
print(df[["cpu_usage", "ram_usage", "disk_usage", "anomaly"]])

# Count anomalies
print("\nAnomaly Summary:")
print(df["anomaly"].value_counts())

# Extract anomaly records
anomalies = df[df["anomaly"] == -1]

# Save anomalies to CSV
anomalies.to_csv("data/anomaly_records.csv", index=False)

print("\nAnomaly records saved successfully!")

# Display anomaly count
st.metric(
    "Total Detected Anomalies",
    len(anomalies)
)

# Anomaly Alert
if len(anomalies) > 0:
    st.warning(
        f"Warning! {len(anomalies)} unusual system readings detected."
    )
else:
    st.success("No unusual system activity detected.")