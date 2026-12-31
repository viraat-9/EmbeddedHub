# Raspberry Pi 5

A single-board computer built around a quad-core Arm Cortex-A76, with most I/O handled by Raspberry Pi's RP1 chip. It comes with 1, 2, 4, 8 or 16 GB of RAM; these pages apply to all of them, including the 16 GB board.

## Files in this folder

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Processor, memory, models, power and limits |
| [Pinout](pinout.md) | 40-pin header and board connectors |
| [Getting started](setup.md) | First boot, desktop or headless |
| [Operating systems](software/operating-systems.md) | Images to download |
| [Boot and bootloader](software/boot.md) | Boot sources, NVMe, recovery, clock |
| [Accessories](hardware/accessories.md) | Power, cooling, storage, cameras, HATs |
| [Carrier boards](hardware/carrier-boards.md) | Compute Module 5 and its boards |
| [Troubleshooting](troubleshooting.md) | LED codes and common problems |
| [Resources](resources.md) | Official links |
| [assets/ports.svg](assets/ports.svg) | Port diagram shown below |
| [guide.html](guide.html) | All these pages for a browser |

Details were taken from Raspberry Pi's documentation in December 2026 and have not been tested on a board here.

## Ports

![Raspberry Pi 5 seen from the top, showing where each port is](assets/ports.svg)

| Port | Use |
|---|---|
| 40-pin GPIO header | Sensors and add-on boards; see [pinout](pinout.md) |
| USB-C | Power in |
| 2 × micro-HDMI | Monitors |
| 2 × USB 3.0 (blue) and 2 × USB 2.0 | Keyboards, drives and other devices |
| Ethernet | Wired network |
| microSD slot (underneath) | Operating system card |
| PoE pins | Power over Ethernet with the matching HAT |
| 2 camera/display connectors | Camera or display ribbon cables |
| PCIe connector | NVMe drives and other PCIe add-ons |
| Power button and status LED | Turn on and off; show activity |
| Fan connector | Cooling fan |
| UART connector | Serial debug console |
| RTC battery connector | Keeps the clock running without power |

Positions follow the [official mechanical drawing](https://pip.raspberrypi.com/documents/RP-008347-DS-1-raspberry-pi-5-mechanical-drawing.pdf). Which socket or small connector is which is based on general knowledge of the board; check it against yours.

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio/README.md) | 40-pin header |
| [UART](../../../protocols/uart/README.md) | pins 8, 10; debug connector |
| [I2C](../../../protocols/i2c/README.md) | pins 3 (SDA), 5 (SCL) |
| [SPI](../../../protocols/spi/README.md) | pins 19, 21, 23, 24, 26 |
| [PWM](../../../protocols/pwm/README.md) | pins 32, 33 |
| [Wi-Fi](../../../protocols/wifi/README.md) | onboard 802.11ac |
| [Bluetooth](../../../protocols/bluetooth/README.md) | onboard 5.0 |
| [Ethernet](../../../protocols/ethernet/README.md) | Gigabit port |
| [USB](../../../protocols/usb/README.md) | 2 × USB 3.0, 2 × USB 2.0 |
| [PCIe](../../../protocols/pcie/README.md) | flat connector, Gen 2 x1 |
| [Camera (MIPI CSI-2)](../../../protocols/mipi-csi/README.md) | two four-lane camera or display connectors |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |
