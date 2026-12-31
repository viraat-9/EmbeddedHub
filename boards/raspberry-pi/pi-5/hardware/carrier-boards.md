# Carrier boards and Compute Module 5

**The Raspberry Pi 5 does not use a carrier board.** It is a complete computer. Its add-ons are [HATs and M.2 boards](accessories.md).

Carrier boards are for the **Compute Module 5 (CM5)**: the same processor as the Pi 5 on a small module without sockets. A carrier (or IO) board adds the sockets you need. Choose it for a product or a custom board.

```mermaid
flowchart LR
    A[CM5 module] <-->|two 100-pin connectors| B[Carrier board]
    B --> C[USB, Ethernet, HDMI, GPIO]
```

## Compute Module 5 variants

| Choice | Options |
|---|---|
| Memory | 2, 4, 8 or 16 GB |
| Built-in eMMC storage | none (**Lite**), 16, 32 or 64 GB |
| Wireless | with or without Wi-Fi and Bluetooth |

Only Lite modules use a microSD card on the carrier.

## Official CM5 IO Board

| Feature | Details |
|---|---|
| Size | 160 × 90 mm |
| Power | USB-C, 5 V 5 A (3 A limits USB devices to 600 mA) |
| Video | 2 full-size HDMI |
| Camera and display | 2 × 22-pin |
| USB | 2 × USB 3.0, plus USB-C 2.0 for writing the eMMC |
| Network | Gigabit Ethernet with PoE header |
| Storage | M.2 M Key (2230 to 2280), microSD for Lite |
| Header | 40-pin GPIO, selectable 1.8 V or 3.3 V |
| Other | Power button, clock battery socket, four-pin fan, jumpers for eMMC boot, EEPROM write and wireless |

Links: [product page](https://www.raspberrypi.com/products/compute-module-5-io-board/), [datasheet](https://datasheets.raspberrypi.com/cm5/cm5io-datasheet.pdf), [design files](https://rpltd.co/cm5io-design-files).

The older CM4 IO Board works with a CM5 with reduced functions, and so does the CM5 IO Board with a CM4.

## Other official parts

| Part | Purpose |
|---|---|
| CM5 IO Case | Metal case with a fan |
| CM5 Cooler | Passive heatsink |
| Antenna Kit | External Wi-Fi antenna; add `dtparam=ant2` to `config.txt` |
| [Smart Display Module](https://www.raspberrypi.com/documentation/accessories/smart-display-module.html) | For signage displays with an Intel SDM slot |

## Third-party carriers

These are not made by Raspberry Pi and have not been checked here. Read the maker's page before buying.

| Board | Stated purpose |
|---|---|
| [Waveshare CM5-IO-BASE-B](https://www.waveshare.com/wiki/CM5-IO-BASE-B) | Bank-card size |
| [Waveshare CM5-PoE-BASE-A](https://www.waveshare.com/cm5-poe-base-a.htm) | Built-in PoE and M.2 |
| [Waveshare CM5-IO-WIRELESS-BASE](https://docs.waveshare.com/CM5-IO-WIRELESS-BASE) | Industrial, cellular modem slot, RS485 and CAN |

More are in the [Powered by Raspberry Pi catalogue](https://www.raspberrypi.com/for-industry/powered-by/product-catalogue/?category=Compute+Modules).

## Writing the system to a CM5

A Lite module boots from microSD like a Pi 5. For eMMC, set the carrier's boot-disable jumper, connect its USB-C port to a computer and use [`rpiboot`](https://github.com/raspberrypi/usbboot) to make the eMMC appear as a drive, then write it with Imager. See [Compute Module documentation](https://www.raspberrypi.com/documentation/computers/compute-module.html).
