
import sqlite3
import os
import pandas as pd

DB_PATH = "data/intelliops.db"


# Create database and table
def initialize_database():

    os.makedirs("data", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS anomaly_history (
            timestamp TEXT PRIMARY KEY,
            cpu_usage REAL,
            ram_usage REAL,
            disk_usage REAL,
            severity TEXT
        )
    """)

    conn.commit()
    conn.close()


# Save detected anomalies
def save_anomalies(anomalies):

    initialize_database()

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    for _, row in anomalies.iterrows():

        cursor.execute("""
            INSERT OR IGNORE INTO anomaly_history
            (timestamp, cpu_usage, ram_usage, disk_usage, severity)
            VALUES (?, ?, ?, ?, ?)
        """, (
            str(row["timestamp"]),
            float(row["cpu_usage"]),
            float(row["ram_usage"]),
            float(row["disk_usage"]),
            str(row["severity"])
        ))

    conn.commit()
    conn.close()


# Fetch saved anomaly history
def get_anomaly_history():

    initialize_database()

    conn = sqlite3.connect(DB_PATH)

    history = pd.read_sql_query(
        "SELECT * FROM anomaly_history ORDER BY timestamp DESC",
        conn
    )

    conn.close()

    return history

