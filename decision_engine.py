import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv("data/metrics.csv")

features = df[
    ["pods", "nodes", "memory", "cpu", "restarts"]
]

model = IsolationForest(
    contamination=0.1,
    random_state=42
)

model.fit(features)

df["anomaly"] = model.predict(features)

latest = df.iloc[-1]

cpu = latest["cpu"]
memory = latest["memory"]
restarts = latest["restarts"]
pods = latest["pods"]
anomaly = latest["anomaly"]

print("Latest Metrics")
print("CPU:", cpu)
print("Memory:", memory)
print("Restarts:", restarts)
print("Pods:", pods)
print("Anomaly:", anomaly)

if anomaly == -1:

    print("\nAnomaly Detected")

    if cpu > 2.0:
        action = "SCALE_DEPLOYMENT"

    elif memory > 6000:
        action = "RESTART_POD"

    elif restarts > 25:
        action = "CHECK_CRASHING_PODS"

    elif pods < 2:
        action = "RESTORE_REPLICAS"

    else:
        action = "INVESTIGATE_ANOMALY"

else:
    action = "NO_ACTION"

print("Recommended Action:", action)
