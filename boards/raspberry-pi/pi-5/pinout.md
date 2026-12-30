# Pinout

Disconnect power before wiring.

## 40-pin header

| Pin | Function | Pin | Function |
|---|---|---|---|
| 1 | 3.3 V | 2 | 5 V |
| 3 | GPIO2 (SDA) | 4 | 5 V |
| 5 | GPIO3 (SCL) | 6 | GND |
| 7 | GPIO4 (GPCLK0) | 8 | GPIO14 (TXD) |
| 9 | GND | 10 | GPIO15 (RXD) |
| 11 | GPIO17 | 12 | GPIO18 (PCM clock) |
| 13 | GPIO27 | 14 | GND |
| 15 | GPIO22 | 16 | GPIO23 |
| 17 | 3.3 V | 18 | GPIO24 |
| 19 | GPIO10 (MOSI) | 20 | GND |
| 21 | GPIO9 (MISO) | 22 | GPIO25 |
| 23 | GPIO11 (SCLK) | 24 | GPIO8 (CE0) |
| 25 | GND | 26 | GPIO7 (CE1) |
| 27 | GPIO0 (HAT ID, reserved) | 28 | GPIO1 (HAT ID, reserved) |
| 29 | GPIO5 | 30 | GND |
| 31 | GPIO6 | 32 | GPIO12 (PWM0) |
| 33 | GPIO13 (PWM1) | 34 | GND |
| 35 | GPIO19 (PCM frame) | 36 | GPIO16 |
| 37 | GPIO26 | 38 | GPIO20 (PCM in) |
| 39 | GND | 40 | GPIO21 (PCM out) |

- Logic is **3.3 V and not 5 V tolerant**.
- Total current across all GPIO pins: 50 mA.
- GPIO2 and GPIO3 have fixed 1.8 kΩ pull-ups.
- Physical pin numbers differ from GPIO numbers.

## Fan connector (4-pin JST-SH)

| Pin | Signal |
|---|---|
| 1 | 5 V |
| 2 | PWM |
| 3 | GND |
| 4 | Tachometer |

By default the fan starts at 50 °C (30%) and reaches full speed at 75 °C.

## Other connectors

- **RTC battery (J5, labelled BAT):** use the official rechargeable lithium manganese cell. Never use lithium-ion; non-rechargeable cells are not recommended.
- **PCIe:** FPC connector, single lane.
- **Debug UART:** dedicated connector, 115200 8N1 by default.
