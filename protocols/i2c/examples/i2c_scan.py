"""List the I2C addresses that answer on bus 1. Run: python3 i2c_scan.py"""
from smbus2 import SMBus

with SMBus(1) as bus:
    for address in range(0x08, 0x78):
        try:
            bus.read_byte(address)
        except OSError:
            continue
        print(f"found 0x{address:02x}")
