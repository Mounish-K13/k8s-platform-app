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

anomalies = df[df["anomaly"] == -1]

print("\n=== ANOMALIES DETECTED ===")
print(anomalies[
    ["timestamp","pods","memory","cpu","restarts"]
])
print(df["anomaly"].value_counts())
