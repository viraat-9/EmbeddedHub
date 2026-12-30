# Pinout

Disconnect power before wiring. The hardware pages checked give no voltage limits. Read the **Carrier Board Specification** in the [Jetson Download Center](https://developer.nvidia.com/embedded/downloads) before wiring.

## Button header, serial console

| Pin | Connect to |
|---|---|
| 3 (RXD) | Adapter TX |
| 4 (TXD) | Adapter RX |
| 7 | Ground |

## Cameras

`CAM0` supports CSI x2 and `CAM1` x2 or x4. A 15-pin camera needs a 15-to-22-pin cable.

## 40-pin header: GPIO-capable pins

From NVIDIA's [Jetson.GPIO pin data](https://github.com/NVIDIA/jetson-gpio/blob/master/lib/python/Jetson/GPIO/gpio_pin_data.py). Numbers are physical pins. Pins not listed (power, ground and others) are not in that table.

| Pin | Signal | Pin | Signal |
|---|---|---|---|
| 7 | GPIO | 24 | SPI1 CS0 |
| 11 | UART1 RTS | 26 | SPI1 CS1 |
| 12 | GPIO | 29 | GPIO |
| 13 | SPI3 CLK | 31 | GPIO |
| 15 | PWM | 32 | PWM |
| 16 | SPI3 CS1 | 33 | PWM |
| 18 | SPI3 CS0 | 35 | GPIO |
| 19 | SPI1 MOSI | 36 | UART1 CTS |
| 21 | SPI1 MISO | 37 | SPI3 MOSI |
| 22 | SPI3 MISO | 38 | GPIO |
| 23 | SPI1 CLK | 40 | GPIO |
