import json
from pathlib import Path
from modules.inventory import load_devices
from modules.monitor import monitor_network

BASE_DIR = Path(__file__).resolve().parent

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


if __name__ == "__main__":
    main()