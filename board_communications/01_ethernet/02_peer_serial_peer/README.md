# Peer-to-peer serial link

Two boards joined by three wires, sending text to each other over [UART](../../../protocols/uart/README.md). No network or IP address is needed.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/serial_chat.py](examples/serial_chat.py) | Two-way chat for Raspberry Pi, Jetson or a computer |
| [examples/esp32_echo/esp32_echo.ino](examples/esp32_echo/esp32_echo.ino) | ESP32 as the other end |

## Check the voltage first

Raspberry Pi, Jetson and ESP32 pins use **3.3 V**. An Arduino UNO or Nano uses **5 V**, which can damage them. To connect a 5 V board to a 3.3 V board, put a level shifter between them.

## Wiring

```mermaid
flowchart LR
    A[Board A TX] -->|data| B[Board B RX]
    C[Board B TX] -->|data| D[Board A RX]
    E[Board A GND] ---|ground| F[Board B GND]
```

| Signal | Raspberry Pi pin | Jetson Nano 4 GB pin | ESP32-DevKitC |
|---|---|---|---|
| TX | 8 (GPIO14) | 8 | GPIO17 |
| RX | 10 (GPIO15) | 10 | GPIO16 |
| GND | 6 | 6 | GND |

On ESP32 modules with PSRAM (WROVER), GPIO16 and 17 are taken: pick two other free pins and change the sketch.

TX always goes to the other board's RX. Do not join the power pins. Wire with both boards switched off.

## Prepare each board

**Raspberry Pi:** run `sudo raspi-config`, choose Interface Options, then Serial Port. Answer No to the login shell and Yes to the hardware, then restart. The port is `/dev/ttyAMA0` on a Pi 5 and `/dev/serial0` on a Pi 4.

**Jetson Nano:** the port on pins 8 and 10 is usually `/dev/ttyTHS1`. Stop the login console on it, then restart:

```bash
sudo systemctl disable --now nvgetty
```

**Both:** install the library and allow your user to open the port, then log in again:

```bash
sudo apt install python3-serial
sudo usermod -aG dialout $USER
```

**ESP32:** upload [examples/esp32_echo/esp32_echo.ino](examples/esp32_echo/esp32_echo.ino). It sends back every line it receives.

## Talk

Run [examples/serial_chat.py](examples/serial_chat.py) on each Linux board, with that board's port:

```bash
python3 serial_chat.py /dev/ttyAMA0
```

Type a line and press Enter. It appears on the other board. Press Ctrl+C to stop.

With an ESP32 as the other end, each line you type comes back starting with `echo:`.

## How a message travels

Each character is one UART frame:

<!-- frame: Start:1 bit, Data:8 bits, Stop:1 bit -->

UART only moves bytes. It does not say where a message ends, so these programs end each message with a **newline** character.

```mermaid
sequenceDiagram
    participant A as Board A
    participant B as Board B
    A->>B: h, e, l, l, o
    A->>B: newline
    B->>A: echo: hello, newline
```

Both ends must use the same settings: here 115200 baud, 8 data bits, no parity, 1 stop bit.

## Using a computer as one end

Use a USB-to-UART adapter set to **3.3 V**: adapter TX to board RX, adapter RX to board TX, and ground to ground. The port is often `/dev/ttyUSB0` on Linux, `/dev/cu.usbserial-*` on macOS and `COM3` or similar on Windows. Install the library with `python3 -m pip install pyserial`, then run the same script.

## Serial or Ethernet?

| | Serial | Ethernet |
|---|---|---|
| Wires | Three jumper wires | One network cable |
| Speed at these settings | About 11 KB/s | Up to 1 Gbit/s |
| Setup | Enable the port | Set addresses |
| Good for | Commands, sensor readings, debugging | Files, video, many programs at once |

Keep serial wires short.

## If it does not work

- **Nothing arrives:** check that TX goes to RX and the grounds are joined.
- **Garbled text:** the baud rates differ, or the ground is missing.
- **Permission denied:** add your user to `dialout` and log in again.
- **Odd login text appears:** the login console is still using the port.
- **One direction works:** check the wire for the other direction.

## Exercises

1. About how long does a 115-byte message take at 115200 baud?

   <details><summary>Answer</summary>

   1150 bits, so about 10 ms.
   </details>

2. Why do the programs send a newline?

   <details><summary>Answer</summary>

   So the receiver knows where the message ends.
   </details>

3. Change the baud rate on one board only. What happens?

   <details><summary>Answer</summary>

   Garbled characters or nothing, because the bit timing no longer matches.
   </details>

## Specifications and references

- [UART in this repository](../../../protocols/uart/README.md)
- [pySerial documentation](https://pyserial.readthedocs.io/)
- [Arduino Serial](https://docs.arduino.cc/language-reference/en/functions/communication/serial/)

*These steps have not been tested on hardware yet.*
