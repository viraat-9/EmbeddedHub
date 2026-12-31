"""Send text and read it back with TX wired to RX.

Usage: python3 uart_loopback.py /dev/ttyAMA0
"""
import sys

import serial

port = sys.argv[1] if len(sys.argv) > 1 else "/dev/serial0"
with serial.Serial(port, 115200, timeout=1) as link:
    link.reset_input_buffer()
    link.write(b"hello\n")
    print("received:", link.readline())
