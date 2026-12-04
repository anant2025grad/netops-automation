import subprocess
import platform
import socket
import time
from datetime import datetime, timezone

def check_ping(ip):
    flag = '-n' if platform.system() == 'Windows' else '-c'

    try:
        result = subprocess.run(
            ['ping', flag, '1', ip],
            capture_output=True,
            text = True,
            timeout = 5
        )

        return {
            'reachable': result.returncode == 0,
            'error': None if result.returncode == 0 else "no successful ping response"
        }

    except subprocess.TimeoutExpired:
        return {
            'reachable': False,
            'error': "ping timed out"
        }

    except OSError as error:
        return {
            'reachable': False,
            'error': str(error)
        }

    