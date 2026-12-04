from modules.inventory import load_devices, load_config

def main():
    devices = load_devices()

    print("netops automation system")
    print(f"{len(devices)} devices found")
    print("----")

    for device in devices:

        try:
            config = load_config(device)
            print(f"Config \'{device["hostname"]}\' loaded successfully")
            print('- Details -')
        except:
            print("Config: File not Found")

        print(f"Hostname: {device['hostname']}")
        print(f"IP: {device['ip']}")
        print(f"Device Type: {device['type']}"),
        print(f"Critical: {device['critical']}")
        print("----")

if __name__ == "__main__":
    main()