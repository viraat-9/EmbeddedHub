# Specifications

| Area | Details |
|---|---|
| Module | ESP32-WROOM-32E (other variants differ) |
| CPU | Dual-core Xtensa LX6, up to 240 MHz |
| Memory | 520 KB SRAM, 448 KB ROM, 16 KB RTC SRAM; 4, 8 or 16 MB flash; 2 MB PSRAM on R2 modules |
| Wireless | 2.4 GHz Wi-Fi 802.11 b/g/n; Bluetooth 4.2 Classic and LE |
| Peripherals | 3 × UART, 2 × I2C, SPI, I2S, LED and motor PWM, 12-bit ADC, two 8-bit DACs, touch, TWAI (CAN) |
| USB | Micro-USB through a USB-to-UART bridge |
| Logic voltage | 3.3 V |

## Power

Use **only one**: USB (default), the 5V and GND pins, or the 3V3 and GND pins. Combining them can damage the board or supply.

## Electrical limits (module)

- Supply 3.0–3.6 V; the supply should deliver at least 0.5 A
- Input high from 0.75 × VDD, input low up to 0.25 × VDD
- Wi-Fi transmit peaks reach about 380 mA
