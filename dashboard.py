import streamlit as st
import pandas as pd
import requests
from streamlit_autorefresh import st_autorefresh
from sklearn.ensemble import IsolationForest
from database import (
    initialize_database,
    save_anomalies,
    get_anomaly_history
)

# Dashboard Configuration
st.set_page_config(
    page_title="IntelliOps AI",
    page_icon="🖥️",
    layout="wide"
)

# Initialize Database
initialize_database()

# Auto Refresh
st_autorefresh(
    interval=5000,
    key="dashboard_refresh"
)

# Dashboard Header
st.title("IntelliOps AI - System Monitoring Dashboard")
st.write("AI-Powered Real-Time IT Infrastructure Monitoring")

# Fetch Latest Metrics from FastAPI
API_URL = "http://127.0.0.1:8000"

try:
    response = requests.get(
        f"{API_URL}/metrics/latest",
        timeout=5
    )

    response.raise_for_status()

    latest_api_data = response.json()

    st.success("Connected to FastAPI Backend")

except requests.RequestException as e:

    st.error(f"API Connection Error: {e}")
    st.stop()


# Load complete historical data for charts and ML
df = pd.read_csv("data/system_metrics.csv")

if df.empty:
    st.warning("No system monitoring data available.")
    st.stop()

# Use latest metrics received from API
latest = latest_api_data
if df.empty:
    st.warning("No system monitoring data available.")
    st.stop()

# Latest System Readings
latest = df.iloc[-1]

# System Metrics
col1, col2, col3 = st.columns(3)

col1.metric("CPU Usage", f"{latest['cpu_usage']}%")
col2.metric("RAM Usage", f"{latest['ram_usage']}%")
col3.metric("Disk Usage", f"{latest['disk_usage']}%")

# AI Anomaly Detection
st.subheader("AI Anomaly Detection")

features = df[
    ["cpu_usage", "ram_usage", "disk_usage"]
]

model = IsolationForest(
    contamination=0.05,
    random_state=42
)

df["anomaly"] = model.fit_predict(features)

anomalies = df[df["anomaly"] == -1].copy()

st.metric("Total Detected Anomalies", len(anomalies))

if len(anomalies) > 0:

    st.warning(
        f"Warning! {len(anomalies)} unusual system readings detected."
    )

    # Severity Classification
    def classify_severity(row):

        if row["cpu_usage"] >= 90 or row["ram_usage"] >= 95:
            return "High"

        elif row["cpu_usage"] >= 80 or row["ram_usage"] >= 90:
            return "Medium"

        else:
            return "Low"

    anomalies["severity"] = anomalies.apply(
        classify_severity,
        axis=1
    )

    # Save Anomalies in Database
    save_anomalies(anomalies)

    # Severity Summary
    st.subheader("Anomaly Severity Summary")

    high_count = len(
        anomalies[anomalies["severity"] == "High"]
    )
    medium_count = len(
        anomalies[anomalies["severity"] == "Medium"]
    )
    low_count = len(
        anomalies[anomalies["severity"] == "Low"]
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("High Severity", high_count)
    col2.metric("Medium Severity", medium_count)
    col3.metric("Low Severity", low_count)

    # Severity Visualization
    st.subheader("Anomaly Severity Distribution")

    severity_data = pd.DataFrame({
        "Severity": ["High", "Medium", "Low"],
        "Count": [high_count, medium_count, low_count]
    })

    st.bar_chart(
        severity_data.set_index("Severity")
    )

    # Current Anomaly Records
    st.subheader("Detected Anomaly Records")

    st.dataframe(
        anomalies,
        use_container_width=True
    )

else:
    st.success("No unusual system activity detected.")

# System Health Graph
st.subheader("System Health Overview")

st.line_chart(
    df.set_index("timestamp")[
        ["cpu_usage", "ram_usage", "disk_usage"]
    ]
)

# Recent System Activity
st.subheader("Recent System Activity")

recent_data = df.tail(10).iloc[::-1]

st.dataframe(
    recent_data,
    use_container_width=True
)

# Resource Threshold Health
st.subheader("Resource Threshold Health")

if (
    latest["cpu_usage"] < 80
    and latest["ram_usage"] < 90
    and latest["disk_usage"] < 90
):
    st.success(
        "CPU, RAM and Disk are within configured thresholds."
    )
else:
    st.warning(
        "CPU, RAM or Disk has crossed a configured threshold."
    )

# Last Updated
st.caption(f"Last Recorded: {latest['timestamp']}")

# Persistent Anomaly History
st.subheader("Persistent Anomaly History")

# Fetch Anomaly History from FastAPI
try:
    response = requests.get(
        f"{API_URL}/anomalies",
        timeout=5
    )

    response.raise_for_status()

    history = pd.DataFrame(response.json())

except requests.RequestException as e:
    st.error(f"Unable to fetch anomaly history: {e}")
    history = pd.DataFrame()

st.metric(
    "Total Saved Historical Anomalies",
    len(history)
)
if not history.empty:


    # Convert timestamp into datetime
    history["timestamp"] = pd.to_datetime(history["timestamp"])

    st.subheader("Filter Anomaly History")

    # Severity Filter
    selected_severity = st.selectbox(
        "Select Severity",
        ["All", "High", "Medium", "Low"]
    )

    # Date Filter
    st.subheader("Date-wise Filter")

    min_date = history["timestamp"].min().date()
    max_date = history["timestamp"].max().date()

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            value=min_date,
            min_value=min_date,
            max_value=max_date
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            value=max_date,
            min_value=min_date,
            max_value=max_date
        )

    # Apply Filters
    filtered_history = history[
        (history["timestamp"].dt.date >= start_date)
        & (history["timestamp"].dt.date <= end_date)
    ]

    if selected_severity != "All":
        filtered_history = filtered_history[
            filtered_history["severity"] == selected_severity
        ]

    if start_date > end_date:
        st.error("Start Date cannot be after End Date.")

    else:
        st.dataframe(
            filtered_history,
            use_container_width=True
        )

else:
    st.info("No anomaly history available yet.")
