import re
import hashlib
from storage import load_users, save_users

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user():
    users_db = load_users()
    
    print("----- User Registration -----")
    while True:
        username = input("Enter username (min 6 characters): ")
        if len(username) < 6:
            print("Username must be at least 6 characters.")
            continue
        
        if username in users_db:
            print("Username already exists. Please choose another.")
            continue
        
        password = input("Enter password (min 8 characters, must include letters, numbers, and special characters): ")
        if (
            len(password) < 8
            or not re.search(r'[A-Za-z]', password)
            or not re.search(r'[0-9]', password)
            or not re.search(r'[@#$%^&+=]', password)
        ):
            print("Password must be at least 8 characters long, include letters, numbers, and special characters.")
            continue
        
        hashed_password = hash_password(password)
        users_db[username] = {
            "password": hashed_password,
            "attempts": 0,
            "blocked": False
        }
        save_users(users_db)
        print("Registration successful!")
        break

def login_user():
    users_db = load_users()
    
    print("----- User Login -----")
    username = input("Enter username: ")

    if username not in users_db:
        print("Username not found.")
        return None

    if users_db[username]["blocked"]:
        print("This user is blocked due to multiple failed login attempts.")
        return None

    password = input("Enter password: ")
    hashed_password = hash_password(password)

    if hashed_password == users_db[username]["password"]:
        print("Login successful!")
        users_db[username]["attempts"] = 0
        save_users(users_db)
        return username
    else:
        users_db[username]["attempts"] += 1
        remaining = 3 - users_db[username]["attempts"]
        print(f"Invalid password. {remaining} attempts remaining.")

        if users_db[username]["attempts"] >= 3:
            users_db[username]["blocked"] = True
            print("User blocked due to too many failed attempts.")

        save_users(users_db)
        return None