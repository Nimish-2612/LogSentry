# LogSentry 🔍
### ML-Based DevOps Log Anomaly Detection Dashboard

LogSentry is an interactive log monitoring dashboard built with Python and Streamlit. It uses **Isolation Forest**, an unsupervised machine learning algorithm, to identify unusual patterns in application and system logs.

The dashboard transforms raw log files into structured data, highlights potential anomalies, and provides interactive visualizations to help developers investigate unusual system behavior.

<p align="center">
  <em>Turn raw logs into actionable insights.</em>
</p>

---

## 🚀 Live Demo

**Live Application:** https://logsentrystreamlit-run-app-py-server.onrender.com

**GitHub Repository:** https://github.com/Nimish-2612/LogSentry

---

## 📸 Features

- **Log Parsing:** Converts supported raw log entries into structured, analyzable data.
- **ML-Based Anomaly Detection:** Uses Isolation Forest to identify statistically unusual log entries.
- **Adjustable Sensitivity:** Configure the anomaly detection contamination parameter through the dashboard.
- **Interactive Dashboard:** View log statistics and potential anomalies through interactive visualizations.
- **Severity Analysis:** Analyze the distribution of INFO, WARNING, ERROR, and CRITICAL logs.
- **Anomaly Investigation:** Inspect flagged entries alongside their timestamps, process IDs, severity levels, and messages.
- **CSV Export:** Download processed logs and anomaly results for further analysis.
- **Sample Dataset:** Explore the dashboard using the included sample log file.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web dashboard |
| Pandas | Data processing and manipulation |
| Scikit-learn | Isolation Forest anomaly detection |
| Plotly | Interactive data visualizations |
| Regular Expressions | Log parsing and preprocessing |

---

## 🧠 How It Works

LogSentry follows a simple log analysis pipeline:

1. **Input:** Users upload a supported `.log` or `.txt` file, or use the sample logs.
2. **Parsing:** Raw log entries are parsed into structured fields such as timestamp, process ID, severity, and message.
3. **Feature Extraction:** Numerical features are extracted from each log entry.
4. **Anomaly Detection:** Isolation Forest evaluates the entries and identifies statistical outliers.
5. **Visualization:** Results are presented through interactive charts, metrics, and an anomaly investigation table.
6. **Export:** Users can download the processed results as a CSV file.

### Anomaly Detection

LogSentry uses the Isolation Forest algorithm from Scikit-learn.

Unlike supervised learning approaches, Isolation Forest does not require a labeled training dataset. It identifies observations that are relatively easy to isolate from the rest of the data.

The current implementation uses three features:

- **Severity Score:** Numerical representation of the log severity level.
- **Message Length:** Length of the log message.
- **Hour:** Hour extracted from the log timestamp.

The model produces an anomaly prediction for each parsed log entry.

### Detection Sensitivity

The dashboard exposes the `contamination` parameter, which controls the expected proportion of anomalies in the dataset.

A higher contamination value generally results in more entries being flagged, while a lower value makes detection more selective.

---

## 📂 Project Structure

```text
LogSentry/
│
├── app.py                 # Main Streamlit application
├── sample_logs.log        # Sample application logs
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
└── .gitignore             # Git ignore configuration
```

---

## ⚙️ Getting Started

Follow these steps to run LogSentry locally.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/LogSentry.git
cd LogSentry
```

### 2. Create a virtual environment

```bash
python -m venv log_sentry_venv
```

Activate the environment:

**Windows (PowerShell):**

```powershell
.\log_sentry_venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source log_sentry_venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

---

## 📄 Supported Log Format

The current parser supports compact log entries in the following format:

```text
YYMMDD HHMMSS PID LEVEL MESSAGE
```

Example:

```text
261201 090000 1024 INFO System started successfully
261201 090105 1024 INFO Application server initialized
261201 091000 1027 WARNING Disk space usage reached 75 percent
261201 093000 1031 ERROR Failed to connect to external API
261201 110200 1038 CRITICAL Multiple unauthorized access attempts detected
```

### Supported Severity Levels

| Level | Description |
|---|---|
| INFO | General informational events |
| WARNING | Potentially unusual or noteworthy events |
| ERROR | Application or operation errors |
| CRITICAL | Severe application or system events |

---

## 📊 Dashboard Overview

The dashboard provides:

- Total number of parsed log entries.
- Number of potential anomalies detected.
- Number of entries flagged by the ML model.
- Severity distribution visualization.
- Normal versus anomalous log distribution.
- Detailed anomaly records.
- Downloadable CSV results.

---

## ⚠️ Limitations

LogSentry is a lightweight anomaly detection prototype intended for exploratory log analysis.

- An anomaly does not necessarily indicate a security incident or system failure.
- Isolation Forest identifies statistical outliers based on the selected numerical features; it does not understand the semantic meaning of log messages.
- Detection results depend on the quality and characteristics of the input data.
- The current parser supports the documented compact log format rather than every logging format.
- The contamination parameter influences the number of entries expected to be anomalous.

The results should be treated as potential investigation signals rather than confirmed incidents.

---

## 🔮 Future Improvements

Potential areas for further development include:

- Support for additional log formats.
- Semantic log analysis using NLP or embedding-based approaches.
- More advanced anomaly detection techniques.
- Time-series anomaly visualization.
- Log clustering and recurring error pattern identification.
- Real-time log ingestion and monitoring.

---

## 👨‍💻 Author

**Nimish Sharma**


---

## 📜 License

This project is open-source and available for educational and portfolio purposes. No formal license has been added yet.
