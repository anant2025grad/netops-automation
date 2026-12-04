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

def monitor_device(device):
    ip = device['ip']

    ping_result = check_ping(ip)
    port_results = []

    for port in device['ports']:
        result = check_port(ip, port)
        port_results.append(result)

    any_port_reachable = any(
        result['reachable'] for result in port_results
    )

    all_ports_reachable = all(
        result['reachable'] for result in port_results
    )

    if not ping_result['reachable'] and not any_port_reachable:
        status = 'UNREACHABLE'

    elif not ping_result['reachable'] or not all_ports_reachable:
        status = 'DEGRADED'

    else: status = 'ONLINE'

    return {
        'hostname': device['hostname'],
        'ip': ip,
        'type': device['type'],
        'critical': device['critical'],
        'status': status,
        'ping': ping_result,
        'ports': port_results,
        'timestamp': datetime.now(timezone.utc).isoformat()
    }

def monitor_network(devices):
    results = []

    for device in devices:
        print(f'Monitoring {device["hostname"]}...')

        result = monitor_device(device)
        results.append(result)

    return results

