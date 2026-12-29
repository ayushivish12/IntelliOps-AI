
from fastapi import FastAPI
import pandas as pd
from database import get_anomaly_history

# Create FastAPI application
app = FastAPI(
    title="IntelliOps AI API",
    description="System Monitoring and Anomaly Detection API",
    version="1.0.0"
)


# Home API
@app.get("/")
def home():
    return {
        "message": "Welcome to IntelliOps AI API",
        "status": "Running"
    }


# Get Latest System Metrics
@app.get("/metrics/latest")
def get_latest_metrics():

    df = pd.read_csv("data/system_metrics.csv")

    if df.empty:
        return {"message": "No system metrics available"}

    latest = df.iloc[-1]

    return {
        "timestamp": str(latest["timestamp"]),
        "cpu_usage": float(latest["cpu_usage"]),
        "ram_usage": float(latest["ram_usage"]),
        "disk_usage": float(latest["disk_usage"])
    }


# Get Anomaly History
@app.get("/anomalies")
def get_anomalies():

    history = get_anomaly_history()

    return history.to_dict(orient="records")
