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
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | SS 7, MOSI 6, MISO 5, SCK 4 |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | SS 5, MOSI 23, MISO 19, SCK 18 |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | SS 10, MOSI 11, MISO 13, SCK 12 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | two buses on J6 |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | pins 19, 21, 23, 24, 26 |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | pins 19, 21, 23, 24, 26 |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | pins 19, 21, 23, 24, 26 |

## Common mistakes

- Wrong SPI mode (clock polarity and phase)
- Swapping MOSI and MISO
- Leaving chip-select unmanaged

## Example: loopback test (Arduino)

Connect MOSI to MISO with a jumper.

```cpp
#include <SPI.h>

void setup() {
  Serial.begin(115200);
  SPI.begin();
}

void loop() {
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
  byte reply = SPI.transfer(0xA5);
  SPI.endTransaction();
  Serial.println(reply, HEX);   // A5 when MOSI is wired to MISO
  delay(1000);
}
```
