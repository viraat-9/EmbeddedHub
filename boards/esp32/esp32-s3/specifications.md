# Specifications

| Area | Details |
|---|---|
| Module | ESP32-S3-WROOM-1, -1U or -2 |
| CPU | Dual-core Xtensa LX7 up to 240 MHz, plus ULP coprocessor |
| Memory | 512 KB SRAM; flash and PSRAM depend on the module |
| Wireless | 2.4 GHz Wi-Fi, Bluetooth 5 LE |
| USB | Two Micro-B: USB-to-UART and native USB |
| Logic voltage | 3.3 V |

## Power

Use **only one**: USB (default), the 5V and GND pins, or the 3V3 and GND pins. Combining them can damage the board or supply. The native USB port cannot supply 5 V to peripherals.
