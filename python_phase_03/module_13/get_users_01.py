import requests
import json

user_name = input("please enter user name")
url = f"https://api.github.com/users/{user_name}"
try:
    response = requests.get(url, timeout = 10)

    print(response.status_code)
    if response.status_code == 200:
        print(json.dumps(response.json(),indent =4))
    elif response.status_code == 404:
        print(f" Account with User name {user_name} not found please enter a valid user name")
    else:
        print(f"Unexpected status code: {response.status_code}")

except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")