# Setup

## 1. Power

Choose one input and set J48 to match ([details](specifications.md#power)).

- **Micro-USB:** remove the J48 jumper. Use a good cable and supply, as voltage drop causes instability.
- **Barrel jack:** install the J48 jumper. Recommended for development, AI, cameras and USB peripherals.

**Safety:** disconnect all power before changing J48. Never connect 12 V to the 5 V input. Do not connect more than one power source unless NVIDIA's documentation allows it. A lit power LED does not prove the supply is stable under load.

## 2. Operating system

1. Download an image (see [Resources](resources.md)) and write it to a microSD card.
2. Insert the card, connect a display and power on.
3. When asked for the APP partition size, the maximum uses the whole card. It does not add RAM or speed.

The Nano uses the older JetPack 4 / Jetson Linux R32 generation. Instructions for Orin or Xavier may not apply.

Do not flash a QSPI image or update firmware just because an installer offers it. Confirm it is meant for your module and carrier board.

```bash
cat /etc/nv_tegra_release   # L4T release
uname -a                    # kernel and architecture
lsb_release -a              # Ubuntu release
lsblk                       # block devices
df -h /                     # root filesystem size
nvcc --version              # CUDA compiler, if installed
```

## 3. Display

HDMI and DisplayPort are available. If nothing appears, give the board time to boot, then check the monitor's input, cable, adapters and power before reflashing.

## 4. Ethernet

The easiest way to get a reliable connection for downloads and SSH.

```bash
ip -br link                 # find the interface name
sudo ethtool eth0           # link and speed (may need installing)
ip addr show eth0
ping -c 4 1.1.1.1           # connectivity
ping -c 4 nvidia.com        # DNS
```

## 5. Wi-Fi

Add an M.2 Key E card (may also provide Bluetooth) or a USB adapter, which is usually simpler. Check that the chipset has a driver for your JetPack release; some need extra drivers or firmware.

```bash
ip -br link
iw dev                      # wireless devices
rfkill list                 # radio status
ip addr
ip route
nmcli device status
nmcli device wifi list
```

If `iw dev` shows nothing, check the adapter, driver, firmware and kernel logs before changing network settings.

## 6. Power modes

```bash
sudo nvpmodel -q            # current mode
sudo nvpmodel -h            # usage
cat /etc/nvpmodel.conf      # mode definitions
sudo tegrastats             # system statistics
```

Mode `0` is not necessarily the highest-performance mode. Check the definitions.

## 7. Diagnostic checklist

- [ ] Board revision (A02 or B01)
- [ ] Power input and J48 setting
- [ ] Power LED stays lit
- [ ] microSD card and L4T version
- [ ] HDMI or DisplayPort output
- [ ] Ethernet and wireless interfaces
- [ ] GPIO pin and voltage level before wiring
- [ ] J40 pin numbering before attaching switches

```bash
dmesg | tail -n 100         # kernel messages
lsusb
lspci
lsblk
df -h
ip -br addr
```
