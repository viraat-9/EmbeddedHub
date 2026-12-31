# UART

UART sends bytes between two devices over one wire in each direction, with no clock wire. It is used for serial consoles, GPS receivers and many modules.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/uart_loopback.py](examples/uart_loopback.py) | Raspberry Pi example |
| [examples/uart_echo/uart_echo.ino](examples/uart_echo/uart_echo.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Bit | A single 0 or 1 |
| Byte | 8 bits |
| TX / RX | Transmit and receive pins |
| Baud rate | Signal changes per second; for UART this equals bits per second |
| Frame | One byte plus the extra bits that mark its start and end |

## Wiring

```mermaid
flowchart LR
    A[Board A TX] -->|data| B[Board B RX]
    C[Board B TX] -->|data| D[Board A RX]
```

Cross the wires (TX to RX) and join the grounds. Both ends must use the same voltage, or use a level shifter.

## The frame

The line rests high. A **start bit** pulls it low, the data bits follow with the lowest bit first, an optional **parity bit** follows, then one or two **stop bits** return it high.

<!-- frame: Start:1 bit, Data:8 bits, Parity:0 or 1, Stop:1 or 2 -->

The common setting `8N1` means 8 data bits, no parity, 1 stop bit: 10 bits on the wire for each byte.

| Part | Job |
|---|---|
| Start bit | Tells the receiver to start timing |
| Data | The byte |
| Parity | Optional check: makes the number of ones even or odd |
| Stop bit | Returns the line to rest before the next byte |

### A real example

The letter `A` is `0x41`, binary `01000001`. With 8N1, in the order sent:

```text
start  d0 d1 d2 d3 d4 d5 d6 d7  stop
  0    1  0  0  0  0  0  1  0    1
```

### How fast is it?

At 115200 baud one bit lasts about 8.7 µs, and 10 bits per byte gives 11520 bytes per second.

With no clock wire, each side times the bits itself, so the baud rates must match closely.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi or Arduino | 1 | Runs the example |
| Jumper wire | 1 | Loopback from TX to RX |
| USB-to-UART adapter (3.3 V) | optional | To talk to a computer |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | PL011 serial driver (`ttyAMA`), built in; `python3-serial` | `ls -l /dev/serial* /dev/ttyAMA*` |
| Arduino and ESP32 | `Serial` is built in | Open the serial monitor |
| Computer | USB-to-serial driver, if not already present | A new port appears when plugged in |

A computer may need a driver for the board's USB-to-serial chip: [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) or [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html). Check which chip your board has.

## Try it

Enable the serial port with `sudo raspi-config` (Interface Options, Serial Port): answer No to the login shell and Yes to the hardware. Join TX (pin 8) to RX (pin 10) with a jumper so the Pi hears itself, then run [examples/uart_loopback.py](examples/uart_loopback.py):

```bash
sudo apt install python3-serial
python3 uart_loopback.py /dev/ttyAMA0
```

`/dev/ttyAMA0` is the header UART on a Raspberry Pi 5. On a Pi 4 use `/dev/serial0`. For an Arduino, open [examples/uart_echo/uart_echo.ino](examples/uart_echo/uart_echo.ino) and the serial monitor at 115200.

To connect two boards, see the [serial link guide](../../board_communications/01_ethernet/02_peer_serial_peer/README.md).

## Common mistakes

- TX wired to TX
- Different baud rates, which shows as garbled text
- No shared ground
- Leaving the Linux login console on the port you want to use

## Exercises

1. How many bits are sent for one byte with 8N1?

   <details><summary>Answer</summary>

   10: one start, eight data, one stop.
   </details>

2. How long does it take to send 1000 bytes at 9600 baud with 8N1?

   <details><summary>Answer</summary>

   10000 bits / 9600 = about 1.04 s.
   </details>

3. You see garbled characters. What do you check first?

   <details><summary>Answer</summary>

   That both ends use the same baud rate.
   </details>

4. Remove the jumper and run the loopback again. What happens?

   <details><summary>Answer</summary>

   After one second it prints an empty result, because nothing comes back.
   </details>

## Specifications and references

- No single standard covers UART: framing and voltage are in each chip's datasheet
- [Linux serial driver documentation](https://docs.kernel.org/driver-api/serial/index.html)
- [pySerial documentation](https://pyserial.readthedocs.io/)
- [Arduino Serial](https://docs.arduino.cc/language-reference/en/functions/communication/serial/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | D0 (RX), D1 (TX) |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | D0 (RX), D1 (TX) |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | D0 (RX), D1 (TX) |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | TX (GPIO21), RX (GPIO20) |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | TX (GPIO1), RX (GPIO3) |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | TX (GPIO43), RX (GPIO44); UART1 on 17, 18 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | 40-pin header; UART2 on J12 pins 3, 4 |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | pins 8, 10; console header J44 (A02) |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | button header pins 3 (RXD), 4 (TXD) |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | pins 8 (TX), 10 (RX) |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | pins 8, 10; debug connector |

*The examples have not been run on hardware.*
