"""Print the raw frames that send_frame.py sends. Linux only; run with sudo.

Usage: sudo python3 receive_frame.py eth0
"""
import socket
import sys

ETHERTYPE = 0x88B5


def parse_frame(frame):
    destination = frame[0:6].hex(":")
    source = frame[6:12].hex(":")
    ethertype = int.from_bytes(frame[12:14], "big")
    payload = frame[14:]
    return destination, source, ethertype, payload


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    protocol = socket.htons(ETHERTYPE)
    with socket.socket(socket.AF_PACKET, socket.SOCK_RAW, protocol) as sock:
        sock.bind((sys.argv[1], 0))
        print("Waiting for frames, Ctrl+C to stop")
        while True:
            frame = sock.recv(2000)
            destination, source, ethertype, payload = parse_frame(frame)
            text = payload.rstrip(b"\x00").decode(errors="replace")
            print(f"{source} -> {destination}  "
                  f"type 0x{ethertype:04x}  {text!r}")


if __name__ == "__main__":
    main()
