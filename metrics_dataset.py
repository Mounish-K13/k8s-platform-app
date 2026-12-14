import os
import requests
import pandas as pd
from datetime import datetime

PROM_URL = "http://localhost:9090/api/v1/query"

queries = {
    "pods": "count(kube_pod_info)",
    "nodes": "count(kube_node_info)",
    "memory": "sum(container_memory_usage_bytes)/1024/1024",
    "cpu": "sum(rate(container_cpu_usage_seconds_total[5m]))",
    "restarts": "sum(kube_pod_container_status_restarts_total{namespace='default'})"
}

row = {
    "timestamp": datetime.now()
}

for metric, query in queries.items():

    try:
        response = requests.get(
            PROM_URL,
            params={"query": query},
            timeout=10
        )

        result = response.json()

        if len(result["data"]["result"]) > 0:

            value = result["data"]["result"][0]["value"][1]

            if value == "NaN":
                row[metric] = 0
            else:
                row[metric] = float(value)

        else:
            print(f"[WARNING] No data returned for {metric}")
            row[metric] = 0

    except Exception as e:
        print(f"[ERROR] {metric}: {e}")
        row[metric] = 0

if row["cpu"] > 2:
    row["status"] = "warning"
else:
    row["status"] = "normal"

os.makedirs("data", exist_ok=True)

df = pd.DataFrame([row])

file_exists = os.path.exists("data/metrics.csv")

df.to_csv(
    "data/metrics.csv",
    mode="a",
    header=not file_exists,
    index=False
)

print("Metrics Saved")
print(row)
