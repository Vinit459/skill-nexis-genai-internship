# Week 4 - API Basics
# API matlab dusre program se data maangna.
# Yahan hum free JSONPlaceholder API use kar rahe hain (koi key nahi chahiye).
# Pehle install karo: pip install requests

import requests


def ek_user_lao(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.RequestException:
        print("Internet nahi hai ya API band hai, baad me try karo.")
        return None

    print("Status code:", response.status_code)  # 200 matlab sab theek
    if response.status_code != 200:
        print("Data nahi mila.")
        return None
    return response.json()  # JSON ko Python dictionary bana diya


def pehle_5_users():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
        users = response.json()
    except requests.exceptions.RequestException:
        print("Internet check karo.")
        return
    for user in users[:5]:
        print(user["id"], "-", user["name"], "-", user["email"])


if __name__ == "__main__":
    print("=== Ek user ki detail ===")
    user = ek_user_lao(1)
    if user:
        print("Naam:", user["name"])
        print("Email:", user["email"])
        print("City:", user["address"]["city"])
    print()
    print("=== Pehle 5 users ===")
    pehle_5_users()
