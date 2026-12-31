# Accessories and add-on boards

Official parts for the Raspberry Pi 5. Disconnect power before fitting anything.

## Power

| Part | Notes |
|---|---|
| [27 W USB-C supply](https://www.raspberrypi.com/products/27w-power-supply/) | 5 V, 5 A. Recommended |
| [PoE+ HAT](https://www.raspberrypi.com/products/poe-plus-hat/) | Power over the Ethernet cable. Older PoE HATs made for the Pi 4 layout do not fit |
| Clock battery | Rechargeable cell for the `BAT` connector |

## Cooling

The fan plugs into the four-pin connector between the GPIO header and the USB 2.0 ports. It shares the current limit of the USB ports.

| Part | Notes |
|---|---|
| [Active Cooler](https://www.raspberrypi.com/products/active-cooler/) | Heatsink and fan for use without a case. Best for heavy work and overclocking |
| [Case for Raspberry Pi 5](https://www.raspberrypi.com/products/raspberry-pi-5-case/) | Case with a built-in fan |

| Temperature | Fan speed |
|---|---|
| below 50 °C | off |
| 50 °C | 30% |
| 60 °C | 50% |
| 67.5 °C | 70% |
| 75 °C | 100% |

It slows again 5 °C below each step. The processor slows itself between 80 and 85 °C.

## Storage

| Part | Notes |
|---|---|
| [microSD cards](https://www.raspberrypi.com/products/sd-cards/) | 32, 64 or 128 GB, A2 rated, up to SDR104 speed |
| [M.2 HAT+](https://www.raspberrypi.com/documentation/accessories/m2-hat-plus.html) | M Key slot for 2230 and 2242 drives. The Active Cooler fits under it |
| M.2 HAT+ Compact | 2230 drives only. Fits around the case fan, but not over the Active Cooler |
| [SSD Kit](https://www.raspberrypi.com/documentation/accessories/ssd-kit.html) | M.2 HAT+ with a Raspberry Pi SSD |

The standard M.2 HAT+ fits in the official case only with the lid and case fan removed.

## Cameras

The board has two camera or display connectors with 22 narrow pins. Cameras with a 15-pin socket need the 22-to-15-pin cable.

| Camera | Sensor picture size |
|---|---|
| Camera Module 2 (8 MP) | 3280 × 2464 |
| Camera Module 3, standard and wide (12 MP) | 4608 × 2592 |
| High Quality Camera (12 MP, separate lens) | 4056 × 3040 |
| AI Camera (IMX500, runs AI on the sensor) | 4056 × 3040 |
| Global Shutter Camera (for moving things) | 1456 × 1088 |

See [camera protocol](../../../../protocols/mipi-csi/README.md) for wiring and code.

## Displays

| Part | Notes |
|---|---|
| Two micro-HDMI ports | Up to two screens at 4Kp60 |
| [Touch Display 2](https://www.raspberrypi.com/products/touch-display-2/) | 5, 7 or 10 inch touchscreen on a camera or display connector |

## AI

| Part | Notes |
|---|---|
| [AI HAT+](https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html) | Hailo accelerator, 13 or 26 TOPS |
| AI HAT+ 2 | 40 TOPS |
| AI Kit | No longer made; use an AI HAT+ |

These need the PCIe connector, so they cannot share it with an M.2 HAT+. TOPS means trillions of operations per second.

## HATs

A HAT is a board that sits on the 40-pin header. **HAT+** is the newer standard, which the system detects automatically. Official ones include the [Sense HAT](https://www.raspberrypi.com/documentation/accessories/sense-hat.html) (sensors and LED grid), [Build HAT](https://www.raspberrypi.com/documentation/accessories/build-hat.html) (LEGO Technic motors) and [TV HAT](https://www.raspberrypi.com/documentation/accessories/tv-hat.html) (digital TV). Check that a third-party HAT supports the Pi 5, since its GPIO chip differs from earlier boards.
