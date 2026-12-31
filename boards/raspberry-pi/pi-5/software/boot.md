# Boot and bootloader

The Raspberry Pi 5 keeps its bootloader in a memory chip on the board, called the EEPROM. It decides where to load the operating system from.

## Where it can boot from

| Code | Source |
|---|---|
| `1` | microSD card |
| `2` | Network |
| `4` | USB drive |
| `6` | NVMe drive on PCIe |
| `7` | HTTP |
| `e` | Stop |
| `f` | Start the list again |

The `BOOT_ORDER` setting lists these codes, read **from right to left**. The default `0xf41` tries the card, then USB, then repeats. `0xf416` tries NVMe first.

## Bootloader

```bash
vcgencmd bootloader_version        # current version
sudo rpi-eeprom-update             # is there an update?
sudo rpi-eeprom-update -a          # install it, then reboot
rpi-eeprom-config                  # show the settings
sudo rpi-eeprom-config --edit      # change them, then reboot
```

| Setting | Effect |
|---|---|
| `BOOT_ORDER=0xf416` | Try NVMe first |
| `PCIE_PROBE=1` | Look for an NVMe drive on an adapter that is not HAT+ |
| `POWER_OFF_ON_HALT=1` | Use much less power when shut down (about 0.01 W instead of 1 W or more) |
| `WAKE_ON_GPIO=0` | Needed with the line above for clock wake alarms |
| `PSU_MAX_CURRENT=5000` | Tell the board the supply can give 5 A, if it cannot ask the supply itself. Only if that is true |

## Booting from NVMe

1. Fit an [M.2 HAT+ and drive](../hardware/accessories.md#storage).
2. Start from a microSD card, update the system and check the drive shows with `ls /dev/nvme*`.
3. Write the system to the drive with Imager.
4. Run `sudo raspi-config`, then Advanced Options, Boot Order, and choose NVMe.
5. Shut down, remove the card and start.

## Network Install

Writes an operating system without a second computer.

1. Connect a screen, keyboard, **wired** Ethernet and the blank storage.
2. Hold **Shift** and connect power. Keep holding until it starts.
3. Imager downloads and runs. It erases the storage you choose.

## Recovering the bootloader

1. In Imager choose Raspberry Pi 5, then *Misc utility images*, *Bootloader*, *SD Card Boot*.
2. Write it to a spare card, insert it and connect power.
3. Wait for the green LED to flash steadily (the screen turns green), then unplug.

This resets the bootloader settings too.

## Clock and wake alarm

The board has a real-time clock. A battery on the `BAT` connector keeps the time without power: use the official rechargeable lithium-manganese cell, never lithium-ion. To wake after 10 minutes:

```bash
echo +600 | sudo tee /sys/class/rtc/rtc0/wakealarm
sudo halt
```

It needs `POWER_OFF_ON_HALT=1` and `WAKE_ON_GPIO=0`.

Full reference: [Raspberry Pi bootloader documentation](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html).
