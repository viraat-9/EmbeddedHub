# EmbeddedHub

<p align="center">
  <strong>A centralized knowledge base for embedded hardware and development platforms.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Domain-Embedded%20Systems-blue?style=flat-square" alt="Embedded Systems">
  <img src="https://img.shields.io/badge/Focus-Hardware%20Reference-orange?style=flat-square" alt="Hardware Reference">
  <img src="https://img.shields.io/badge/Platforms-SBC%20%7C%20IoT%20%7C%20Edge%20AI-green?style=flat-square" alt="Platforms">
  <img src="https://img.shields.io/badge/Status-Actively%20Maintained-brightgreen?style=flat-square" alt="Status">
</p>

---

## Overview

**EmbeddedHub** is a place to learn embedded boards, and through them the protocols and apps that run on them. It covers single-board computers (SBCs) and microcontrollers.

## Where to start

| If you want to | Go to |
|---|---|
| Look up a board | [Boards](#boards) |
| Learn a protocol from the basics | [Protocols](protocols/README.md) |
| Run a first program | [Blink](apps/blink/README.md) |
| Connect two boards with a cable | [Static IP Ethernet guide](board_communications/01_ethernet/01_peer_ethernet_peer/01_static/README.md) |
| Look up a short form | [Abbreviations](#abbreviations) |

## Boards

| Board | Processor | Memory | Logic level | Wireless |
|---|---|---|---|---|
| [NVIDIA Jetson Orin Nano Developer Kit](boards/jetson/orin-nano/README.md) | 6-core Cortex-A78AE, Ampere GPU | 8 GB | not documented | see board page |
| [NVIDIA Jetson Nano 4 GB](boards/jetson/nano-4gb/README.md) | Quad-core Arm, 128-core Maxwell GPU | 4 GB | 3.3 V | add-on |
| [NVIDIA Jetson Nano 2GB](boards/jetson/nano-2gb/README.md) (end-of-life) | not documented | 2 GB | 3.3 V | USB adapter |
| [Raspberry Pi 5](boards/raspberry-pi/pi-5/README.md) | Quad-core Cortex-A76, 2.4 GHz | 1 to 16 GB | 3.3 V | Wi-Fi, Bluetooth 5.0 |
| [Raspberry Pi 4 Model B](boards/raspberry-pi/pi-4/README.md) | Quad-core Cortex-A72, 1.8 GHz | 1 to 8 GB | 3.3 V | Wi-Fi, Bluetooth 5.0 |
| [Arduino UNO R3](boards/arduino/uno-r3/README.md) | ATmega328P, 16 MHz | 2 KB SRAM, 32 KB flash | 5 V | none |
| [Arduino UNO R4 WiFi](boards/arduino/uno-r4-wifi/README.md) | RA4M1 (Cortex-M4), 48 MHz | 32 KB SRAM, 256 KB flash | 5 V | Wi-Fi, Bluetooth (ESP32-S3) |
| [Arduino Nano](boards/arduino/nano/README.md) | ATmega328, 16 MHz | 2 KB SRAM, 32 KB flash | 5 V | none |
| [ESP32-DevKitC V4](boards/esp32/esp32-devkit/README.md) | Dual-core Xtensa LX6, 240 MHz | 520 KB SRAM | 3.3 V | Wi-Fi, Bluetooth Classic and LE |
| [ESP32-S3-DevKitC-1](boards/esp32/esp32-s3/README.md) | Dual-core Xtensa LX7, 240 MHz | 512 KB SRAM | 3.3 V | Wi-Fi, Bluetooth LE |
| [ESP32-C3-DevKitM-1](boards/esp32/esp32-c3/README.md) | Single-core RISC-V, 160 MHz | 400 KB SRAM | 3.3 V | Wi-Fi, Bluetooth LE |

Each board folder has an overview (`README.md`), `specifications.md`, `pinout.md`, `setup.md` and `resources.md`, with all of them in one `guide.html` for a browser. The Jetson Nano 4 GB also has a [bring-up log](boards/jetson/nano-4gb/projects/bring-up-log.md). BeagleBone is not documented yet.

## Protocols

| Protocol | What it is | Boards |
|---|---|---|
| [GPIO](protocols/gpio/README.md) | Pins your program controls | 11 |
| [UART](protocols/uart/README.md) | Serial link with no clock wire | 11 |
| [I2C](protocols/i2c/README.md) | Two-wire bus for sensors | 10 |
| [SPI](protocols/spi/README.md) | Fast clocked bus | 11 |
| [PWM](protocols/pwm/README.md) | Pulses for dimming and motors | 10 |
| [CAN](protocols/can/README.md) | Robust shared bus | 3 |
| [Wi-Fi](protocols/wifi/README.md) | Wireless networking | 9 |
| [Bluetooth](protocols/bluetooth/README.md) | Short-range wireless | 6 |
| [Ethernet](protocols/ethernet/README.md) | Wired networking | 5 |
| [USB](protocols/usb/README.md) | Host and device cable bus | 11 |
| [PCIe](protocols/pcie/README.md) | Fast link for drives and cards | 3 |
| [Camera (MIPI CSI-2)](protocols/mipi-csi/README.md) | Pictures from a camera sensor | 5 |

Each protocol folder has a `README.md`, a `guide.html` for the browser and code in `examples/`. They explain basic words, wiring, frames where there are any, hardware, drivers, specifications and exercises.

## Apps

| App | What it shows | Code for |
|---|---|---|
| [Blink](apps/blink/README.md) | GPIO output | Arduino, ESP32, Raspberry Pi, Jetson |

## Board-to-board communication

| Connection | Status |
|---|---|
| [Ethernet, static IP](board_communications/01_ethernet/01_peer_ethernet_peer/01_static/README.md) | Written, also covers board to computer ([browser version](board_communications/01_ethernet/01_peer_ethernet_peer/01_static/guide.html)) |
| [Ethernet, dynamic IP](board_communications/01_ethernet/01_peer_ethernet_peer/02_dynamic/README.md) | Written, also covers board to computer ([browser version](board_communications/01_ethernet/01_peer_ethernet_peer/02_dynamic/guide.html)) |
| [Serial](board_communications/01_ethernet/02_peer_serial_peer/README.md) | Written, also covers board to computer ([browser version](board_communications/01_ethernet/02_peer_serial_peer/guide.html)) |

## Status

The code and commands have mostly not been run on hardware yet. Pages say what is unverified. Check the manufacturer's documentation before wiring anything.

## Repository structure

```text
EmbeddedHub/
├── boards/                # one folder per board, grouped by platform
                          # (images in assets/; extra pages in software/, hardware/)
│   ├── jetson/
│   ├── raspberry-pi/
│   ├── arduino/
│   └── esp32/
├── protocols/             # one folder per protocol shared by two or more boards
├── apps/                  # apps shared by two or more boards
├── board_communications/  # connecting boards to each other and to computers
├── templates/             # starting point for new boards, protocols and apps
├── tools/                 # builds the HTML guides
├── .claude/skills/        # the add-board skill for Claude Code
├── CLAUDE.md              # layout, content and writing rules
├── CONTRIBUTING.md
└── LICENSE
```

## Working on the repository

- Add a board: copy [templates/board/](templates/board/README.md), or run `/add-board` in Claude Code.
- Add a protocol or app: start from [templates/protocol/](templates/protocol/README.md) or [templates/app.md](templates/app.md).
- A protocol or app that only one board has stays in that board's folder until a second board has it.
- After editing a page that has a generated `guide.html`, rebuild the HTML (needs Python 3):

```bash
python3 tools/build_guides.py
python3 tools/build_guides.py --check
```

The content rules and writing standards are in [CLAUDE.md](CLAUDE.md), and contribution steps in [CONTRIBUTING.md](CONTRIBUTING.md).

## Abbreviations

| Short form | Meaning |
|---|---|
| ACK | Acknowledgement |
| ADC | Analog-to-digital converter |
| AI | Artificial intelligence |
| API | Application programming interface |
| Arm | The processor architecture and company of that name |
| ARP | Address Resolution Protocol |
| BLE | Bluetooth Low Energy (also LE) |
| CAN | Controller Area Network |
| CAN FD | CAN with Flexible Data rate |
| CANH, CANL | CAN high and low wires |
| CDC | Communications device class (USB serial ports) |
| CE, CS, SS | Chip enable, chip select, slave select |
| CIPO, COPI | Controller in peripheral out, controller out peripheral in (newer names for MISO, MOSI) |
| CPHA, CPOL | SPI clock phase and clock polarity |
| CPU | Central processing unit |
| CRC | Cyclic redundancy check |
| CSI | Camera Serial Interface |
| CTS, RTS | Clear to send, request to send |
| CUDA | NVIDIA platform for computing on its GPUs |
| D-PHY | MIPI electrical layer |
| DAC | Digital-to-analog converter |
| DC | Direct current |
| DHCP | Dynamic Host Configuration Protocol |
| DLC | Data length code (CAN) |
| DMA | Direct memory access |
| DP | DisplayPort |
| DSI | Display Serial Interface |
| ECC | Error-correcting code |
| ECRC, LCRC | End-to-end and link checksums (PCIe) |
| EEPROM | Electrically erasable programmable read-only memory |
| EOP | End of packet |
| ES | Embedded Systems, as in OpenGL ES |
| EOF, SOF | End of frame, start of frame |
| ESP-IDF | Espressif IoT Development Framework |
| FCS | Frame check sequence |
| FPC | Flexible printed circuit (flat cable) |
| GATT | Generic Attribute Profile (Bluetooth LE) |
| GB, KB, MB, TB | Gigabyte, kilobyte, megabyte, terabyte |
| GHz, MHz | Gigahertz, megahertz |
| GND | Ground |
| GPIO | General-purpose input/output |
| GPS | Global Positioning System |
| GPU | Graphics processing unit |
| GT/s | Billions of transfers per second |
| HAT | Hardware Attached on Top (Raspberry Pi add-on board) |
| HCI | Host Controller Interface (Bluetooth) |
| HDMI | High-Definition Multimedia Interface |
| H.264, H.265 | Video compression standards |
| HDR | High dynamic range |
| HEVC | High Efficiency Video Coding (H.265) |
| HID | Human interface device (USB) |
| HTML | HyperText Markup Language |
| I2C | Inter-Integrated Circuit |
| I2S | Inter-IC Sound |
| IANA | Internet Assigned Numbers Authority |
| ICSP | In-circuit serial programming |
| IDE | Integrated development environment |
| IEEE | Institute of Electrical and Electronics Engineers |
| IoT | Internet of Things |
| IP | Internet Protocol |
| ISO | International Organization for Standardization |
| ISP | Image signal processor |
| JST | A family of small connectors, named after its maker |
| JTAG | A debugging and test interface (Joint Test Action Group) |
| L4T | Linux for Tegra, the Jetson operating system base |
| LED | Light-emitting diode |
| LPDDR | Low-power double data rate memory |
| MAC | Media access controller; also the hardware address |
| Mbit/s, MB/s | Megabits per second, megabytes per second |
| mDNS | Multicast DNS, finds `.local` names |
| MIPI | An alliance that defines camera and display interfaces |
| MISO, MOSI | Master in slave out, master out slave in |
| MSI | Message signalled interrupt |
| NAK | Not acknowledged |
| NVMe | Non-Volatile Memory Express (solid-state drives) |
| OS | Operating system |
| PCI-SIG | The group that publishes PCIe |
| PCIe | PCI Express |
| PCM | Pulse-code modulation (digital audio) |
| PDU | Protocol data unit |
| PEP | Python Enhancement Proposal |
| PHY | Physical layer chip |
| PID | Packet identifier (USB) |
| PoE | Power over Ethernet |
| PSRAM | Pseudo-static RAM (extra memory) |
| PWM | Pulse-width modulation |
| QSPI | Quad SPI |
| RAM | Random-access memory |
| RFC | Request for Comments (internet standards) |
| RGB | Red, green, blue |
| RISC-V | An open processor instruction set |
| RJ45 | The usual Ethernet socket |
| ROM | Read-only memory |
| RTC | Real-time clock |
| RTR | Remote transmission request (CAN) |
| RX, TX | Receive, transmit (also RXD, TXD) |
| SBC | Single-board computer |
| SCK, SCL, SCLK | Clock line (SPI or I2C) |
| SD | Secure Digital (memory card) |
| SDA | Serial data line (I2C) |
| SDIO | Secure Digital input/output |
| SDK | Software development kit |
| SFD | Start frame delimiter |
| SPI | Serial Peripheral Interface |
| SRAM | Static random-access memory |
| SSD | Solid-state drive |
| SSH | Secure Shell (remote login) |
| SSID | Service set identifier (network name) |
| TCP | Transmission Control Protocol |
| TLP | Transaction layer packet (PCIe) |
| TOPS | Trillions of operations per second |
| TWAI | Two-Wire Automotive Interface, Espressif's CAN controller |
| UART | Universal asynchronous receiver-transmitter |
| UDP | User Datagram Protocol |
| UEFI | Unified Extensible Firmware Interface |
| UHS | Ultra High Speed (SD cards) |
| ULP | Ultra-low-power coprocessor |
| USB | Universal Serial Bus |
| USB-IF | USB Implementers Forum |
| UUID | Universally unique identifier |
| V | Volt |
| VBUS | USB power wire |
| VDD, VIN | Supply voltage, voltage input |
| VLAN | Virtual local area network |
| WPA2, WPA3 | Wi-Fi Protected Access, versions 2 and 3 |

Part numbers (such as ATmega328P or BCM2712), pin names (such as GPIO17 or D10) and connector labels (such as J41) are names, not abbreviations. Each board's pinout explains its own labels.

## References

Interactive sites for background learning:

| Site | Topic |
|---|---|
| [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) by Dilum Sanjaya | Internet protocols |
| [ByteLens](https://bytelens.dev/) | Protocol visualizer and packet parser, including Ethernet, IP, TCP and UDP |
| [OS Visualized](https://os-visualized.vercel.app/#/what-is-an-os/1) | Operating system concepts, such as processes, memory and file systems |
| [System Design](https://designed-to-scale.vercel.app/) by Dilum Sanjaya | System design, such as load balancing, caching and queues |

Each protocol and board page lists its own specifications and vendor documents.

## Contributions

Suggestions, corrections, hardware references and projects are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

## Disclaimer

This repository is an independent technical knowledge collection. Product names, trademarks and hardware specifications belong to their respective owners and manufacturers. Always refer to official manufacturer documentation for authoritative specifications and electrical requirements.

---

<p align="center">
  <strong>Explore. Experiment. Build.</strong>
  <br>
  A growing reference for the embedded systems ecosystem.
</p>
