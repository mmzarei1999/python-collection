import json
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "bank_data.json")

try:
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
except FileNotFoundError:
    data = {
        "employees": {},
        "customers": {},
        "admin": {}
    }
employees = data["employees"]
customers = data["customers"]
admin = data.get("admin", {})

def save_data():
    data = {
        "employees": employees,
        "customers": customers,
        "admin": admin
    }
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)