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

**EmbeddedHub** is a curated technical reference repository for embedded development boards, single-board computers (SBCs), microcontrollers, and edge computing platforms.

The goal is to maintain a centralized collection of hardware specifications, technical documentation, setup instructions, useful development resources, and project references for different embedded platforms.

Whether exploring a new development board, comparing hardware capabilities, setting up a development environment, or looking for project inspiration, this repository serves as a structured starting point.

## Hardware Platforms

| Platform | Category | Primary Focus |
|---|---|---|
| [NVIDIA Jetson Nano](boards/jetson/nano-4gb/README.md) | SBC / Edge AI | AI, Computer Vision, Robotics |
| [Raspberry Pi 5](boards/raspberry-pi/pi-5/README.md) | SBC | Linux, IoT, Automation |
| ESP32 | Microcontroller | IoT, Wireless, Embedded Applications |
| Arduino | Microcontroller | Prototyping, Electronics |
| BeagleBone | SBC | Embedded Linux, Hardware Control |

*Additional platforms will be added as the collection grows.*

## Repository Contents

Each hardware platform has its own documentation covering:

- **Hardware Specifications** – CPU, GPU, RAM, storage, connectivity, interfaces, and power requirements.
- **Technical Documentation** – Official datasheets, user manuals, pinout diagrams, and hardware references.
- **Software & Development** – Supported operating systems, SDKs, toolchains, drivers, and development environments.
- **Getting Started** – Initial setup, configuration, installation, and troubleshooting.
- **Projects & Experiments** – Small projects, prototypes, practical implementations, and useful repositories.
- **Resources** – Tutorials, community resources, official documentation, and useful external links.

## Repository Structure

Each platform has a top-level folder, with one folder per board. Minor revisions are covered inside the board's folder.

```text
EmbeddedHub/
├── README.md
├── LICENSE
├── jetson/
│   └── nano-4gb/
│       ├── README.md
│       ├── specifications.md
│       ├── pinout.md
│       ├── setup.md
│       ├── resources.md
│       └── projects/
└── raspberry-pi/
    └── pi-5/
        ├── README.md
        ├── specifications.md
        ├── pinout.md
        ├── setup.md
        └── resources.md
```

Boards: [Jetson Nano 4 GB](boards/jetson/nano-4gb/README.md), [Raspberry Pi 5](boards/raspberry-pi/pi-5/README.md). Other platforms will get folders such as `arduino/` and `esp32/` when they have content.

---

## Board Documentation

Every board follows a consistent documentation structure to make technical information easy to locate and compare.

| Section | Description |
|---|---|
| Overview | Board introduction and use cases |
| Specifications | Detailed hardware specifications |
| Interfaces | GPIO, USB, UART, SPI, I2C, HDMI, etc. |
| Connectivity | Wi-Fi, Bluetooth, Ethernet |
| Power | Input voltage and power requirements |
| Software | OS compatibility and development tools |
| Setup | Installation and configuration |
| Projects | Related implementations and experiments |
| References | Datasheets and official documentation |

## Project Collection

A collection of small projects, experiments, and useful implementations associated with different hardware platforms.

Projects may include:

- Edge AI and computer vision
- IoT and sensor integration
- Home automation
- Robotics and motor control
- Embedded Linux applications
- Networking and communication
- Hardware interfacing

## Objectives

- Build a structured reference for embedded hardware platforms.
- Maintain accurate and easily accessible board specifications.
- Collect official documentation and useful technical resources.
- Organize practical projects and experiments by hardware platform.
- Document hardware capabilities and limitations.
- Make hardware comparison and platform selection easier.

## Documentation Principles

- Prefer official manufacturer documentation and datasheets.
- Clearly distinguish verified specifications from community-reported information.
- Include source references wherever possible.
- Keep documentation organized and consistent.
- Record board revisions and software compatibility where relevant.
- Keep external project references attributed to their original authors.

## Contributions

Suggestions, corrections, additional hardware references, and useful project resources are welcome.

Please refer to [CONTRIBUTING.md](CONTRIBUTING.md) for documentation and contribution guidelines.

## Disclaimer

This repository is an independent technical knowledge collection. Product names, trademarks, and hardware specifications belong to their respective owners and manufacturers.

Always refer to official manufacturer documentation for authoritative hardware specifications and electrical requirements.

---

<p align="center">
  <strong>Explore. Experiment. Build.</strong>
  <br>
  A growing reference for the embedded systems ecosystem.
</p>
