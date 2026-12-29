import psutil
import csv
import os
import time
from datetime import datetime

# Create data folder
os.makedirs("data", exist_ok=True)

file_path = "data/system_metrics.csv"

# Check whether CSV already exists
file_exists = os.path.exists(file_path)

with open(file_path, "a", newline="") as file:

    writer = csv.writer(file)

    if not file_exists or os.path.getsize(file_path) == 0:
        writer.writerow([
            "timestamp",
            "cpu_usage",
            "ram_usage",
            "disk_usage",
            "bytes_sent",
            "bytes_received"
        ])

    print("INTELLIOPS AI - DATA COLLECTION STARTED")

    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent
            disk = psutil.disk_usage("C:\\").percent

            network = psutil.net_io_counters()
            timestamp = datetime.now()

            writer.writerow([
                timestamp,
                cpu,
                ram,
                disk,
                network.bytes_sent,
                network.bytes_recv
            ])

            file.flush()

            print(
                f"Time: {timestamp.strftime('%H:%M:%S')} | "
                f"CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%"
            )

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nData collection stopped.")