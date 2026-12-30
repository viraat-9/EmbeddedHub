# ESP32-DevKitC V4

The common starter board for the original ESP32, with Wi-Fi and Bluetooth.

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, memory, connectors, power |
| [Pinout](pinout.md) | Headers, pins, voltage levels |
| [Setup](setup.md) | Power, toolchain, first run |
| [Resources](resources.md) | Official documentation |

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio.md) | J2 and J3 headers |
| [UART](../../../protocols/uart.md) | TX (GPIO1), RX (GPIO3) |
| [I2C](../../../protocols/i2c.md) | SDA 21, SCL 22 |
| [SPI](../../../protocols/spi.md) | SS 5, MOSI 23, MISO 19, SCK 18 |
| [PWM](../../../protocols/pwm.md) | header GPIOs |
| [Wi-Fi](../../../protocols/wifi.md) | onboard |
| [Bluetooth](../../../protocols/bluetooth.md) | onboard, Classic and LE |
| [CAN](../../../protocols/can.md) | TWAI controller, needs a transceiver |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
