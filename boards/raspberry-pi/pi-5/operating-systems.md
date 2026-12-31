# Operating systems

Images that run on the Raspberry Pi 5. Checked 31 December 2026; new releases appear often, so take the current file from the download page.

## Raspberry Pi OS

The official system, based on Debian. Download from [Raspberry Pi OS images](https://www.raspberrypi.com/software/operating-systems/), or let Imager do it.

| Image | Debian | Release date | Download | Space needed |
|---|---|---|---|---|
| Raspberry Pi OS, 64-bit | 13 Trixie | 31 Dec 2026 | 1,109 MB | 5,552 MB |
| Raspberry Pi OS Full, 64-bit | 13 Trixie | 31 Dec 2026 | 3,467 MB | 15,816 MB |
| Raspberry Pi OS Lite, 64-bit | 13 Trixie | 24 Dec 2026 | 530 MB | 2,976 MB |
| Raspberry Pi OS, 32-bit | 13 Trixie | 30 Dec 2026 | 1,104 MB | 4,928 MB |
| Raspberry Pi OS Full, 32-bit | 13 Trixie | 30 Dec 2026 | 1,863 MB | 8,392 MB |
| Raspberry Pi OS Lite, 32-bit | 13 Trixie | 30 Dec 2026 | 539 MB | 2,688 MB |
| Legacy, 64-bit | 12 Bookworm | 31 Dec 2026 | 1,174 MB | 5,968 MB |
| Legacy Full, 64-bit | 12 Bookworm | 31 Dec 2026 | 3,457 MB | 15,912 MB |
| Legacy Lite, 64-bit | 12 Bookworm | 31 Dec 2026 | 427 MB | 2,616 MB |

## Which one

| You want | Choose |
|---|---|
| A desktop computer | Raspberry Pi OS 64-bit |
| Office, browsers, KiCad and more preinstalled | Full |
| A server or embedded device | Lite |
| Software that only works on Bookworm | Legacy |

Use 64-bit on this board unless something needs 32-bit.

## Turning Lite into a desktop

```bash
sudo apt install rpd-wayland-core rpd-theme rpd-preferences
sudo apt install rpd-applications rpd-utilities
sudo reboot
```

## Other systems

| System | Notes |
|---|---|
| [Ubuntu](https://ubuntu.com/download/raspberry-pi) | 26.04.1 LTS desktop (2.6 GB, needs 4 GB RAM and 16 GB storage) and server (1.1 GB); 26.10 desktop and server; Ubuntu Core 24. Pi 5 is certified for 26.04 LTS |
| Others | Imager lists more, including media centre and gaming systems. Support for them comes from their own projects |

Some systems need a recent bootloader. [Update it](boot.md#bootloader) first if one does not start.

## Checking a download

Each official image page gives a SHA-256 value. Compare it before writing the image by hand:

```bash
shasum -a 256 <file>.img.xz
```

Imager checks this itself.
