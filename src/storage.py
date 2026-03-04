import json
import os

USER_DATA_FILE = os.path.join(os.path.dirname(__file__), "../data/user.json")

def load_users():
    try:
        with open(USER_DATA_FILE, 'r') as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_users(users_db):
    with open(USER_DATA_FILE, 'w') as file:
        json.dump(users_db, file, indent=4)