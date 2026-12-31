# I2C

I2C connects a controller to many chips, such as sensors and small displays, over just two wires. Each chip has its own address.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/i2c_scan.py](examples/i2c_scan.py) | Raspberry Pi example |
| [examples/i2c_scan/i2c_scan.ino](examples/i2c_scan/i2c_scan.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Controller | The device that starts each exchange and drives the clock |
| Target | A chip that answers, such as a sensor |
| SDA / SCL | The data wire and the clock wire |
| Address | A number, usually 7 bits, that picks one target |
| ACK | A "got it" bit: the receiver pulls the data line low |

## Wiring

```mermaid
flowchart LR
    C[Controller] ---|SDA and SCL| S1[Sensor at 0x48]
    C ---|SDA and SCL| S2[Display at 0x3C]
```

All devices share SDA, SCL and ground. The wires need **pull-up resistors**, because devices only ever pull them low. Many sensor boards already include them.

Common speeds are 100 kbit/s (standard) and 400 kbit/s (fast).

## The frame

A transfer begins with a **start** condition (SDA falls while SCL is high) and ends with a **stop** (SDA rises while SCL is high).

<!-- frame: Start:S, Address:7 bits, R/W:1 bit, ACK:1 bit, Data:8 bits, ACK:1 bit, Stop:P -->

| Part | Job |
|---|---|
| Address | Which chip |
| R/W | 0 writes to the chip, 1 reads from it |
| ACK | The receiver confirms each byte. No ACK after the address means no chip answered |
| Data | One or more bytes, each followed by an ACK |

Data is sent with the highest bit first.

### Reading a sensor register

```mermaid
sequenceDiagram
    participant C as Controller
    participant S as Sensor
    C->>S: start, address + write, register number
    C->>S: repeated start, address + read
    S->>C: data byte
    C->>S: no ACK, then stop
```

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi, Arduino or ESP32 | 1 | Controller |
| I2C sensor or display (3.3 V for Pi and ESP32) | 1 | Target to find |
| Pull-up resistors, often 4.7 kΩ | 2 | Only if the module has none |
| Jumper wires | 4 | Power, ground, SDA, SCL |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | I2C controller driver and `i2c-dev`, enabled by `raspi-config` | `ls /dev/i2c-*` |
| Arduino and ESP32 | `Wire` library, included | Run the scan sketch |
| Each sensor | Usually a library or Linux driver for that chip | See its datasheet |

## Try it

Enable I2C with `sudo raspi-config` (Interface Options). Connect a sensor to SDA (pin 3), SCL (pin 5), 3.3 V and ground.

```bash
sudo apt install i2c-tools python3-smbus2
i2cdetect -y 1
python3 i2c_scan.py
```

The last command runs [examples/i2c_scan.py](examples/i2c_scan.py). On an Arduino or ESP32, open [examples/i2c_scan/i2c_scan.ino](examples/i2c_scan/i2c_scan.ino).

## Common mistakes

- Missing pull-ups
- Two chips with the same address
- Mixing 5 V and 3.3 V without a level shifter
- Using the 8-bit form of an address where the 7-bit form is expected

## Exercises

1. How many wires does I2C need, not counting power?

   <details><summary>Answer</summary>

   Two signals, SDA and SCL, plus a shared ground.
   </details>

2. What is the first byte on the wire to read from address 0x48?

   <details><summary>Answer</summary>

   0x91: the address shifted left once, with the read bit set.
   </details>

3. Nothing shows in the scan. Name two causes.

   <details><summary>Answer</summary>

   Wrong wiring, no power, I2C not enabled, or missing pull-ups.
   </details>

4. How many addresses can 7 bits hold?

   <details><summary>Answer</summary>

   128, of which some are reserved.
   </details>

## Specifications and references

- [NXP I2C-bus specification, UM10204](https://www.nxp.com/docs/en/user-guide/UM10204.pdf)
- [Linux I2C device interface](https://docs.kernel.org/i2c/dev-interface.html)
- [Arduino Wire](https://docs.arduino.cc/language-reference/en/functions/communication/wire/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | A4 (SDA), A5 (SCL) |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | A4 (SDA), A5 (SCL) |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | A4/A5 (`Wire`), Qwiic connector (`Wire1`, 3.3 V) |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | SDA 8, SCL 9 |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | SDA 21, SCL 22 |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | SDA 8, SCL 9 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | two buses on J6 |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | pins 3/5 and 27/28 |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | pins 3 (SDA), 5 (SCL) |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | pins 3 (SDA), 5 (SCL) |

*The examples have not been run on hardware.*
