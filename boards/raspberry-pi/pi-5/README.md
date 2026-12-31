# Raspberry Pi 5

A single-board computer built around a quad-core Arm Cortex-A76, with most I/O handled by Raspberry Pi's RP1 chip. It comes with 1, 2, 4, 8 or 16 GB of RAM; these pages apply to all of them, including the 16 GB board.

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, connectivity, power, mechanical |
| [Pinout](pinout.md) | 40-pin header, fan, battery and other connectors |
| [Setup](setup.md) | Power, OS install, headless access, PCIe, updates |
| [Resources](resources.md) | Official documentation |

Details were taken from Raspberry Pi's documentation in December 2026 and have not been tested on a board here.

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio.md) | 40-pin header |
| [UART](../../../protocols/uart.md) | pins 8, 10; debug connector |
| [I2C](../../../protocols/i2c.md) | pins 3 (SDA), 5 (SCL) |
| [SPI](../../../protocols/spi.md) | pins 19, 21, 23, 24, 26 |
| [PWM](../../../protocols/pwm.md) | pins 32, 33 |
| [Wi-Fi](../../../protocols/wifi.md) | onboard 802.11ac |
| [Bluetooth](../../../protocols/bluetooth.md) | onboard 5.0 |
| [Ethernet](../../../protocols/ethernet/README.md) | Gigabit port |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |
