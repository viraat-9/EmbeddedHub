# Specifications

| Area | Details |
|---|---|
| Processor | ATmega328, 16 MHz |
| Memory | 32 kB flash (2 kB used by the bootloader), 2 kB SRAM, 1 kB EEPROM |
| I/O | 20 digital-capable, 8 analog inputs (A6, A7 analog only) |
| USB | Mini-B |
| Size | About 45 × 18 mm |
| Logic voltage | 5 V |

## Power

USB, or an external supply on VIN. The datasheet gives VIN as 7–15 V in one place and 7–12 V in another; stay within 7–12 V. A regulated 5 V can go to the 5 V pin.
