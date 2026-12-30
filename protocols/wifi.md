# Wi-Fi

## What it is for

Wireless networking: web servers, sensor uploads, SSH.

## How it works

The board joins an access point, or acts as one, and then uses ordinary IP networking.

## Wires and voltage

No wiring beyond an antenna or adapter.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | ESP32-S3 module, 2.4 GHz |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | onboard |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | onboard |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | 2.4 GHz 802.11 b/g/n |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | USB adapter, included in some regions |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | add-on M.2 card or USB adapter |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | included M.2 Key-E module |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | onboard 802.11ac |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | onboard 802.11ac |

## Common mistakes

- Using a 5 GHz network with a 2.4 GHz-only board
- Weak power supply during transmission
- Committing Wi-Fi passwords to the repository

## Example: join a network (ESP32, Arduino core)

```cpp
#include <WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.begin("your-network", "your-password");   // never commit real values
  while (WiFi.status() != WL_CONNECTED) delay(500);
  Serial.println(WiFi.localIP());
}

void loop() {}
```
