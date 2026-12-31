"""List the USB devices that Linux has found.

Run on a Raspberry Pi or other Linux computer: python3 usb_list.py
"""

import pathlib
import sys


def read(device, name):
    """Return one sysfs value, or "?" if the device does not have it."""
    path = device / name
    return path.read_text().strip() if path.exists() else "?"


def main():
    """Print the IDs, speed and name of each device."""
    default = "/sys/bus/usb/devices"
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else default)
    for device in sorted(root.glob("*")):
        if not (device / "idVendor").exists():
            continue
        print(f"{device.name:8} "
              f"{read(device, 'idVendor')}:{read(device, 'idProduct')} "
              f"{read(device, 'speed'):>5} Mbit/s  "
              f"{read(device, 'product')}")


if __name__ == "__main__":
    main()
