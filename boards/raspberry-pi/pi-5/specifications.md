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
