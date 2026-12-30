# UART

## What it is for

Simple serial link between two devices: consoles, GPS modules, debugging.

## How it works

No clock wire. Both ends agree on a baud rate, such as 115200, and a frame format, such as 8N1.

## Wires and voltage

TX to RX, RX to TX, and ground.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../boards/arduino/nano/README.md) | D0 (RX), D1 (TX) |
| [Arduino UNO R3](../boards/arduino/uno-r3/README.md) | D0 (RX), D1 (TX) |
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | D0 (RX), D1 (TX) |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | TX (GPIO21), RX (GPIO20) |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | TX (GPIO1), RX (GPIO3) |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | TX (GPIO43), RX (GPIO44); UART1 on 17, 18 |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | 40-pin header; UART2 on J12 pins 3, 4 |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | pins 8, 10; console header J44 (A02) |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | button header pins 3 (RXD), 4 (TXD) |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | pins 8 (TX), 10 (RX) |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | pins 8, 10; debug connector |

## Common mistakes

- Connecting TX to TX
- Mismatched baud rate
- Mixing 5 V and 3.3 V without level shifting

## Example: echo (Arduino)

Open the serial monitor at 115200 baud. Whatever you type comes back.

```cpp
void setup() {
  Serial.begin(115200);
}

void loop() {
  if (Serial.available()) Serial.write(Serial.read());
}
```
