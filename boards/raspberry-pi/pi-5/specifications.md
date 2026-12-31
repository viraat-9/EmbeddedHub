# Specifications

| Area | Details |
|---|---|
| Processor | Broadcom BCM2712, 2.4 GHz quad-core 64-bit Cortex-A76, cryptography extension |
| Cache | 512 KB L2 per core, 2 MB shared L3 |
| GPU | VideoCore VII, OpenGL ES 3.1, Vulkan (see note) |
| Memory | LPDDR4X-4267: 1, 2, 4, 8 or 16 GB |
| Video | Dual 4Kp60 HDMI with HDR, 4Kp60 HEVC decoder |
| Wireless | Dual-band 802.11ac Wi-Fi, Bluetooth 5.0 / BLE |
| Ethernet | Gigabit, PoE+ with a separate HAT |
| USB | 2 × USB 3.0 (5 Gbps), 2 × USB 2.0 |
| Camera / display | 2 × 4-lane MIPI transceivers, any mix of up to two |
| Expansion | PCIe 2.0 x1 (needs an M.2 HAT or adapter), 40-pin header |
| Storage | microSD (SDR104) |
| Other | Real-time clock with external battery, power button |

**Vulkan version:** the product brief says 1.2 and the product page says 1.3.

## Models

| Memory | Revision code | Price |
|---|---|---|
| 1 GB | `a04171` (board 1.1) | $45, from news reports |
| 2 GB | `b04170` (1.0), `b04171` (1.1) | changed during 2026 |
| 4 GB | `c04170`, `c04171` | $60 at launch, raised in 2026 |
| 8 GB | `d04170`, `d04171` | $80 at launch, raised in 2026 |
| 16 GB | `e04171` | [$385 since November 2026](https://www.raspberrypi.com/news/price-rises-for-some-16gb-raspberry-pi-products/) |

Memory shortages raised prices several times in 2026, so check a reseller for the current price. Find your revision with `grep Revision /proc/cpuinfo`.

The Pi 5 was announced in September 2023, and production is promised until at least January 2036.

## Inside the board

| Chip | Job |
|---|---|
| Broadcom BCM2712 | Processor and graphics |
| RP1 | Raspberry Pi's own chip for USB, Ethernet, camera, display and GPIO, joined to the processor by PCIe |
| Renesas DA9091 | Power management, clock and power button |

Compared with the Pi 4, the headphone and composite jack is gone (composite video remains on solder pads), and hardware video decoding covers HEVC (H.265).

## Current used

| Load | Typical |
|---|---|
| Board in use | about 800 mA |
| Camera module | about 250 mA |
| Case fan | about 60 mA |
| All GPIO pins together | at most 50 mA |
| One GPIO pin | at most 16 mA |

## Power

USB-C, 5 V / 5 A, with Power Delivery. The official 27 W supply is recommended.

| Supply | Total current for USB ports and fan |
|---|---|
| 5 V, 5 A | 1.6 A |
| Other compatible supplies, such as 5 V, 3 A | 600 mA |

With a 3 A supply, booting from USB is disabled by default.

## Environment and size

- Operating temperature: 0 °C to 70 °C
- Board: about 85 × 56 mm
- In production until at least January 2036

Use the board in a ventilated space on a non-conductive surface.
