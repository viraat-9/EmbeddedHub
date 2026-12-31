# Ethernet

## What it is for

Wired networking with a stable connection.

## How it works

A cable to a router or switch; the board usually gets an IP address by DHCP.

## Wires and voltage

Standard Ethernet cable.

## Boards

| Board | Pins or connector |
|---|---|
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | Gigabit port |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | Gigabit port (J43) |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | Gigabit port |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | Gigabit port |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | Gigabit port |

## Common mistakes

- Assuming PoE works without the required HAT
- Not checking the link with `ip -br link`

See also: [peer-to-peer Ethernet with static IP addresses](../board_communications/01_ethernet/01_peer_ethernet_peer/01_static/README.md).
