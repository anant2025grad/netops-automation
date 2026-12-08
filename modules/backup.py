import hashlib
import shutil
import difflib

from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent.parent
BACKUP_DIR = BASE_DIR / 'backups'

def generate_hash(file_path):
    with open(file_path, 'rb') as f:
        content = f.read()

    return hashlib.sha256(content).hexdigest()

def get_latest_backup(hostname):
    device_backup_dir = BACKUP_DIR / hostname

    if not device_backup_dir.exists():
        return None

    backups = sorted(
        device_backup_dir.glob('*.conf')
    )

    if not backups:
        return None

    return backups[-1]

def create_backup(device):
    hostname = device['hostname']
    config_path = BASE_DIR / device['config_file']

    device_backup_dir = BACKUP_DIR / hostname

    device_backup_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    timestamp = datetime.now(timezone.utc).strftime(
        '%Y-%m-%d_%H-%M-%S_%f'
    )

    backup_path = (
        device_backup_dir / f'{timestamp}.conf'
    )

    shutil.copy2(config_path, backup_path)

    return backup_path

def compare_configs(old_path, new_path):
    with open(old_path, 'r') as f:
        old_config = f.readlines()

    with open(new_path, 'r') as f:
        new_config = f.readlines()

    differences = difflib.unified_diff(
        old_config,
        new_config,
        fromfile = 'Prev Config',
        tofile = 'Current Config',
    )

    return ''.join(differences)

def process_backup(device):
    hostname = device["hostname"]
    config_path = BASE_DIR / device["config_file"]

    result = {
        "hostname": hostname,
        "status": None,
        "current_hash": None,
        "previous_hash": None,
        "backup_path": None,
        "drift_detected": False,
        "differences": None,
        "error": None,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }

    try:
        current_hash = generate_hash(config_path)
        result["current_hash"] = current_hash

        latest_backup = get_latest_backup(hostname)

        # First execution: establish initial snapshot
        if latest_backup is None:
            backup_path = create_backup(device)

            result["status"] = "INITIAL_BACKUP"
            result["backup_path"] = str(
                backup_path.relative_to(BASE_DIR)
            )

            return result

        previous_hash = generate_hash(latest_backup)
        result["previous_hash"] = previous_hash

        # Configuration has not changed
        if current_hash == previous_hash:
            result["status"] = "UNCHANGED"
            result["backup_path"] = str(
                latest_backup.relative_to(BASE_DIR)
            )

            return result

        # Configuration drift detected
        result["drift_detected"] = True

        result["differences"] = compare_configs(
            latest_backup,
            config_path
        )

        backup_path = create_backup(device)

        result["status"] = "DRIFT_DETECTED"
        result["backup_path"] = str(
            backup_path.relative_to(BASE_DIR)
        )

        return result

    except OSError as error:
        result["status"] = "ERROR"
        result["error"] = str(error)

        return result

def backup_network(devices):
    results = []

    for device in devices:
        print(
            f"processing config: "
            f"{device['hostname']}..."
        )

        result = process_backup(device)
        results.append(result)

    return results