# PWM

## What it is for

Dimming LEDs, controlling motor speed and servos. A signalling technique rather than a bus.

## How it works

The pin switches rapidly; the duty cycle is the share of time it is high.

## Wires and voltage

One signal and ground.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../boards/arduino/nano/README.md) | D3, D5, D6, D9, D10, D11 |
| [Arduino UNO R3](../boards/arduino/uno-r3/README.md) | D3, D5, D6, D9, D10, D11 |
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | D3, D5, D6, D9, D10, D11 |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | header GPIOs |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | header GPIOs |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | header GPIOs |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | pins 32, 33 |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | pins 15, 32, 33 |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | pins 32, 33 |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | pins 32, 33 |

## Common mistakes

- Powering a motor or servo from the board
- Using a pin without PWM support
- Wrong frequency for a servo

## Example: fade an LED (Arduino)

Wire the LED with a series resistor.

```cpp
const int LED = 9;   // a PWM pin on UNO and Nano; change for other boards

void setup() {
  pinMode(LED, OUTPUT);
}

void loop() {
  for (int duty = 0; duty <= 255; duty++) {
    analogWrite(LED, duty);
    delay(5);
  }
}
```
