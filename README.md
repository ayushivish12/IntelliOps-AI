# IntelliOps AI

### AI-Powered Real-Time IT Infrastructure Monitoring & Anomaly Detection System

IntelliOps AI is a Python-based monitoring platform that tracks system resources such as CPU, RAM, and disk usage. It uses Machine Learning (Isolation Forest) to identify unusual system activity and provides an interactive dashboard for monitoring system health and anomaly history.

## Features

- Real-time CPU, RAM, and disk usage monitoring.
- Automatic system metrics collection and CSV logging.
- Machine Learning-based anomaly detection using Isolation Forest.
- Anomaly severity classification: High, Medium, and Low.
- SQLite database for persistent anomaly history.
- FastAPI REST API for accessing system metrics and anomaly records.
- Interactive Streamlit dashboard.
- Anomaly history with severity and date filters.
- System health visualizations.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas & NumPy | Data processing |
| Scikit-learn | Machine Learning |
| Isolation Forest | Anomaly detection |
| FastAPI | REST API backend |
| Streamlit | Interactive dashboard |
| SQLite | Database |
| Plotly | Data visualization |
| psutil | System monitoring |

## Project Structure

```text
IntelliOps-AI/
│
├── data/
│   ├── system_metrics.csv
│   ├── anomaly_records.csv
│   └── system_health_graph.png
│
├── system_monitor.py
├── analyze_metrics.py
├── detect_anomalies.py
├── database.py
├── api.py
├── dashboard.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/ayushivish12/IntelliOps-AI.git
cd IntelliOps-AI
```

2. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Project

Open three terminals in the project directory.

**Terminal 1 – Start system monitoring**

```bash
python system_monitor.py
```

**Terminal 2 – Start FastAPI backend**

```bash
uvicorn api:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

**Terminal 3 – Start Streamlit dashboard**

```bash
streamlit run dashboard.py
```

Dashboard:

http://localhost:8501

## Machine Learning Approach

The project uses the Isolation Forest algorithm to identify unusual patterns in system resource usage.

The model analyzes:
- CPU usage
- RAM usage
- Disk usage

It labels observations as normal or anomalous. Anomaly severity is then assigned using custom threshold-based rules.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/metrics/latest` | Fetch latest system metrics |
| GET | `/anomalies` | Fetch stored anomaly history |


## System Architecture

```mermaid
flowchart TD
    A[System Resources: CPU, RAM, Disk] --> B[System Monitor]
    B --> C[CSV Data Storage]
    C --> D[Isolation Forest ML Model]
    D --> E[Anomaly Detection]
    E --> F[SQLite Database]
    C --> G[FastAPI Backend]
    F --> G
    G --> H[Streamlit Dashboard]
```

## Future Improvements

- Email or real-time anomaly notifications.
- Monitoring multiple systems.
- Model performance evaluation using labelled data.
- Advanced monitoring and reporting features.

## Author

**Ayushi Vishwakarma**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: https://github.com/ayushivish12

---

*Built as a practical AI and Machine Learning project for system monitoring and anomaly detection.*