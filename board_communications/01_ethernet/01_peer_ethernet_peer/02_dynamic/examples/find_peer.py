"""Print the IPv4 addresses that belong to a host name.

Run on either board: python3 find_peer.py board-b.local
"""

import socket
import sys


def main():
    """Look up the name given on the command line."""
    if len(sys.argv) != 2:
        sys.exit("usage: python3 find_peer.py <name>.local")
    try:
        found = socket.getaddrinfo(sys.argv[1], None, socket.AF_INET)
    except socket.gaierror as error:
        sys.exit(f"{sys.argv[1]} not found: {error}")
    for address in sorted({item[4][0] for item in found}):
        print(address)


if __name__ == "__main__":
    main()
