# Pinout

Disconnect power before wiring. Signals are **3.3 V**.

## 40-pin header (J6)

Two 3.3 V and two 5 V power pins, 2 × I2C, 2 × SPI, UART, I2S and GPIO. I2C has 2.2 kΩ pull-ups; other signals pass through TXB0108 level shifters. Pins start as GPIO except I2C and UART; change functions with Jetson-IO. See the user guide for pin positions.

## J12 button header (1 × 12)

| Pins | Function |
|---|---|
| 1 (−), 2 (+) | Power LED |
| 3, 4 | UART2 RX, TX |
| 5–6 | Disable auto power-on |
| 7–8 | Reset |
| 9–10 | Force Recovery (hold while powering on) |
| 11–12 | Power button |

An optional solder-on J11 header (2 × 4) offers power (1–2), recovery (3–4), reset (5–6) and auto power-on disable (7–8).
