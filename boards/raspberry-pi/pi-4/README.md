# Raspberry Pi 4 Model B

A single-board computer with a quad-core Arm Cortex-A72. Predecessor of the [Raspberry Pi 5](../pi-5/README.md).

## Files in this folder

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, memory, connectors, power |
| [Pinout](pinout.md) | Headers, pins, voltage levels |
| [Setup](setup.md) | Power, toolchain, first run |
| [Resources](resources.md) | Official documentation |
| [guide.html](guide.html) | All these pages for a browser |

## Ports

![Raspberry Pi 4 Model B seen from the top, showing where each port is](assets/ports.svg)

| Port | Use |
|---|---|
| 40-pin GPIO header | Sensors and add-on boards; see [pinout](pinout.md) |
| USB-C | Power in |
| 2 × micro-HDMI | Monitors |
| 2 × USB 3.0 (blue) and 2 × USB 2.0 | Keyboards, drives and other devices |
| Ethernet | Wired network |
| microSD slot (underneath) | Operating system card |
| PoE pins | Power over Ethernet with the matching HAT |
| Camera (CSI) | Camera ribbon cable |
| Display (DSI) | Display ribbon cable |
| 3.5 mm jack | Audio and composite video |

Positions follow the [official mechanical drawing](https://datasheets.raspberrypi.com/rpi4/raspberry-pi-4-mechanical-drawing.pdf). Which socket is which is based on general knowledge of the board; check it against yours.

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio/README.md) | 40-pin header |
| [UART](../../../protocols/uart/README.md) | pins 8 (TX), 10 (RX) |
| [I2C](../../../protocols/i2c/README.md) | pins 3 (SDA), 5 (SCL) |
| [SPI](../../../protocols/spi/README.md) | pins 19, 21, 23, 24, 26 |
| [PWM](../../../protocols/pwm/README.md) | pins 32, 33 |
| [Wi-Fi](../../../protocols/wifi/README.md) | onboard 802.11ac |
| [Bluetooth](../../../protocols/bluetooth/README.md) | onboard 5.0 |
| [Ethernet](../../../protocols/ethernet/README.md) | Gigabit port |
| [USB](../../../protocols/usb/README.md) | 2 × USB 3.0, 2 × USB 2.0 |
| [Camera (MIPI CSI-2)](../../../protocols/mipi-csi/README.md) | one two-lane connector |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |

Sources checked: December 2026. Tested on hardware: no.
