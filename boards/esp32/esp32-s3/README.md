# ESP32-S3-DevKitC-1 (v1.1)

A dual-core ESP32 board with native USB, Wi-Fi and Bluetooth LE.

## Files in this folder

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, memory, connectors, power |
| [Pinout](pinout.md) | Headers, pins, voltage levels |
| [Setup](setup.md) | Power, toolchain, first run |
| [Resources](resources.md) | Official documentation |
| [guide.html](guide.html) | All these pages for a browser |

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio/README.md) | J1 and J3 headers |
| [UART](../../../protocols/uart/README.md) | TX (GPIO43), RX (GPIO44); UART1 on 17, 18 |
| [I2C](../../../protocols/i2c/README.md) | SDA 8, SCL 9 |
| [SPI](../../../protocols/spi/README.md) | SS 10, MOSI 11, MISO 13, SCK 12 |
| [PWM](../../../protocols/pwm/README.md) | header GPIOs |
| [CAN](../../../protocols/can/README.md) | TWAI controller, needs a transceiver |
| [Wi-Fi](../../../protocols/wifi/README.md) | 2.4 GHz 802.11 b/g/n |
| [Bluetooth](../../../protocols/bluetooth/README.md) | Bluetooth 5 LE |
| [USB](../../../protocols/usb/README.md) | Two Micro-B: bridge and native USB |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
