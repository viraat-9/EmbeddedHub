# Pinout

Disconnect power before wiring. Logic is **3.3 V**.

## Headers

| GPIO | Notes |
|---|---|
| 0, 1 | ADC, 32 kHz crystal |
| 2, 8, 9 | Strapping pins: their level at reset changes boot behaviour |
| 8 | RGB LED |
| 3, 4 | ADC |
| 5–7, 10 | General I/O, JTAG and SPI functions |
| 18, 19 | USB D−, D+ |
| 20, 21 | UART0 RX, TX |

## Default pins in the Arduino core

These can be moved in software. From the [Arduino core](https://github.com/espressif/arduino-esp32/blob/master/variants/esp32c3/pins_arduino.h):

| Bus | Pins |
|---|---|
| I2C | SDA 8, SCL 9 |
| SPI | SS 7, MOSI 6, MISO 5, SCK 4 |

GPIO8 is shared by I2C SDA and the RGB LED, and is also a strapping pin.
