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


def check_port(ip, port):
    start_time = time.perf_counter()

    try:
        with socket.create_connection((ip, port), timeout=2):
            elapsed = (time.perf_counter() - start_time) * 1000

            return {
                'port': port,
                'reachable': True,
                'connection_time_ms': round(elapsed, 2),
                'error': None
            }

    except OSError as error:
        return {
            'port': port,
            'reachable': False,
            'connection_time_ms': None,
            'error': str(error)
        }