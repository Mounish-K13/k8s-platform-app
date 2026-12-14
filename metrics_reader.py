import requests

PROM_URL = "http://localhost:9090/api/v1/query"

queries = {
    "pods": "count(kube_pod_info)",
    "nodes": "count(kube_node_info)",
    "memory": "sum(container_memory_usage_bytes)/1024/1024",
    "cpu": "sum(rate(container_cpu_usage_seconds_total[5m]))"
}

for name, query in queries.items():

    response = requests.get(
        PROM_URL,
        params={"query": query}
    )

    result = response.json()

    value = result["data"]["result"][0]["value"][1]

    print(name, "=", value)
