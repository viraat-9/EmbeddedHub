# USB

USB (Universal Serial Bus) connects a computer to keyboards, drives, cameras and boards, and can also power them. One side, the host, is in charge of all traffic.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/usb_list.py](examples/usb_list.py) | Raspberry Pi example |

## Basic words

| Word | Meaning |
|---|---|
| Host | The side that starts every transfer, such as a Raspberry Pi |
| Device | The side that answers, such as a keyboard or an Arduino |
| Hub | Splits one port into several |
| Endpoint | A numbered mailbox inside a device |
| Descriptor | A record a device sends to say what it is |
| Enumeration | The host finding a new device and setting it up |
| Packet | One small block of bits on the wire |

## Wiring

USB is a tree: one host, with devices and hubs below it, up to 127 devices. Use a cable rather than jumper wires.

```mermaid
flowchart LR
    A[Host] -->|cable| B[Hub]
    B -->|cable| C[Keyboard]
```

A USB 2.0 cable has four wires:

| Wire | Job |
|---|---|
| VBUS | 5 V power from the host |
| D+ and D- | Data, as one differential pair |
| GND | Ground |

USB 3 adds more pairs for its faster speeds. A **differential pair** sends a signal as the difference between two wires, which resists noise. Some cables carry only power and no data.

## Speeds

| Name | Rate on the wire |
|---|---|
| Low speed | 1.5 Mbit/s |
| Full speed | 12 Mbit/s |
| High speed (USB 2.0) | 480 Mbit/s |
| USB 3.2 Gen 1 | 5 Gbit/s |
| USB 3.2 Gen 2 | 10 Gbit/s |

The speed you get is that of the slowest part: port, hub, cable or device. Real transfer rates are lower than the rate on the wire.

## The packets

Everything on a USB 2.0 wire is a packet. Each starts with a sync pattern and a **packet ID** (PID) that says what kind it is, and ends with an end-of-packet signal. One exchange usually takes three packets.

```mermaid
sequenceDiagram
    participant H as Host
    participant D as Device
    H->>D: Token: IN, address 5, endpoint 1
    D->>H: Data: the bytes
    H->>D: Handshake: ACK
```

The token packet, sent by the host:

<!-- frame: Sync:8 bits, PID:8 bits, Address:7 bits, Endpoint:4 bits, CRC5:5 bits, End:EOP -->

The data packet:

<!-- frame: Sync:8 bits, PID:8 bits, Data:0 to 1024 bytes, CRC16:16 bits, End:EOP -->

The handshake packet:

<!-- frame: Sync:8 bits, PID:8 bits, End:EOP -->

| Part | Job |
|---|---|
| Sync | Lets the receiver line up its timing (32 bits at high speed) |
| PID | 4 bits of packet type, then the same 4 bits inverted as a check |
| Address | Which device, 0 to 127 (0 is used before one is given) |
| Endpoint | Which mailbox in that device |
| CRC | Detects damaged bits |

A device answers **ACK** (received), **NAK** (not ready, ask again) or **STALL** (something is wrong). A device never speaks first: the host has to ask.

### A real example

The PID for ACK has type bits `0010`. Its check bits are the inverse, `1101`. The whole byte is `1101 0010`, which is `0xD2`.

## The four transfer types

| Type | Used for | Behaviour |
|---|---|---|
| Control | Setup and commands | Every device has it, on endpoint 0 |
| Bulk | Drives, serial adapters | All data arrives, no fixed timing |
| Interrupt | Keyboards, mice | Small data, checked at a regular interval |
| Isochronous | Audio, video | Fixed timing, lost data is not sent again |

## What happens when you plug in

1. The host notices the device and resets it.
2. The host reads its descriptors.
3. The host gives it an address.
4. The host picks a configuration, and Linux loads a driver.

Descriptors hold a **vendor ID** and a **product ID**, such as `1d6b:0002`, and a **class** that says what kind of device it is. Common classes are HID (keyboards, mice), mass storage (drives), CDC (serial ports) and hubs.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi | 1 | The host |
| Any USB device | 1 | Something to find, such as a keyboard |
| USB data cable | 1 | For a board used as the device |
| Powered hub | optional | For devices that draw a lot of power |

A USB 2.0 port supplies up to 500 mA and a USB 3 port up to 900 mA by default. A board may limit the total for all its ports.

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Linux on a Pi or Jetson | Class drivers are built in; `usbutils` for `lsusb` | `lsusb -t` |
| Arduino and ESP32 as a device | The board package, which provides the USB or USB-to-serial side | A new port appears on the computer |
| Computer | USB-to-serial driver for some boards | A new port appears when plugged in |

Many boards do not speak USB directly: a bridge chip turns USB into [UART](../uart/README.md). It may need a driver: [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) or [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html).

## Try it

On a Raspberry Pi, plug in a device and list what is there:

```bash
lsusb
python3 usb_list.py
```

[examples/usb_list.py](examples/usb_list.py) reads what Linux already learned during enumeration and prints each device's IDs, speed and name. To watch a device arrive, run `sudo dmesg -w` and plug it in.

## Common mistakes

- Using a charge-only cable for a board that needs data
- Expecting full speed through a slow hub or cable
- Powering a hungry drive from the board without enough supply
- Connecting two hosts together with an ordinary cable

## Exercises

1. Which side starts a transfer?

   <details><summary>Answer</summary>

   The host, always.
   </details>

2. What is the PID byte if the type bits are `1010`?

   <details><summary>Answer</summary>

   The check bits are `0101`, so the byte is `0101 1010`, which is `0x5A` (the NAK packet).
   </details>

3. Plug a USB 3 drive into a USB 2.0 port and run the script. What speed is shown?

   <details><summary>Answer</summary>

   480, because the port is the slowest part.
   </details>

4. A new board shows up on no port at all. What do you try first?

   <details><summary>Answer</summary>

   A different cable, one known to carry data.
   </details>

## Specifications and references

- [USB 2.0 specification (USB-IF)](https://www.usb.org/document-library/usb-20-specification)
- [USB-IF document library](https://www.usb.org/documents), for USB 3.2 and device classes
- [Linux USB driver documentation](https://docs.kernel.org/driver-api/usb/index.html)
- [`lsusb` manual](https://man7.org/linux/man-pages/man8/lsusb.8.html)

## Boards

| Board | Ports or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | Mini-B, device side |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | USB-B, device side |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | USB-C |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | Micro-USB through a bridge; native pins 18, 19 |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | Micro-USB through a bridge |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | Two Micro-B: bridge and native USB |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | 1 × USB 3.0, 2 × USB 2.0, Micro-USB device |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | USB 3.0 Type-A, Micro-USB (J28) |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | 4 × USB 3.2 Type-A, USB-C data |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | 2 × USB 3.0, 2 × USB 2.0 |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | 2 × USB 3.0, 2 × USB 2.0 |

*The example has not been run on hardware.*
