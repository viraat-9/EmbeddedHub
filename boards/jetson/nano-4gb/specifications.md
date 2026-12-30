# Specifications

## Compute module

- NVIDIA Maxwell GPU with 128 CUDA cores
- Quad-core ARM Cortex-A57 CPU
- 4 GB 64-bit LPDDR4 RAM
- Hardware video encode and decode

Wi-Fi is not built in. It is added with compatible hardware.

## Connectors

Check availability and numbering against the board diagram for your revision.

| Connector | Function |
|---|---|
| J6 | HDMI and DisplayPort |
| J13 | MIPI CSI-2 camera (B01 adds J49) |
| J15 | Fan header |
| J18 | M.2 Key E expansion slot |
| J25 | 5 V DC barrel-jack power input |
| J28 | Micro-USB 2.0: power input or USB device mode, depending on J48 |
| J32 / J33 | USB 3.0 Type-A port stacks |
| J38 | PoE-related header, not a substitute for the normal power input |
| J40 | 8-pin button header (A02) |
| J41 | 40-pin expansion header |
| J43 | Gigabit Ethernet (RJ45) |
| J44 | 3.3 V UART serial-console header (A02) |
| J48 | Power-source selection jumper |
| microSD slot | Boot and operating-system storage |

## Power

| Input | Supply | J48 |
|---|---|---|
| Micro-USB (J28) | Regulated 5 V, at least 2 A | Open |
| Barrel jack (J25) | Regulated 5 V, 4 A recommended | Jumper installed |

Barrel plug: 5.5 mm outer, 2.1 mm inner, center positive.

## Peripherals

| Interface | Typical use |
|---|---|
| USB Type-A | Storage, cameras, network adapters, keyboard, mouse |
| HDMI | Digital video and audio output |
| DisplayPort | Digital display output |
| MIPI CSI-2 | Camera modules, such as compatible IMX219-based cameras |
| Fan header | Fan power, tachometer and PWM control |
| M.2 Key E | Wireless and related expansion modules |
| UART header | Serial console and low-level debugging |

A camera that physically fits may still not work: it depends on the sensor, driver and software release.
