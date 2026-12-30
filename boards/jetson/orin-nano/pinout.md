# Pinout

Disconnect power before wiring. The hardware pages checked give no 40-pin assignments or voltage limits. Read the **Carrier Board Specification** in the [Jetson Download Center](https://developer.nvidia.com/embedded/downloads) before wiring.

## Button header, serial console

| Pin | Connect to |
|---|---|
| 3 (RXD) | Adapter TX |
| 4 (TXD) | Adapter RX |
| 7 | Ground |

## Cameras

`CAM0` supports CSI x2 and `CAM1` x2 or x4. A 15-pin camera needs a 15-to-22-pin cable.
