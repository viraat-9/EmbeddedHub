# SPI

SPI is a fast bus for displays, memory cards and sensors. It uses a clock wire and sends in both directions at once.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/spi_loopback.py](examples/spi_loopback.py) | Raspberry Pi example |
| [examples/spi_loopback/spi_loopback.ino](examples/spi_loopback/spi_loopback.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Controller | The device that drives the clock |
| Peripheral | The chip that answers |
| SCK | Clock |
| MOSI / MISO | Data out of the controller / data into the controller. Newer documents may say COPI and CIPO |
| CS or SS | Chip select: held low to pick one peripheral |

## Wiring

```mermaid
flowchart LR
    C[Controller] ---|SCK, MOSI, MISO| A[Peripheral A]
    C ---|SCK, MOSI, MISO| B[Peripheral B]
    C -->|CS0| A
    C -->|CS1| B
```

The clock and data wires are shared. Each peripheral needs its own chip-select wire.

## The transfer

SPI has no addresses, ACK or fixed frame. The controller pulls CS low, gives 8 clock pulses for each byte, and releases CS. On every pulse one bit goes out on MOSI and one comes back on MISO.

<!-- frame: CS low:start, Byte 1:8 clocks, Byte 2:8 clocks, CS high:end -->

What the bytes mean is defined by each chip's datasheet.

### Modes

Both sides must agree when data is read. CPOL is the clock's resting level; CPHA says which edge samples.

| Mode | CPOL | CPHA | Clock rests | Data read on |
|---|---|---|---|---|
| 0 | 0 | 0 | low | rising edge |
| 1 | 0 | 1 | low | falling edge |
| 2 | 1 | 0 | high | falling edge |
| 3 | 1 | 1 | high | rising edge |

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi or Arduino | 1 | Controller |
| Jumper wire | 1 | Loopback from MOSI to MISO |
| SPI module | optional | A real peripheral |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | SPI controller driver and `spidev`, enabled by `raspi-config`; `python3-spidev` | `ls /dev/spidev*` |
| Arduino and ESP32 | `SPI` library, included | Run the loopback sketch |

## Try it

Enable SPI with `sudo raspi-config` (Interface Options). Join MOSI (pin 19) to MISO (pin 21) with a jumper, then run [examples/spi_loopback.py](examples/spi_loopback.py):

```bash
sudo apt install python3-spidev
python3 spi_loopback.py
```

On an Arduino, join MOSI to MISO and open [examples/spi_loopback/spi_loopback.ino](examples/spi_loopback/spi_loopback.ino).

## Common mistakes

- Wrong mode or bit order for the chip
- Clock faster than the chip or the wires allow
- Forgetting a chip-select wire
- Swapping MOSI and MISO

## Exercises

1. How many wires are needed for one controller and three peripherals?

   <details><summary>Answer</summary>

   Six signals: SCK, MOSI, MISO and three chip-selects, plus ground.
   </details>

2. How long do 1000 bytes take at 1 MHz, ignoring gaps?

   <details><summary>Answer</summary>

   8000 clocks, so 8 ms.
   </details>

3. With the jumper in place, what does the program print?

   <details><summary>Answer</summary>

   `received: [165, 60]`, the bytes it sent.
   </details>

4. Remove the jumper. What changes?

   <details><summary>Answer</summary>

   The values no longer match what was sent; often 0 or 255.
   </details>

## Specifications and references

- SPI has no single official standard: follow the peripheral's datasheet
- [Linux spidev documentation](https://docs.kernel.org/spi/spidev.html)
- [Arduino SPI](https://docs.arduino.cc/language-reference/en/functions/communication/SPI/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | D10–D13 |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | D10 (SS), D11 (MOSI), D12 (MISO), D13 (SCK) |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | D10–D13, ICSP header |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | SS 7, MOSI 6, MISO 5, SCK 4 |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | SS 5, MOSI 23, MISO 19, SCK 18 |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | SS 10, MOSI 11, MISO 13, SCK 12 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | two buses on J6 |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | pins 19, 21, 23, 24, 26 |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | pins 19, 21, 23, 24, 26 |

*The examples have not been run on hardware.*
