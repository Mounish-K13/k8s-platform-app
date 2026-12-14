import pandas as pd
from sklearn.ensemble import IsolationForest
from datetime import datetime
import os

# Read dataset
df = pd.read_csv("data/metrics.csv")

# Features for ML model
features = df[
    ["pods", "nodes", "memory", "cpu", "restarts"]
]

# Train model
model = IsolationForest(
    contamination=0.1,
    random_state=42
)

model.fit(features)

# Predict anomalies
df["anomaly"] = model.predict(features)

# Latest record
latest = df.iloc[-1]

cpu = latest["cpu"]
memory = latest["memory"]
restarts = latest["restarts"]
pods = latest["pods"]
anomaly = latest["anomaly"]

# Default values
severity = "NORMAL"
action = "NO_ACTION"

# Severity Logic
if anomaly == -1:

    if cpu > 4 or memory > 8000 or restarts > 80:
        severity = "CRITICAL"

    elif cpu > 2 or memory > 6000 or restarts > 50:
        severity = "WARNING"

    else:
        severity = "WARNING"

# Decision Engine
if severity == "CRITICAL":

    if cpu > 4:
        action = "SCALE_DEPLOYMENT"

    elif memory > 8000:
        action = "RESTART_DEPLOYMENT"

    elif restarts > 80:
        action = "INVESTIGATE_CRASH_LOOP"

elif severity == "WARNING":

    action = "CHECK_CLUSTER"

# Display
print("\n========== INCIDENT REPORT ==========")
print("Anomaly:", anomaly)
print("Severity:", severity)
print("CPU:", cpu)
print("Memory:", memory)
print("Restarts:", restarts)
print("Recommended Action:", action)

# Create logs directory
os.makedirs("logs", exist_ok=True)

# Incident log
incident = pd.DataFrame([{
    "timestamp": datetime.now(),
    "anomaly": anomaly,
    "severity": severity,
    "cpu": cpu,
    "memory": memory,
    "restarts": restarts,
    "action": action
}])

# Save log
incident.to_csv(
    "logs/incidents.csv",
    mode="a",
    header=not os.path.exists("logs/incidents.csv"),
    index=False
)

print("\nIncident logged successfully.")
