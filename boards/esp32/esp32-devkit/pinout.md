# Pinout

Disconnect power before wiring. Logic is **3.3 V**.

## Headers

| GPIO | Notes |
|---|---|
| 34, 35, 36 (VP), 39 (VN) | Input only |
| 25, 26 | DAC |
| 32, 33 | ADC1, touch, 32 kHz crystal |
| 1, 3 | UART0 TX, RX |
| 0 | Boot |
| 6–11 | Connected to flash: do not use |
| 16, 17 | Free on WROOM and SOLO-1 modules, reserved on WROVER |
| 2, 4, 12–15 | ADC2 and touch |
| 5, 18, 19, 21, 22, 23, 27 | General I/O |

## Strapping pins

Their level at reset affects how the chip boots, so be careful what you wire to them.

| GPIO | Default | Controls |
|---|---|---|
| 0 | pull-up | Boot mode: low with GPIO2 low enters download mode |
| 2 | pull-down | Boot mode |
| 12 | pull-down | Flash voltage: keep low at power-on |
| 15 | pull-up | Boot log on UART0 |
| 5 | pull-up | SDIO timing |

## Default pins in the Arduino core

I2C, SPI and UART can be moved to other pins in software. The [Arduino core](https://github.com/espressif/arduino-esp32/blob/master/variants/esp32/pins_arduino.h) uses:

| Bus | Pins |
|---|---|
| I2C | SDA 21, SCL 22 |
| SPI | SS 5, MOSI 23, MISO 19, SCK 18 |
| UART0 | TX 1, RX 3 |

On R2 (PSRAM) modules GPIO16 is not available.
