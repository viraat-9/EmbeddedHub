"""Send typed lines over a serial port and print the lines that arrive.

Run with pySerial installed: python3 serial_chat.py /dev/ttyAMA0
"""

import sys
import threading

import serial


def receive(link):
    """Print each line from the other end."""
    buffer = b""
    while True:
        buffer += link.read(link.in_waiting or 1)
        while b"\n" in buffer:
            line, buffer = buffer.split(b"\n", 1)
            text = line.decode(errors="replace").rstrip("\r")
            print(f"other: {text}", flush=True)


def main():
    """Open the port and send what is typed."""
    if len(sys.argv) != 2:
        sys.exit("usage: python3 serial_chat.py <port>")
    with serial.Serial(sys.argv[1], 115200, timeout=0.2) as link:
        threading.Thread(target=receive, args=(link,), daemon=True).start()
        try:
            while True:
                link.write((input() + "\n").encode())
        except (EOFError, KeyboardInterrupt):
            print()


if __name__ == "__main__":
    main()
