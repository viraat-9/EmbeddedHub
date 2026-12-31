# NVIDIA Jetson Nano 4 GB Developer Kit

A compact Linux computer with a GPU compute module on a carrier board, used for edge AI, computer vision and robotics. This page covers the original 4 GB kit, not the 2 GB model.

## Files in this folder

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Module, connectors, power, interfaces |
| [Pinout](pinout.md) | 40-pin header, J40 buttons, J48 jumper |
| [Setup](setup.md) | Power, OS, display, networking, diagnostics |
| [Resources](resources.md) | Official documentation and downloads |
| [Bring-up log](projects/bring-up-log.md) | Notes from one specific board |
| [guide.html](guide.html) | All these pages, except the bring-up log, for a browser |

## Carrier-board revisions: A02 and B01

| | A02 | B01 |
|---|---|---|
| Camera connectors (MIPI CSI-2) | One (J13) | Two (J13, J49) |
| Button header | J40, 8-pin | J50, different arrangement |

Check the revision printed on your board before wiring. The J40 pin mapping does not apply to B01.

## Protocols

| Protocol | Pins or connector |
|---|---|
| [GPIO](../../../protocols/gpio/README.md) | 40-pin header (J41) |
| [UART](../../../protocols/uart/README.md) | pins 8, 10; console header J44 (A02) |
| [I2C](../../../protocols/i2c/README.md) | pins 3/5 and 27/28 |
| [SPI](../../../protocols/spi/README.md) | pins 19, 21, 23, 24, 26 |
| [PWM](../../../protocols/pwm/README.md) | pins 32, 33 |
| [Wi-Fi](../../../protocols/wifi/README.md) | add-on M.2 card or USB adapter |
| [Ethernet](../../../protocols/ethernet/README.md) | Gigabit port (J43) |
| [USB](../../../protocols/usb/README.md) | USB 3.0 Type-A, Micro-USB (J28) |
| [PCIe](../../../protocols/pcie/README.md) | M.2 Key E (J18) |
| [Camera (MIPI CSI-2)](../../../protocols/mipi-csi/README.md) | J13; B01 adds J49 |

## Apps

| App | What it shows |
|---|---|
| [Blink](../../../apps/blink/README.md) | GPIO output |
