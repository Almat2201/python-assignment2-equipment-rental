# Task 11 - Remember a returning user

import json

try:
    with open("username.json", encoding="utf-8") as file:
        username = json.load(file)
except FileNotFoundError:
    # First run: the file does not exist yet.
    username = input("What is your name? ").strip()
    while username == "":
        print("The name cannot be empty.")
        username = input("What is your name? ").strip()
    with open("username.json", "w", encoding="utf-8") as file:
        json.dump(username, file, ensure_ascii=False)
    print(f"Nice to meet you, {username}! I will remember you.")
else:
    print(f"Welcome back to the equipment rental program, {username}!")
