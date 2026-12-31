"""Show the PCIe devices and the speed of each link.

Run on a Raspberry Pi 5 or Jetson: python3 pcie_link.py
"""

import pathlib
import sys


def read(device, name):
    """Return one sysfs value, or "?" if it cannot be read."""
    try:
        return (device / name).read_text().strip()
    except OSError:
        return "?"


def main():
    """Print the IDs and link state of each device."""
    default = "/sys/bus/pci/devices"
    root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else default)
    for device in sorted(root.glob("*")):
        print(f"{device.name} {read(device, 'vendor')}:"
              f"{read(device, 'device')} class {read(device, 'class')}")
        for label, prefix in (("now", "current"), ("most", "max")):
            print(f"  {label:4} {read(device, prefix + '_link_speed')}, "
                  f"x{read(device, prefix + '_link_width')}")


if __name__ == "__main__":
    main()
