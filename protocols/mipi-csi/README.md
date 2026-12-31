# Camera (MIPI CSI-2)

MIPI CSI-2 carries pictures from a camera sensor to a processor over a short flat ribbon cable. It is how the Raspberry Pi and Jetson camera connectors work.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/capture_photo.py](examples/capture_photo.py) | Raspberry Pi example |

## Basic words

| Word | Meaning |
|---|---|
| MIPI | The alliance that writes the specification |
| CSI-2 | Camera Serial Interface, version 2: the protocol |
| D-PHY | The common electrical layer under CSI-2 |
| Lane | One differential pair carrying data |
| Sensor | The chip that turns light into numbers |
| RAW | Sensor values before they are made into a normal picture |
| ISP | The part that turns RAW values into a picture |

## Wiring

The cable holds two separate things: a fast one-way path for pictures and a slow [I2C](../i2c/README.md) path for settings.

```mermaid
flowchart LR
    A[Camera sensor] -->|clock and data lanes| B[Processor]
    B -->|I2C settings| A
```

| Signal | Job |
|---|---|
| Clock lane | One differential pair that times the data |
| Data lanes | One to four pairs carrying the picture |
| I2C | Sets exposure, size and frame rate |
| Power and ground | Feed the camera |

## The packets

A picture is sent line by line. A **short packet** marks an event such as the start or end of a picture, and a **long packet** carries data.

A short packet is 4 bytes:

<!-- frame: Data ID:1 byte, Value:2 bytes, ECC:1 byte -->

A long packet:

<!-- frame: Data ID:1 byte, Word count:2 bytes, ECC:1 byte, Data:0 to 65535 bytes, Checksum:2 bytes -->

| Part | Job |
|---|---|
| Data ID | 2 bits of virtual channel and 6 bits of data type |
| Value | For frame start and end, the picture number |
| Word count | How many data bytes follow |
| ECC | Repairs a one-bit error in the header |
| Data | Usually one line of the picture |
| Checksum | Detects damaged data |

A **virtual channel** lets several streams share one link.

### A real example

| Data type | Meaning |
|---|---|
| `0x00` | Frame start |
| `0x01` | Frame end |
| `0x2A` | RAW8 |
| `0x2B` | RAW10 |

One picture goes like this:

```mermaid
sequenceDiagram
    participant C as Camera
    participant P as Processor
    C->>P: Frame start (short packet)
    C->>P: Line 1 (long packet)
    C->>P: Line 2, and so on (long packets)
    C->>P: Frame end (short packet)
```

### How much data is that?

A 1920 × 1080 picture in RAW10 uses 10 bits per pixel. One line is 1920 × 10 / 8 = 2400 bytes. At 30 pictures per second that is 2400 × 1080 × 30 = about 78 MB/s, before packet headers.

## Cables and connectors

| Board | Connector |
|---|---|
| Raspberry Pi 4 | 15-pin, two lanes |
| Raspberry Pi 5 | 22-pin narrow; a 15-pin camera needs a 22-to-15 cable |
| Jetson Orin Nano kit | 22-pin; a 15-pin camera needs a 15-to-22-pin cable |

Raspberry Pi also has a **DSI** connector for displays. DSI is MIPI's matching interface in the other direction. On the Pi 5 the two connectors can each take a camera or a display.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi | 1 | Takes the picture |
| Raspberry Pi camera module | 1 | The sensor |
| Matching ribbon cable | 1 | See the table above |

Turn the power off before fitting the cable, and check which way the metal contacts face.

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi OS | `libcamera`, `rpicam` apps and `python3-picamera2` | `rpicam-hello --list-cameras` |
| Jetson | A sensor driver in JetPack; support depends on the sensor and release | `ls /dev/video*` |

A sensor needs a driver even if its cable fits. Official Raspberry Pi cameras are detected automatically; other sensors may need a line in `config.txt`.

## Try it

On a Raspberry Pi with a camera fitted:

```bash
rpicam-hello --list-cameras
sudo apt install python3-picamera2
python3 capture_photo.py
```

[examples/capture_photo.py](examples/capture_photo.py) saves one photo as `photo.jpg`.

## Common mistakes

- Cable upside down or not fully seated
- Using a Pi 4 cable on a Pi 5
- Expecting any sensor to work because the plug fits
- Long cables, which this interface was not designed for

## Exercises

1. Which part of the cable changes the exposure?

   <details><summary>Answer</summary>

   The I2C lines, not the data lanes.
   </details>

2. How many bytes is one 640-pixel line in RAW8?

   <details><summary>Answer</summary>

   640, one byte per pixel.
   </details>

3. What is the Data ID byte for RAW10 on virtual channel 1?

   <details><summary>Answer</summary>

   Channel `01` followed by type `101011` is `0110 1011`, which is `0x6B`.
   </details>

4. Change the script to take five photos with different names.

   <details><summary>Answer</summary>

   Loop five times after starting the camera and use a name such as `photo1.jpg` in each pass.
   </details>

## Specifications and references

- [MIPI CSI-2 (MIPI Alliance)](https://www.mipi.org/specifications/csi-2) (the full documents are for members)
- [Picamera2 manual](https://datasheets.raspberrypi.com/camera/picamera2-manual.pdf)
- [Raspberry Pi camera software](https://www.raspberrypi.com/documentation/computers/camera_software.html)
- [Linux media driver documentation](https://docs.kernel.org/driver-api/media/index.html)

## Boards

| Board | Connector |
|---|---|
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | CSI camera connector |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | J13; B01 adds J49 |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | 2 × 22-pin |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | one two-lane connector |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | two four-lane camera or display connectors |

*The example has not been run on hardware.*
