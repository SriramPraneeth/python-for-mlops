import requests
import time

url = f"https://api.github.com/users/octocat/repos"

page = 1
all_repos = []

while True:

    params = {
        "page": page,
        "per_page": 2
    }

    response = requests.get(url, params=params, timeout=10)
    print(f"page number : {page}")

    remaining = response.headers.get("X-RateLimit-Remaining")
    if response.status_code != 200:
        print(f"Request failed: {response.status_code}")
        break
    data = response.json()
    if not data:
        break
    all_repos.extend(data)
    if "next" not in response.links:
        break
    page += 1
    if remaining == "0":
        reset_time = int(response.headers["X-RateLimit-Reset"])
        wait_time = reset_time - int(time.time()) + 1

        if wait_time > 0:
            print(f"Waiting for {wait_time} seconds")
            time.sleep(wait_time)

print(f"Total repositories collected: {len(all_repos)}")
for repo in all_repos:
    print(repo["name"])