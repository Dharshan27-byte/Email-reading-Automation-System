import json
import os

STATE_FILE = "state.json"

def load_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    return {"processed_ids": []}

def save_state(state):
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2)

def is_processed(state, msg_id):
    return msg_id in state["processed_ids"]

def mark_processed(state, msg_id):
    state["processed_ids"].append(msg_id)
