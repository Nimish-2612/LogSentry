import streamlit as st
import pandas as pd
import plotly.express as px
import re

from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline 

st.set_page_config(
    page_title = "LogSentry",   
    page_icon = "🔍",
    layout = "wide"
)

st.title("🔍 LogSentry: Anomaly Detection in Logs")
st.caption("AI Powered Log Analysis for Enhanced Security and Performance Monitoring")

LEVELS = {
    "INFO": "1",
    "WARNING": "2",
    "ERROR": "3",
    "CRITICAL": "4"
}

def parse_logs(lines):
    """Parse log lines into a structured DataFrame."""
    records = []
    
    # Regular expression pattern to match log lines
    pattern = re.compile(
        r'^(\d{6})\s+(\d{6})\s+(\d+)\s+'
        r'(INFO|WARN|WARNING|ERROR|FATAL|DEBUG)\s+(.+)$'
    )
    for line in lines:
        match = pattern.match(line.strip())
        
        if not match:
            continue
        
        # Group the matched components
        date,time,pid,level,message = match.groups()
        timestamp = pd.to_datetime(
            f"{date} {time}", format="%y%m%d %H%M%S",
            errors='coerce'
        )
        # Skip rows with invalid timestamps
        if pd.isna(timestamp):
            continue
        
        # Normalize log levels
        if level == "WARN":
            level = "WARNING"
        elif level == "FATAL":
            level = "CRITICAL"
        
        # Append the parsed record to the list
        records.append({
            "timestamp": timestamp,
            "pid": int(pid),
            "level": level,
            "message": message,
            "pid": int(pid),
        })
    return pd.DataFrame(records)


def detect_anomalies(df,contamination):
    """Detect anomalies in the log data using Isolation Forest."""    
    
    df = df.copy()
    df["level_score"] = df["level"].map(LEVELS)
    df["message_length"] = df["message"].str.len()
    df["hour"] = df["timestamp"].dt.hour
    
    features = df[["level_score", "message_length", "hour"]]
    
    # Create a pipeline for preprocessing and anomaly detection
    model = make_pipeline(
        StandardScaler(),
        IsolationForest(contamination=contamination, random_state=42)
    )
    
    # Fit the model and predict anomalies
    df["prediction"] = model.fit_predict(features)
    
    # Mark anomalies in the DataFrame
    df["is_anomaly"] = df["prediction"] == -1
    return df

# Sidebar
st.sidebar.header("Settings")
contamination = st.sidebar.slider(
    "Contamination", 0.01, 0.30, 0.10, 0.01
)
# File uploader
uploaded_file = st.file_uploader("Upload your system Log File", type=["log", "txt"])

sample_logs= """
  -261201 090000 1024 INFO System started successfully
261201 090105 1024 INFO Application server initialized
261201 090210 1025 INFO Database connection established
261201 090315 1026 INFO User admin logged in successfully
261201 091000 1027 WARNING Disk space usage reached 75 percent
261201 091530 1028 INFO Scheduled backup completed successfully
261201 092000 1029 WARNING Memory usage exceeded 80 percent
261201 092500 1030 INFO User 1042 accessed dashboard
261201 093000 1031 ERROR Failed to connect to external API
261201 093015 1031 ERROR API request timed out
261201 093100 1032 INFO Retrying external API connection
261201 093200 1032 INFO External API connection restored
261201 100000 1033 WARNING High CPU utilization detected
261201 100500 1034 INFO System health check completed
261201 101000 1035 ERROR Failed to write application log
261201 101100 1035 ERROR Permission denied while accessing log directory
261201 101500 1036 INFO Log rotation completed
261201 110000 1037 WARNING Unusual number of failed login attempts
261201 110100 1038 ERROR Authentication service unavailable
261201 110200 1038 CRITICAL Multiple unauthorized access attempts detected
261201 110300 1039 CRITICAL Database connection pool exhausted
261201 110400 1040 ERROR Database query execution failed
261201 110500 1041 INFO Database service restarted
261201 111000 1042 WARNING Response time exceeded threshold
261201 120000 1043 INFO Daily report generated successfully
261201 121000 1044 INFO User 1050 logged out
261201 130000 1045 WARNING Disk space usage reached 90 percent
261201 130100 1046 ERROR Failed to create temporary file
261201 130200 1047 CRITICAL Disk space critically low
261201 130300 1048 CRITICAL Application service unexpectedly terminated
261201 130400 1049 INFO Application service restarted successfully
261201 140000 1050 INFO All background jobs completed
261201 150000 1051 WARNING Memory consumption unusually high
261201 160000 1052 ERROR Failed to process incoming request
261201 170000 1053 INFO System health check passed
261201 180000 1054 INFO Application shutdown initiated"""



if uploaded_file:
    lines = uploaded_file.getvalue().decode(
        "utf-8",
        errors="replace"
    ).splitlines()
else:
    lines = sample_logs.splitlines()
    st.info("Using sample logs. Upload a log file to analyze your own data.")

df = parse_logs(lines)

# Check if there are enough valid log entries for analysis
if len(df) < 5:
    st.error("Please upload a log file with at least 5 valid log entries for analysis.")
    st.stop()
    
results = detect_anomalies(df, contamination)

# Metrics 
total = len(results)
anomaly_count = int(results["is_anomaly"].sum())

c1, c2, c3 = st.columns(3)
c1.metric("Total Log Entries", total)
c2.metric("Anomalies Detected", anomaly_count)
c3.metric("Anomaly Percentage", f"{(anomaly_count / total) * 100:.1f}%")

st.divider()

# Charts
left, right = st.columns(2)
with left:
    st.subheader("Log severity distribution")
    
    fig = px.histogram(
        results,
        x="level",
        color="level",
        title="Log Severity Distribution",
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
with right:
    st.subheader("Normal vs Anomalous Log Entries")
    
    chart_data = pd.DataFrame({
        "Status": ["Normal", "Anomaly"],
        "Count": [total - anomaly_count, anomaly_count]
    })
    
    fig = px.pie(
        chart_data,
        names="Status",
        values="Count",
        hole=0.45,
    )
    
    st.plotly_chart(fig, use_container_width=True)

# anomaly Table
st.subheader("🚨 Detected Anomalies")

anomalies = results[results["is_anomaly"]]

if anomalies.empty:
    st.success("No anomalies detected in the log file.")
else:
    st.dataframe(
        anomalies[["timestamp", "level", "message","message_length"]],
        use_container_width=True
    )

st.subheader("All processed logs")
st.dataframe(
    results[["timestamp", "level", "message", "is_anomaly"]],
    use_container_width=True    
)

csv = results.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Processed Logs as CSV",
    csv,
    "processed_logs.csv",
    "text/csv",
)
   
    