import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

def load_devices(filename='devices.json'):
    inventory_path = BASE_DIR / "data" / filename

    with open(inventory_path, "r") as f:
        devices = json.load(f)

    return devices

def load_config(device):
    config_path = BASE_DIR / device["config_file"]

    with open(config_path, "r") as f:
        config = f.read()

        return config