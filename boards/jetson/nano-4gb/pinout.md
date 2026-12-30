# Pinout

Disconnect power before wiring, and confirm pin 1 on your own board.

## J41: 40-pin expansion header

The layout matches the Raspberry Pi-style header, but GPIO numbering, pin muxing and electrical details differ.

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | 3.3 V | 2 | 5 V |
| 3 | I²C SDA | 4 | 5 V |
| 5 | I²C SCL | 6 | GND |
| 7 | GPIO | 8 | UART TX |
| 9 | GND | 10 | UART RX |
| 11 | GPIO | 12 | GPIO |
| 13 | GPIO | 14 | GND |
| 15 | GPIO | 16 | GPIO |
| 17 | 3.3 V | 18 | GPIO |
| 19 | SPI MOSI | 20 | GND |
| 21 | SPI MISO | 22 | GPIO |
| 23 | SPI SCK | 24 | SPI chip select |
| 25 | GND | 26 | SPI chip select |
| 27 | I²C SDA | 28 | I²C SCL |
| 29 | GPIO | 30 | GND |
| 31 | GPIO | 32 | GPIO / PWM-capable |
| 33 | GPIO / PWM-capable | 34 | GND |
| 35 | I²S / audio | 36 | GPIO |
| 37 | GPIO | 38 | I²S / audio |
| 39 | GND | 40 | I²S / audio |

- Hardware PWM is on pins 32 and 33, according to NVIDIA's Jetson.GPIO library.
- Signal logic is **3.3 V**. Do not apply 5 V to GPIO inputs.
- The 5 V and 3.3 V pins are power rails, not GPIOs.
- These are typical roles. Actual functions depend on pin-mux configuration and software release.
- Physical pin numbers are not Linux GPIO numbers.

### GPIO example

Uses NVIDIA's `Jetson.GPIO` library to toggle physical pin 12. Check the pin's current mux before connecting a circuit.

```python
import Jetson.GPIO as GPIO
import time

PIN = 12  # BOARD (physical header) numbering

GPIO.setmode(GPIO.BOARD)
GPIO.setup(PIN, GPIO.OUT, initial=GPIO.LOW)

try:
    GPIO.output(PIN, GPIO.HIGH)
    time.sleep(1)
    GPIO.output(PIN, GPIO.LOW)
finally:
    GPIO.cleanup()
```

Library documentation on the board: `/opt/nvidia/jetson-gpio/doc/README.txt`

## J40: button header (A02 only)

| Pins | Function | Use |
|---|---|---|
| 1–2 | Power button | Momentary: powers on when auto power-on is disabled |
| 3–4 | Force recovery | Connect during power-on to enter recovery mode |
| 5–6 | Reset | Momentary: resets the system |
| 7–8 | Disable auto power-on | Jumper to require the power button |

Use normally-open momentary buttons for power, reset and recovery. J40 is separate from the 40-pin header. The arrow mark on the board is a clue to pin 1; confirm it against NVIDIA's diagram.

## J48: power-source jumper

| J48 | Power source |
|---|---|
| Open | Micro-USB |
| Jumper installed | Barrel jack (Micro-USB power disabled) |

J48 selects the power source only. It does not disable USB in general.
