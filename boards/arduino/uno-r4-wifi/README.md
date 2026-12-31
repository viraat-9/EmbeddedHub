# Arduino UNO R4 WiFi

A 32-bit, 5 V board in the UNO shape, with Wi-Fi, Bluetooth and a 12×8 LED matrix.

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
| [GPIO](../../../protocols/gpio/README.md) | D0–D13, A0–A5 |
| [UART](../../../protocols/uart/README.md) | D0 (RX), D1 (TX) |
| [I2C](../../../protocols/i2c/README.md) | A4/A5 (`Wire`), Qwiic connector (`Wire1`, 3.3 V) |
| [SPI](../../../protocols/spi/README.md) | D10–D13, ICSP header |
| [PWM](../../../protocols/pwm/README.md) | D3, D5, D6, D9, D10, D11 |
| [CAN](../../../protocols/can/README.md) | needs an external transceiver |
| [Wi-Fi](../../../protocols/wifi/README.md) | ESP32-S3 module, 2.4 GHz |
| [Bluetooth](../../../protocols/bluetooth/README.md) | ESP32-S3 module, Bluetooth 5 |
| [USB](../../../protocols/usb/README.md) | USB-C |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
