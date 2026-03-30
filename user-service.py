import requests
import json

API_KEY = "sk-1234567890abcdef"  # hardcoded API key
DB_PASSWORD = "admin123"  # hardcoded password

def get_user(user_id):
    # no input validation
    response = requests.get(f"http://api.example.com/users/{user_id}")
    data = json.loads(response.text)
    return data["user"]  # no error handling if key doesn't exist

def calculate_discount(price, discount):
    # no check for division by zero or negative values
    final_price = price - (price / discount)
    return final_price

def save_user_to_db(username, password):
    # SQL injection vulnerability
    query = f"INSERT INTO users VALUES ('{username}', '{password}')"
    print(f"Executing: {query}")
    return True

def process_items(items):
    result = []
    for i in range(len(items)):
        # inefficient, should use enumerate
        item = items[i]
        result.append(item * 2)
    return result

def login(username, password):
    users = {"admin": "admin123", "user": "password"}  # passwords in plain text
    if users[username] == password:  # no check if username exists
        return True
    return False
