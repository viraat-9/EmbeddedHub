# ESP32-C3-DevKitM-1

A small RISC-V ESP32 board with Wi-Fi and Bluetooth LE. The original part number is marked end-of-life.

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, memory, connectors, power |
| [Pinout](pinout.md) | Headers, pins, voltage levels |
| [Setup](setup.md) | Power, toolchain, first run |
| [Resources](resources.md) | Official documentation |

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio.md) | J1 and J3 headers |
| [UART](../../../protocols/uart.md) | TX (GPIO21), RX (GPIO20) |
| [I2C](../../../protocols/i2c.md) | SDA 8, SCL 9 |
| [SPI](../../../protocols/spi.md) | SS 7, MOSI 6, MISO 5, SCK 4 |
| [PWM](../../../protocols/pwm.md) | header GPIOs |
| [Wi-Fi](../../../protocols/wifi.md) | onboard |
| [Bluetooth](../../../protocols/bluetooth.md) | Bluetooth 5 LE |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
