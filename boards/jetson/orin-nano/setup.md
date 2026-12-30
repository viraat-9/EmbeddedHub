# Setup

## 1. What you need

- The included 19 V supply
- A microSD card (64 GB UHS-1 or larger) or an NVMe SSD
- A USB drive of 16 GB or more and a computer to write it

## 2. Install JetPack 7.2.1

1. Press **Esc** at boot and check the UEFI firmware version. Older than 36.0 needs the JetPack 6.x update path first.
2. Write the Jetson ISO to the USB drive with a tool such as Balena Etcher. Do not write it to a microSD card.
3. Boot from the USB drive. If asked to update firmware, press **Y** within 30 seconds.
4. Choose the install option and the target drive. **The drive is erased.**
5. Reboot and finish Ubuntu setup.

## 3. First run

Connect a DisplayPort screen, or use USB-C device mode, where the board is at `192.168.55.1`.
