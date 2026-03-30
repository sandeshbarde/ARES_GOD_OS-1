import json
import os
from datetime import datetime

from core.config import MEMORY_FILE, ENABLE_MEMORY


# ==========================
# CREATE MEMORY FILE
# ==========================

def init_memory():

    if not ENABLE_MEMORY:
        return

    if not os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "w") as f:

            json.dump({

                "user_preferences": {},
                "conversation_history": [],
                "learned_facts": {},
                "tasks": []

            }, f, indent=4)


# ==========================
# LOAD MEMORY
# ==========================

def load_memory():

    init_memory()

    with open(MEMORY_FILE, "r") as f:

        return json.load(f)


# ==========================
# SAVE MEMORY
# ==========================

def save_memory(data):

    if not ENABLE_MEMORY:
        return

    with open(MEMORY_FILE, "w") as f:

        json.dump(data, f, indent=4)


# ==========================
# SAVE CONVERSATION
# ==========================

def remember_conversation(user_text, ai_text):

    data = load_memory()

    data["conversation_history"].append({

        "time": str(datetime.now()),

        "user": user_text,

        "ai": ai_text

    })

    save_memory(data)


# ==========================
# SAVE USER PREFERENCE
# ==========================

def remember_preference(key, value):

    data = load_memory()

    data["user_preferences"][key] = value

    save_memory(data)


# ==========================
# GET USER PREFERENCE
# ==========================

def get_preference(key):

    data = load_memory()

    return data["user_preferences"].get(key)


# ==========================
# SAVE LEARNED FACT
# ==========================

def learn_fact(topic, info):

    data = load_memory()

    data["learned_facts"][topic] = info

    save_memory(data)


# ==========================
# GET LEARNED FACT
# ==========================

def recall_fact(topic):

    data = load_memory()

    return data["learned_facts"].get(topic)


# ==========================
# TASK MEMORY
# ==========================

def save_task(task):

    data = load_memory()

    data["tasks"].append({

        "task": task,
        "time": str(datetime.now()),
        "status": "pending"

    })

    save_memory(data)


def get_tasks():

    data = load_memory()

    return data["tasks"]


def complete_task(task_name):

    data = load_memory()

    for task in data["tasks"]:

        if task["task"] == task_name:

            task["status"] = "done"

    save_memory(data)


# ==========================
# LAST CONVERSATION
# ==========================

def last_conversation(limit=5):

    data = load_memory()

    return data["conversation_history"][-limit:]


# ==========================
# CLEAR MEMORY
# ==========================

def clear_memory():

    if os.path.exists(MEMORY_FILE):

        os.remove(MEMORY_FILE)

    init_memory()


# ==========================
# TEST MEMORY
# ==========================

if __name__ == "__main__":

    init_memory()

    remember_preference("theme", "dark")

    remember_conversation(
        "hello",
        "Hello, I am ARES"
    )

    learn_fact(
        "favorite_language",
        "python"
    )

    print("Memory working ⚡")