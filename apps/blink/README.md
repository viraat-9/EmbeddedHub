# Blink

## Goal

Turn an LED on and off: the first test that the toolchain, the board and a GPIO pin work.

## Files in this folder

| File | Contents |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [arduino/blink.ino](arduino/blink.ino) | Arduino sketch |
| [esp32/blink.ino](esp32/blink.ino) | ESP32 sketch |
| [raspberry-pi/blink.py](raspberry-pi/blink.py) | Raspberry Pi script |
| [jetson/blink.py](jetson/blink.py) | Jetson script |

## Protocols used

[GPIO](../../protocols/gpio/README.md)

## Boards

| Board | Code | Tested |
|---|---|---|
| Arduino UNO R3, UNO R4 WiFi, Nano | [arduino/blink.ino](arduino/blink.ino) | no |
| ESP32 DevKitC, S3, C3 | [esp32/blink.ino](esp32/blink.ino) | no |
| Raspberry Pi 4, Pi 5 | [raspberry-pi/blink.py](raspberry-pi/blink.py) | no |
| Jetson Nano, Orin Nano | [jetson/blink.py](jetson/blink.py) | no |

## Parts and wiring

The Arduino boards use the onboard LED. For the others, wire a GPIO through a 330 Ω resistor to an LED, then to ground:

| Board | Pin used by the code |
|---|---|
| ESP32 boards | GPIO4 |
| Raspberry Pi | GPIO17 (physical pin 11) |
| Jetson | physical pin 12 |

A Jetson pin may not supply enough current to light an LED well; drive it through a transistor or buffer if it stays dim.

## Run it

- **Arduino and ESP32:** open the sketch in the Arduino IDE, choose the board and upload. ESP32 boards need the ESP32 board package.
- **Raspberry Pi:** `python3 raspberry-pi/blink.py` (uses `gpiozero`)
- **Jetson:** `python3 jetson/blink.py` (uses `Jetson.GPIO`)
