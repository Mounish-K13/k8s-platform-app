import pandas as pd

df = pd.read_csv("data/metrics.csv")

latest = df.iloc[-1]

cpu = latest["cpu"]
memory = latest["memory"]
restarts = latest["restarts"]

if cpu > 1.5 or memory > 5500:
    severity = "CRITICAL"

elif cpu > 1.0 or memory > 5000:
    severity = "WARNING"

else:
    severity = "NORMAL"

print("Severity:", severity)
