# auth.py - GradgoCipher user registration and login module
# Author: Your Name
# Date: 2025-12-28
# Description: Handles user registration, login, and role assignment.

import os
import json
import getpass
from argon2 import PasswordHasher

# Path to store user data
USER_DB = "data/users.json"

# Create password hasher object
ph = PasswordHasher()

# Load users from file
def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, "r") as f:
            try:
                return json.load(f)
            except:
                return {}
    else:
        return {}

# Save users to file
def save_users(users):
    with open(USER_DB, "w") as f:
        json.dump(users, f, indent=4)

# Register a new user
def register_user():
    users = load_users()
    username = input("Enter a username: ").strip()
    if username in users:
        print("Username already exists. Try another one.")
        return
    password = getpass.getpass("Enter a password: ")
    confirm = getpass.getpass("Confirm password: ")
    if password != confirm:
        print("Passwords do not match!")
        return
    # Hash the password with Argon2
    hashed_pw = ph.hash(password)
    users[username] = {"password": hashed_pw, "role": "candidate"}  # default role
    save_users(users)
    print(f"User '{username}' registered successfully!")

# User login
def login_user():
    users = load_users()
    username = input("Enter username: ").strip()
    if username not in users:
        print("No such user found.")
        return None
    password = getpass.getpass("Enter password: ")
    try:
        # Verify password
        ph.verify(users[username]["password"], password)
        print(f"Login successful! Role: {users[username]['role']}")
        return username, users[username]["role"]
    except:
        print("Incorrect password!")
        return None
