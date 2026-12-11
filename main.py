import json
from pathlib import Path
from modules.inventory import load_devices
from modules.monitor import monitor_network
from modules.backup import backup_network

BASE_DIR = Path(__file__).resolve().parent


def run_config_backup():
    devices = load_devices('devices.json')

    print('\nCONFIGURATION BACKUP REPORT')
    print('=' * 50)

    results = backup_network(devices)

    for result in results:
        print(f"\nDevice: {result['hostname']}")
        print(f"Status: {result['status']}")
        print(f"Drift: {result['drift_detected']}")

        if result["backup_path"]:
            print(f"Backup: {result['backup_path']}")

        if result["differences"]:
            print("\nconfig changes:")
            print(result["differences"])

        if result["error"]:
            print(f"Error: {result['error']}")

    output_path = (
            BASE_DIR / "data" / "backup_results.json"
    )

    with open(output_path, "w") as file:
        json.dump(results, file, indent=4)

    print("\nresults saved to data/backup_results.json")


def main():
    devices = load_devices('test_devices.json')

    print()
    print("netops automation system")
    print(f"{len(devices)} devices found")
    print("----")

    results = monitor_network(devices)
    print()
    print('network health report')
    print('----')

    for device in results:
        print(f"\nDevice: {device['hostname']}")
        print(f"IP: {device['ip']}")
        print(f"Status: {device['status']}")

        for port in device["ports"]:
            status = (
                "REACHABLE" if port["reachable"]
                else "UNREACHABLE"
            )

            print(f"  Port {port['port']}: {status}")

            if port["connection_time_ms"] is not None:
                print(
                    f"  Connection time: "
                    f"{port['connection_time_ms']} ms"
                )

    output_path = BASE_DIR / "data" / "results.json"

    with open(output_path, "w") as file:
        json.dump(results, file, indent=4)

    print("\nResults saved to data/results.json")

    run_config_backup()



if __name__ == "__main__":
    main()