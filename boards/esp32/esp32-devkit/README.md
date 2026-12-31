# ESP32-DevKitC V4

The common starter board for the original ESP32, with Wi-Fi and Bluetooth.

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
| [GPIO](../../../protocols/gpio/README.md) | J2 and J3 headers |
| [UART](../../../protocols/uart/README.md) | TX (GPIO1), RX (GPIO3) |
| [I2C](../../../protocols/i2c/README.md) | SDA 21, SCL 22 |
| [SPI](../../../protocols/spi/README.md) | SS 5, MOSI 23, MISO 19, SCK 18 |
| [PWM](../../../protocols/pwm/README.md) | header GPIOs |
| [Wi-Fi](../../../protocols/wifi/README.md) | onboard |
| [Bluetooth](../../../protocols/bluetooth/README.md) | onboard, Classic and LE |
| [CAN](../../../protocols/can/README.md) | TWAI controller, needs a transceiver |
| [USB](../../../protocols/usb/README.md) | Micro-USB through a bridge |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
