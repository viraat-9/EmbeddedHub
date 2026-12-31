# GPIO

GPIO (general-purpose input/output) means pins that your program controls directly. It is the first thing to learn on any board.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/button_led.py](examples/button_led.py) | Raspberry Pi example |
| [examples/button_led/button_led.ino](examples/button_led/button_led.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Pin | A metal contact on the board |
| Voltage | The electrical "pressure" on a pin, in volts (V) |
| Ground (GND) | The 0 V reference that both sides of a circuit share |
| High / low | A pin at the supply voltage (1) or at 0 V (0) |
| Current | How much electricity flows, in milliamps (mA) |

## How it works

A pin is either an **output** (your program sets it high or low) or an **input** (your program reads it). GPIO has no frames: it is just one level on one wire. Other protocols are patterns of highs and lows on such pins.

```mermaid
flowchart LR
    B[Button] -->|input pin| P[Board]
    P -->|output pin| L[Resistor and LED]
```

## Floating inputs and pull resistors

An input with nothing connected **floats**: it reads random values. A resistor to the supply (pull-up) or to ground (pull-down) gives it a resting level. With a pull-up and a button to ground, the pin reads high until you press, then low.

Buttons also **bounce**: one press can read as several. Ignore changes for a few tens of milliseconds.

## Wiring and safety

- Know your voltage: the Raspberry Pi, Jetson and ESP32 use 3.3 V; the UNO R3 and Nano use 5 V. 5 V on a 3.3 V pin can destroy it
- Put a resistor, such as 330 Ω, in series with an LED
- A pin supplies only a little current. Drive motors and relays through a transistor or driver

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi with 40-pin header | 1 | Pi 4 or Pi 5 |
| LED and 330 Ω resistor | 1 each | Output |
| Push button | 1 | Input |
| Breadboard and jumper wires | a few | No soldering |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | Pin controller driver built into Raspberry Pi OS; `gpiozero` library | `gpiodetect` (package `gpiod`) |
| Arduino and ESP32 | Built into the board package; nothing to install | Upload the sketch |

## Try it

Wire a button between GPIO2 (pin 3) and ground, and an LED with a 330 Ω resistor from GPIO17 (pin 11) to ground. Run [examples/button_led.py](examples/button_led.py):

```bash
python3 button_led.py
```

On an Arduino, open [examples/button_led/button_led.ino](examples/button_led/button_led.ino). The [blink app](../../apps/blink/README.md) covers more boards.

## Common mistakes

- Forgetting the shared ground
- Using physical pin numbers where the code expects GPIO numbers, or the reverse
- Leaving an input floating

## Exercises

1. A button connects a pin with a pull-up to ground. What does the pin read when pressed?

   <details><summary>Answer</summary>

   Low (0).
   </details>

2. Why does an LED need a resistor?

   <details><summary>Answer</summary>

   To limit the current, which protects the LED and the pin.
   </details>

3. Physical pin 11 of a Raspberry Pi is which GPIO?

   <details><summary>Answer</summary>

   GPIO17.
   </details>

4. Change the program so that pressing the button turns the LED off.

   <details><summary>Answer</summary>

   Swap `led.on` and `led.off`, and call `led.on()` at the start.
   </details>

## Specifications and references

- There is no single GPIO standard: the voltage and current limits are in each chip's datasheet
- [Linux GPIO user-space API](https://docs.kernel.org/userspace-api/gpio/index.html)
- [gpiozero documentation](https://gpiozero.readthedocs.io/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | D0–D13, A0–A5 |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | D0–D13, A0–A5 |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | D0–D13, A0–A5 |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | J1 and J3 headers |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | J2 and J3 headers |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | J1 and J3 headers |
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | 40-pin header (J6) |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | 40-pin header (J41) |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | 40-pin header |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | 40-pin header |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | 40-pin header |

*The examples have not been run on hardware.*
