import requests

PROM_URL = "http://localhost:9090/api/v1/query"

query = "count(kube_pod_info)"

response = requests.get(
    PROM_URL,
    params={"query": query}
)

result = response.json()
pods = result["data"]["result"][0]["value"][1]

print("Total Pods:", pods)
