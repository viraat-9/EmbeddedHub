# ESP32-C3-DevKitM-1

A small RISC-V ESP32 board with Wi-Fi and Bluetooth LE. The original part number is marked end-of-life.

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
| [UART](../../../protocols/uart/README.md) | TX (GPIO21), RX (GPIO20) |
| [I2C](../../../protocols/i2c/README.md) | SDA 8, SCL 9 |
| [SPI](../../../protocols/spi/README.md) | SS 7, MOSI 6, MISO 5, SCK 4 |
| [PWM](../../../protocols/pwm/README.md) | header GPIOs |
| [Wi-Fi](../../../protocols/wifi/README.md) | onboard |
| [Bluetooth](../../../protocols/bluetooth/README.md) | Bluetooth 5 LE |
| [USB](../../../protocols/usb/README.md) | Micro-USB through a bridge; native pins 18, 19 |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
