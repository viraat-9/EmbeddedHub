# I2C

## What it is for

Short-range bus for many sensors and small displays on two wires.

## How it works

A controller supplies the clock and addresses each device. Each device on the bus needs a distinct address.

## Wires and voltage

SDA, SCL and ground. Both lines need pull-up resistors.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../boards/arduino/nano/README.md) | A4 (SDA), A5 (SCL) |
| [Arduino UNO R3](../boards/arduino/uno-r3/README.md) | A4 (SDA), A5 (SCL) |
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | A4/A5 (`Wire`), Qwiic connector (`Wire1`, 3.3 V) |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | SDA 8, SCL 9 |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | SDA 21, SCL 22 |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | SDA 8, SCL 9 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | two buses on J6 |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | pins 3/5 and 27/28 |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | pins 3 (SDA), 5 (SCL) |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | pins 3 (SDA), 5 (SCL) |

## Common mistakes

- Two devices with the same address
- Missing pull-ups
- Pull-ups to 5 V on a 3.3 V board

## Example: find devices (Arduino, ESP32)

On a Raspberry Pi, enable I2C in `raspi-config` and run `i2cdetect -y 1`.

```cpp
#include <Wire.h>

void setup() {
  Serial.begin(115200);
  Wire.begin();
}

void loop() {
  for (byte address = 8; address < 120; address++) {
    Wire.beginTransmission(address);
    if (Wire.endTransmission() == 0) {
      Serial.print("Found 0x");
      Serial.println(address, HEX);
    }
  }
  delay(3000);
}
```
