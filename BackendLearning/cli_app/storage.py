import json
import os

file_name = "task.json"

def load_tasks():
    if not os.path.exists(file_name):
        return []
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasklist):
    with open(file_name, "w", encoding="utf-8") as f:
        json.dump(tasklist, f, ensure_ascii=False, indent=2)