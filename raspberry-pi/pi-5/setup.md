# Setup

## 1. What you need

- A 5 V / 5 A USB-C supply (official 27 W)
- A microSD card: at least 32 GB for Raspberry Pi OS, 8 GB for OS Lite (up to 2 TB)
- For desktop use: a micro-HDMI cable, keyboard and mouse

## 2. Install the OS

1. Install [Raspberry Pi Imager](https://www.raspberrypi.com/software/) on another computer.
2. Choose **Raspberry Pi 5**, an OS, and the card. The card will be erased.
3. In customisation, set the hostname, user, password, Wi-Fi and SSH.
4. Write and verify.

## 3. First boot

Insert the card, connect the display (HDMI0 first) or Ethernet, then connect power last. The first boot can take a few minutes.

For headless use:

```bash
ssh <username>@<hostname>.local
```

If you skipped SSH in Imager, create an empty file named `ssh` on the card's `bootfs` partition, plus `userconf.txt` containing `<username>:<encrypted-password>` (generate it with `openssl passwd -6`). These do not configure Wi-Fi.

## 4. Updates

```bash
sudo apt update && sudo apt full-upgrade
sudo rpi-eeprom-update        # check for a bootloader update
sudo rpi-eeprom-update -a     # install it, then reboot
```

## 5. Optional settings

Edit `/boot/firmware/config.txt`, then reboot.

| Setting | Effect |
|---|---|
| `dtparam=rtc_bbat_vchg=3000000` | Charge the RTC battery (off by default) |
| `dtparam=pciex1` | Enable PCIe for devices that are not HAT+ |
| `dtparam=pciex1_gen=3` | PCIe Gen 3. Not certified, and may be unstable |
| `usb_max_current_enable=1` | Allows USB boot on a 3 A supply |

## 6. Troubleshooting

The green LED flashes error codes; seven short flashes means the kernel image was not found. The HDMI diagnostic screen may also show the cause.
