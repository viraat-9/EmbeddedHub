"""Send one raw Ethernet frame. Linux only; run with sudo.

Usage: sudo python3 send_frame.py eth0 "hello" [destination MAC]
"""
import socket
import sys

ETHERTYPE = 0x88B5  # reserved for local experiments


def mac_bytes(text):
    return bytes.fromhex(text.replace(":", ""))


def build_frame(destination, source, text):
    payload = text.encode()
    if len(payload) > 1500:
        raise ValueError("payload is limited to 1500 bytes")
    payload = payload.ljust(46, b"\x00")  # pad to the minimum size
    header = mac_bytes(destination) + mac_bytes(source)
    return header + ETHERTYPE.to_bytes(2, "big") + payload


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    interface, text = sys.argv[1], sys.argv[2]
    destination = sys.argv[3] if len(sys.argv) > 3 else "ff:ff:ff:ff:ff:ff"
    with open(f"/sys/class/net/{interface}/address") as file:
        source = file.read().strip()
    frame = build_frame(destination, source, text)
    with socket.socket(socket.AF_PACKET, socket.SOCK_RAW) as sock:
        sock.bind((interface, 0))
        sock.send(frame)
    print(f"sent {len(frame)} bytes from {source} to {destination}")


if __name__ == "__main__":
    main()
