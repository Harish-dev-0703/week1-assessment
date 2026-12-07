import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    users = response.json()

    for user in users[:1]:
        print(user["id"], "-", user["name"], "-", user["email"])

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users/11",timeout=5)

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

except requests.exceptions.Timeout:
    print("Request timed out")

except requests.exceptions.ConnectionError:
    print("Connection error")

response = requests.get("https://jsonplaceholder.typicode.com/users",timeout=5)

users = response.json()

user_details = []

for user in users:
    details = {
        "id": user.get("id"),
        "name": user.get("name"),
        "email": user.get("email"),
        "city": user.get("address", {}).get("city"),
        "company": user.get("company", {}).get("name")
    }

    user_details.append(details)

with open("users.json", "w") as file:
    json.dump(user_details, file, indent=4)

print("users.json created successfully")
