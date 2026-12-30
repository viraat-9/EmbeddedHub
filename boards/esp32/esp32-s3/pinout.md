# Pinout

Disconnect power before wiring. Logic is **3.3 V**.

## Headers

| GPIO | Notes |
|---|---|
| 4–18 | J1: general I/O, ADC, touch (4–14) |
| 43, 44 | UART0 TX, RX |
| 17, 18 | UART1 TX, RX |
| 19, 20 | Native USB D−, D+ |
| 38 | RGB LED on v1.1 (v1.0 uses 48) |
| 35, 36, 37 | Unavailable with WROOM-2 or Octal SPI flash/PSRAM |
| 39–42 | JTAG |
| 0, 3, 45, 46 | Check the datasheet for boot behaviour |

## Default pins in the Arduino core

These can be moved in software. From the [Arduino core](https://github.com/espressif/arduino-esp32/blob/master/variants/esp32s3/pins_arduino.h):

| Bus | Pins |
|---|---|
| I2C | SDA 8, SCL 9 |
| SPI | SS 10, MOSI 11, MISO 13, SCK 12 |

The core file sets the RGB LED to GPIO48, which matches board v1.0. On v1.1 the LED is on GPIO38.
