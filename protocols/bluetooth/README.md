# Bluetooth

Bluetooth is short-range wireless. This page concentrates on Bluetooth Low Energy (LE), used by sensors and wearables.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/ble_hello/ble_hello.ino](examples/ble_hello/ble_hello.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Classic / LE | Two different radios under one name. Classic suits audio and serial streams; LE suits small, infrequent data |
| Peripheral | Advertises itself, such as a sensor |
| Central | Scans and connects, such as a phone |
| GATT | How LE organises data into services and characteristics |
| UUID | A long number that identifies a service or characteristic |

## How two devices talk

```mermaid
sequenceDiagram
    participant S as Sensor
    participant P as Phone
    S->>P: advertisement: here I am
    P->>S: connect
    P->>S: which services do you have?
    S->>P: services and characteristics
    P->>S: read a characteristic
    S->>P: value
```

A **service** groups related values. A **characteristic** is one value you can read, write or be notified about.

## The packet

An LE packet on the basic 1 Mbit/s radio:

<!-- frame: Preamble:1, Access address:4, PDU:2-257, CRC:3 -->

| Field | Size in bytes | Job |
|---|---|---|
| Preamble | 1 | Lets the receiver get in step |
| Access address | 4 | Identifies the connection, or advertising |
| PDU | 2 to 257 | A header and the data |
| CRC | 3 | Error check |

The radio works at 2.4 GHz and hops between channels to avoid interference.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| ESP32 board | 1 | Peripheral |
| Raspberry Pi, computer or phone with LE | 1 | Central |
| USB cable with data lines | 1 | To upload the sketch |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| ESP32 | `BLEDevice` library in the ESP32 board package | Sketch uploads and advertises |
| Raspberry Pi | HCI driver, firmware and the BlueZ service, built in | `bluetoothctl show` |
| Computer | Built-in or USB adapter with its driver | Bluetooth appears in system settings |

A computer may need a driver for the board's USB-to-serial chip: [CP210x](https://www.silabs.com/developer-tools/usb-to-uart-bridge-vcp-drivers) or [CH340](https://www.wch-ic.com/downloads/CH341SER_ZIP.html). Check which chip your board has.

## Try it

Put the sketch [examples/ble_hello/ble_hello.ino](examples/ble_hello/ble_hello.ino) on an ESP32, then scan from the Pi:

```bash
bluetoothctl --timeout 10 scan on
```

Look for `EmbeddedHub`. A phone app that browses LE services can connect and read the value `hello`. Anyone nearby can read it.

## Common mistakes

- Using Classic code on an LE-only chip: of the ESP32 boards here, only the classic ESP32 has both
- Trying to pair when the device only needs to be connected
- Weak power supply
- Sending secrets over an unencrypted characteristic

## Exercises

1. Which side advertises, the peripheral or the central?

   <details><summary>Answer</summary>

   The peripheral.
   </details>

2. What is the difference between a service and a characteristic?

   <details><summary>Answer</summary>

   A service is a group; a characteristic is one value inside it.
   </details>

3. Can an ESP32-C3 use Bluetooth Classic?

   <details><summary>Answer</summary>

   No, it supports LE only.
   </details>

4. Change the value the board offers and read it again.

   <details><summary>Answer</summary>

   Edit the text in `setValue`, upload, and reconnect.
   </details>

## Specifications and references

- [Bluetooth Core specification and others](https://www.bluetooth.com/specifications/specs/)
- [Raspberry Pi configuration](https://www.raspberrypi.com/documentation/computers/configuration.html)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | ESP32-S3 module, Bluetooth 5 |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | Bluetooth 5 LE |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | onboard, Classic and LE |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | Bluetooth 5 LE |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | onboard 5.0 |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | onboard 5.0 |

*The examples have not been run on hardware.*
