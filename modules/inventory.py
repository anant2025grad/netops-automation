import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_devices():
    inventory_path = BASE_DIR / "data" / "devices.json"

    with open(inventory_path, "r") as f:
        devices = json.load(f)

    return devices

def load_config(device):
    config_path = BASE_DIR / device["config_file"]

    with open(config_path, "r") as f:
        config = f.read()

        return config