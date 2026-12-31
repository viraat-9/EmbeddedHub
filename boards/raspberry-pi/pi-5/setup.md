# Getting started

From a new board to a working system. You can use it with a screen and keyboard (**desktop**) or over the network from another computer (**headless**).

## What you need

| Item | Notes |
|---|---|
| Raspberry Pi 5 | Any memory size |
| Power supply | 5 V, 5 A USB-C (official 27 W). A 3 A supply works but limits USB devices to 600 mA |
| microSD card | 32 GB or more for the desktop system, 8 GB or more for Lite. Under 2 TB |
| Card reader | To write the card from your computer |
| Cooling | [Active Cooler or case with fan](hardware/accessories.md#cooling), recommended |
| For desktop use | Micro-HDMI to HDMI cable, screen, USB keyboard and mouse |
| For headless use | Another computer, and Wi-Fi or an Ethernet cable |

## 1. Write the operating system

1. Install [Raspberry Pi Imager](https://www.raspberrypi.com/software/) on your computer (Windows, macOS or Linux).
2. **Device:** choose Raspberry Pi 5.
3. **OS:** choose Raspberry Pi OS, or Raspberry Pi OS Lite for headless. See [operating systems](software/operating-systems.md).
4. **Storage:** choose your card. Imager erases everything on it, so check twice.
5. **Customisation:** set the hostname, user name, password, location, Wi-Fi and SSH.
6. **Write**, and let it verify.

No second computer? Use [Network Install](software/boot.md#network-install).

## 2. Assemble

1. Fit the cooler while the board is unpowered.
2. Put the card in the slot on the underside, label facing away from the board.
3. For desktop use, connect the screen to **HDMI0** (next to USB-C), then keyboard and mouse. Black USB ports are enough for these; keep the blue ones for drives.
4. Connect Ethernet if you use it.
5. Connect power last. The board starts by itself.

The LED is red at first, turns green as the firmware starts and stays green while running. The first start takes a few minutes.

## 3. Connect

**Desktop:** finish the on-screen setup if it appears.

**Headless:** from your computer:

```bash
ssh <username>@<hostname>.local
```

[Raspberry Pi Connect](https://www.raspberrypi.com/documentation/services/connect.html) is another way in, through a browser. VNC gives a remote desktop, and needs a desktop edition.

### Enabling SSH by hand

If you skipped customisation, put these on the card's `bootfs` partition:

1. An empty file named `ssh`.
2. A file named `userconf.txt` containing one line, `<username>:<encrypted-password>`. Make the second part with `openssl passwd -6` (macOS needs Homebrew's OpenSSL).

## 4. First commands

```bash
sudo apt update && sudo apt full-upgrade
cat /sys/firmware/devicetree/base/model
vcgencmd measure_temp
pinctrl get
```

Update often. To move to a new major version of the system, write a fresh card instead of upgrading in place.

## 5. Settings

Run `sudo raspi-config` to turn on SSH, VNC, I2C, SPI or the serial port. Lower-level settings go in `/boot/firmware/config.txt`, followed by a restart.

| Setting | Effect |
|---|---|
| `dtparam=rtc_bbat_vchg=3000000` | Charge a rechargeable clock battery |
| `dtparam=pciex1` | Turn on PCIe for hardware that is not HAT+ |
| `dtparam=pciex1_gen=3` | PCIe Gen 3. Not certified, and may be unstable |
| `dtparam=fan_temp0=55000` | Start the fan at 55 °C instead of 50 °C |
| `usb_max_current_enable=1` | Allow full USB current and USB boot on a 3 A supply |

## Turning it off

Shut down from the desktop, run `sudo shutdown -h now`, or press the power button (twice on the desktop to skip the menu). Holding the button forces power off, which can lose data. Unplug only after the LED turns red.

## Next

- [Blink an LED](../../../apps/blink/README.md)
- [Pinout](pinout.md)
- [Boot options](software/boot.md)
- [Troubleshooting](troubleshooting.md)
