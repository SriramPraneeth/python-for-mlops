import json
import time
import requests
import csv

with open("config.json","r") as file:
    config= json.load(file)

urls = config["urls"]
results = []
for url in urls:
    start_time = time.perf_counter()
    try:
        response = requests.get(url, timeout=10)
        status_code = response.status_code
        if status_code == 200:
            status = "UP"
        else:
            status = "DOWN"
    except requests.exceptions.Timeout:
        status_code = "Timeout"
        status = "DOWN"

    except requests.exceptions.ConnectionError:
        status_code = "Connection Error"
        status = "DOWN"

    except requests.exceptions.RequestException:
        status_code = "Request Error"
        status = "DOWN"
    end_time = time.perf_counter()
    response_time = round((end_time - start_time) * 1000, 2)
    results.append({
        "url": url,
        "status_code": status_code,
        "status": status,
        "response_time_ms": response_time
    })
print(results)
with open("health_report.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["url", "status_code", "status", "response_time_ms"]
    )
    writer.writeheader()
    writer.writerows(results)
