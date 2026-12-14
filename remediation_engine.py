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

if latest["anomaly"] == -1:

    print("\n⚠️ ANOMALY DETECTED")

    cpu = latest["cpu"]
    memory = latest["memory"]
    restarts = latest["restarts"]
    pods = latest["pods"]

    if cpu > 2:
        print("Recommended Action:")
        print("kubectl scale deployment nginx-app --replicas=10")

    elif memory > 6000:
        print("Recommended Action:")
        print("kubectl rollout restart deployment nginx-app")

    elif restarts > 50:
        print("Recommended Action:")
        print("kubectl get pods")
        print("kubectl describe pod <pod-name>")

    elif pods > 50:
        print("Recommended Action:")
        print("Investigate abnormal pod growth")

else:
    print("Cluster Healthy")
