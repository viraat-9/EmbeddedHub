# Wi-Fi

Wi-Fi is wireless networking, defined by the IEEE 802.11 standards. It carries the same IP traffic as [Ethernet](../ethernet/README.md) over radio.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/wifi_join/wifi_join.ino](examples/wifi_join/wifi_join.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Access point | The device others connect to, usually part of a router |
| Station | A device that joins, such as your board |
| SSID | The network name |
| Channel | The slice of radio spectrum in use |
| WPA2 / WPA3 | Security that requires a password and encrypts traffic |

## Joining a network

```mermaid
sequenceDiagram
    participant B as Board
    participant A as Access point
    A->>B: beacon with the network name
    B->>A: authentication and association
    A->>B: key handshake (password check)
    B->>A: DHCP request
    A->>B: IP address
```

## The frame

A Wi-Fi data frame differs from an Ethernet frame: it needs more addresses, because the access point relays it.

<!-- frame: Frame control:2, Duration:2, Address 1:6, Address 2:6, Address 3:6, Sequence:2, Body:0-2304, FCS:4 -->

| Field | Job |
|---|---|
| Frame control | Frame type and flags |
| Duration | How long the air will be busy |
| Addresses | Receiver, transmitter, and the original source or final destination |
| Sequence | Spots repeated frames |
| Body | The encrypted data |
| FCS | CRC-32 check |

Sizes are in bytes, and newer frame types add fields.

Radio is shared, so a device listens before sending, and the receiver sends an acknowledgement. Without one, the frame is sent again.

## Bands

2.4 GHz reaches further and is crowded. 5 GHz is faster with shorter range. The ESP32 boards here use 2.4 GHz only.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Board with Wi-Fi, or a USB adapter | 1 | Station |
| Access point or router | 1 | The network |
| Antenna | if the board needs one | Some Jetson kits and modules |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | `brcmfmac` driver and firmware, built in; NetworkManager | `nmcli device status` shows `wlan0` |
| ESP32 | `WiFi` library in the ESP32 board package | Sketch prints an IP address |
| Jetson or USB adapter | Driver for the adapter's chip; check it supports Linux on Arm before buying | `lsusb`, then `nmcli device status` |

## Try it

```bash
nmcli device wifi list
sudo nmcli device wifi connect "your-network" password "your-password"
ip -4 addr show wlan0
```

The password typed this way is kept in your shell history. On an ESP32, open [examples/wifi_join/wifi_join.ino](examples/wifi_join/wifi_join.ino), and do not commit real credentials.

## Common mistakes

- A 2.4 GHz-only board looking for a 5 GHz network
- Committing the network password to Git
- Weak power supply during transmit
- Assuming the IP address never changes

## Exercises

1. What does SSID mean in plain words?

   <details><summary>Answer</summary>

   The name of the network.
   </details>

2. Your ESP32 cannot see a network that your laptop can. Name a likely cause.

   <details><summary>Answer</summary>

   The network is 5 GHz only.
   </details>

3. Why does a Wi-Fi receiver acknowledge frames when Ethernet does not?

   <details><summary>Answer</summary>

   Radio loses frames much more often, and the sender cannot detect collisions.
   </details>

4. Find the signal strength of networks near your Pi.

   <details><summary>Answer</summary>

   The SIGNAL column of `nmcli device wifi list`.
   </details>

## Specifications and references

- [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) by Dilum Sanjaya: an interactive site about internet protocols
- [IEEE 802.11 working group](https://www.ieee802.org/11/)
- [Wi-Fi Alliance](https://www.wi-fi.org/)
- [nmcli manual](https://networkmanager.dev/docs/api/latest/nmcli.html)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | ESP32-S3 module, 2.4 GHz |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | onboard |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | onboard |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | 2.4 GHz 802.11 b/g/n |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | USB adapter, included in some regions |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | add-on M.2 card or USB adapter |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | included M.2 Key-E module |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | onboard 802.11ac |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | onboard 802.11ac |

*The examples have not been run on hardware.*
