# CAN

## What it is for

Robust bus between controllers, common in vehicles and industry.

## How it works

Nodes broadcast messages with identifiers; lower identifiers win arbitration.

## Wires and voltage

The board's controller connects to a transceiver, which drives CANH and CANL. Terminate both ends of the bus.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | needs an external transceiver |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | TWAI controller, needs a transceiver |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | TWAI controller, needs a transceiver |

## Common mistakes

- No transceiver
- Missing 120 Ω termination
- Nodes set to different bit rates
