# GPIO

## What it is for

A pin your code drives high or low, or reads. Buttons, LEDs, relays.

## How it works

Output sets a voltage; input reads one. An unconnected input floats, so use a pull-up or pull-down resistor.

## Wires and voltage

One signal plus a shared ground, at the board's logic voltage.

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../boards/arduino/nano/README.md) | D0–D13, A0–A5 |
| [Arduino UNO R3](../boards/arduino/uno-r3/README.md) | D0–D13, A0–A5 |
| [Arduino UNO R4 WiFi](../boards/arduino/uno-r4-wifi/README.md) | D0–D13, A0–A5 |
| [ESP32-C3-DevKitM-1](../boards/esp32/esp32-c3/README.md) | J1 and J3 headers |
| [ESP32-DevKitC V4](../boards/esp32/esp32-devkit/README.md) | J2 and J3 headers |
| [ESP32-S3-DevKitC-1 (v1.1)](../boards/esp32/esp32-s3/README.md) | J1 and J3 headers |
| [NVIDIA Jetson Nano 2GB Developer Kit](../boards/jetson/nano-2gb/README.md) | 40-pin header (J6) |
| [NVIDIA Jetson Nano 4 GB](../boards/jetson/nano-4gb/README.md) | 40-pin header (J41) |
| [NVIDIA Jetson Orin Nano Developer Kit](../boards/jetson/orin-nano/README.md) | 40-pin header |
| [Raspberry Pi 4 Model B](../boards/raspberry-pi/pi-4/README.md) | 40-pin header |
| [Raspberry Pi 5](../boards/raspberry-pi/pi-5/README.md) | 40-pin header |

## Common mistakes

- Connecting 5 V to a 3.3 V input
- Driving a motor or relay straight from a pin
- Forgetting the LED resistor

## Example: button controls LED (Arduino)

```cpp
const int BUTTON = 2;   // button between pin and GND

void setup() {
  pinMode(BUTTON, INPUT_PULLUP);
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_BUILTIN, digitalRead(BUTTON) == LOW);
}
```

See also the [blink app](../apps/blink/README.md).
