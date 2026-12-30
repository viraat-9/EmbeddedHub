# Pinout

Disconnect power before wiring. Header logic is **5 V**. The Qwiic connector and ESP header are **3.3 V only**.

## Pins

| Pin | Also used for |
|---|---|
| D0, D1 | UART RX, TX |
| D3, D5, D6, D9, D10, D11 | PWM |
| D10–D13 | SPI: CS, COPI, CIPO, SCK |
| A0 | DAC |
| A1–A3 | Op-amp |
| A4, A5 | I2C: SDA, SCL |

Each GPIO can safely handle only **8 mA**.

**CAN pins:** the datasheet disagrees with itself. Its feature list says D4 and D5; its pin table says D10 (TX) and D13 (RX). Check the pinout before wiring.
