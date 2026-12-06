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