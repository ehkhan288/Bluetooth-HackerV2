#!/usr/bin/env python3

import bluetooth
import time

print("===================================")
print("   Bluetooth Scanner V2 (Kali)     ")
print("===================================")

print("\nScanning for nearby Bluetooth devices...\n")

while True:
    try:
        devices = bluetooth.discover_devices(duration=5, lookup_names=True)

        if not devices:
            print("No devices found. Scanning again...\n")
            continue

        print("Found devices:")
        print("------------------------------")

        for addr, name in devices:
            print(f"Name: {name}\nMAC:  {addr}")
            print("------------------------------")

        print("\nWaiting 5 seconds before next scan...\n")
        time.sleep(5)

    except KeyboardInterrupt:
        print("\nScan stopped by user.")
        break
    except Exception as e:
        print(f"Error: {e}")
        break
