import requests
import time
import numpy as np

url = "http://127.0.0.1:5001/predict"

features = {
    "feature1": 85,
    "feature2": 75,
    "feature3": 90
}
latencies = []
for i in range(100):

    try:
        start_time = time.perf_counter()
        response = requests.post(url, json=features, timeout=10)
        end_time = time.perf_counter()
        latency = (end_time - start_time) * 1000
        if response.status_code == 200:
            latencies.append(latency)
    except requests.exceptions.RequestException:
        print(f"Request {i + 1} failed")

print(f"Successful requests: {len(latencies)}")
print(f"Failed requests: {100 - len(latencies)}")
if latencies:
    print(f"Minimum latency: {np.min(latencies):.2f} ms")
    print(f"Maximum latency: {np.max(latencies):.2f} ms")
    print(f"Average latency: {np.mean(latencies):.2f} ms")
    print(f"Median latency: {np.median(latencies):.2f} ms")