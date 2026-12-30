# Setup

## 1. What you need

- A 5 V USB-C supply (3 A)
- A microSD card: at least 32 GB for Raspberry Pi OS, 8 GB for OS Lite

## 2. Install the OS

Use [Raspberry Pi Imager](https://www.raspberrypi.com/software/): choose Raspberry Pi 4, an OS and the card, then set user, Wi-Fi and SSH. The card is erased.

## 3. First run

Insert the card, connect a display or Ethernet, then power. For headless use:

```bash
ssh <username>@<hostname>.local
```

## 4. Updates

```bash
sudo apt update && sudo apt full-upgrade
```
