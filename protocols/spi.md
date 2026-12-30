# SPI

## What it is for

Fast link to displays, memory cards and sensors.

## How it works

The controller clocks data out and in at the same time, and selects a device with its chip-select line.

## Wires and voltage

SCK, MOSI, MISO, one chip-select per device, and ground.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../boards/arduino/nano/README.md) | D10–D13 |
| [Arduino UNO R3](../boards/arduino/uno-r3/README.md) | D10 (SS), D11 (MOSI), D12 (MISO), D13 (SCK) |
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | D10–D13, ICSP header |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | default pins set by your framework |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | default pins set by your framework |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | default pins set by your framework |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | two buses on J6 |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | pins 19, 21, 23, 24, 26 |

## Common mistakes

- Wrong SPI mode (clock polarity and phase)
- Swapping MOSI and MISO
- Leaving chip-select unmanaged
