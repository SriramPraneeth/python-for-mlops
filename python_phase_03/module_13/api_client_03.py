import requests
import logging
import time

logging.basicConfig(
    filename = "api_client.log",
    level = logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class APIClient:
    def __init__(self):
        self.session = requests.Session()

        self.session.headers.update({
            "Accept": "application/json",
            "User-Agent": "MLOps-Client"
        })

    def get(self,url):
        for attempt in range(3):
            try:

                response = self.session.get(url, timeout=10)
                logging.info(f"GET response: {response.status_code}")
                if response.status_code not in [500,502,503,504]:
                    return response
                if attempt == 2:
                    return response

                logging.warning("Server error. Retrying GET request")
            except (requests.exceptions.Timeout,requests.exceptions.ConnectionError):
                logging.error("GET request failed")
                if attempt == 2:
                    raise
                logging.warning("Retrying GET request")

    def post(self, url, data):
        for attempt in range(3):
            try:
                response = self.session.post(
                    url, json=data, timeout=10
                )
                logging.info(f"POST response: {response.status_code}")
                return response
            except requests.exceptions.ConnectTimeout:
                logging.error("POST connection timed out")
                if attempt == 2:
                    raise
                logging.warning("Retrying POST request")
            except requests.exceptions.RequestException:
                logging.error("POST request failed")
                raise

    def close(self):
        self.session.close()

client = APIClient()

try:
    get_url = "https://jsonplaceholder.typicode.com/users"

    response = client.get(get_url)

    print("GET Response:")
    print(response.status_code)
    print(response.json())
    post_url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "userId": 1,
        "title": "Learning MLOps",
        "body": "Working with requests.Session"
    }
    response = client.post(post_url, data)
    print("POST Response:")
    print(response.status_code)
    print(response.json())
except requests.exceptions.RequestException:
    print("API request failed")

finally:
    client.close()