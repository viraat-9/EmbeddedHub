# Bluetooth

## What it is for

Short-range wireless to phones and sensors.

## How it works

Bluetooth LE devices advertise, connect and exchange small values. Classic Bluetooth is a separate mode that not every chip has.

## Wires and voltage

No wiring beyond an antenna or adapter.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | ESP32-S3 module, Bluetooth 5 |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | Bluetooth 5 LE |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | onboard, Classic and LE |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | Bluetooth 5 LE |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | onboard 5.0 |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | onboard 5.0 |

## Common mistakes

- Expecting classic Bluetooth on an LE-only chip
- Assuming LE and classic are compatible
