import requests
import json

API_URL = "https://jsonplaceholder.typicode.com/users"


def fetch_users():
    try:
        response = requests.get(API_URL, timeout=10)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.ConnectionError:
        print("API Connection Failed")
        return []

    except requests.exceptions.HTTPError:
        print("Invalid API Response")
        return []

    except Exception as e:
        print("Error:", e)
        return []


def save_users(data):
    try:
        with open("users.json", "w") as file:
            json.dump(data, file, indent=4)

    except Exception as e:
        print("File Write Error:", e)


def load_users():
    try:
        with open("users.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        print("users.json file not found")
        return []

    except json.JSONDecodeError:
        print("Invalid JSON Data")
        return []

    except Exception as e:
        print("File Read Error:", e)
        return []