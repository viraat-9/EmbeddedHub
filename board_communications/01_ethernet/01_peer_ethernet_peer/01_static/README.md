# Peer-to-peer Ethernet with static IP addresses

Two boards, one Ethernet cable, no router or switch.

New to networking? Open [guide.html](guide.html) in a browser. It starts from the basics and shows how to use the link.

```mermaid
flowchart LR
    A["Board A<br/>eth0: 192.168.50.1/24"] <-->|Ethernet cable| B["Board B<br/>eth0: 192.168.50.2/24"]
```

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | Short setup steps |
| [guide.html](guide.html) | The longer beginner version, with Linux, Windows and how to use the link; opens in a browser |

## What "static" means

Every device on an IP network needs an address. It can get one in two ways:

| | Static | Dynamic |
|---|---|---|
| Who chooses the address | You | A DHCP server, usually in the router |
| Does it change | No, until you change it | It can |
| Needs a DHCP server | No | Yes |

A direct cable between two boards normally has no DHCP server, so giving each board a static address is the simplest way to let them talk. You also always know where to reach the other board.

## What you need

- Two boards with Ethernet, such as a [Raspberry Pi 4](../../../../boards/raspberry-pi/pi-4/README.md), [Raspberry Pi 5](../../../../boards/raspberry-pi/pi-5/README.md) or [Jetson](../../../../boards/jetson/nano-4gb/README.md)
- One ordinary Ethernet cable (a crossover cable is not needed on these gigabit ports)
- A keyboard and screen, or a Wi-Fi or serial connection, to type commands on each board

## The addresses used here

| | Board A | Board B |
|---|---|---|
| IP address | 192.168.50.1 | 192.168.50.2 |
| Prefix (netmask) | /24 (255.255.255.0) | /24 (255.255.255.0) |
| Gateway | none | none |

`/24` means the first three numbers name the network, so both boards must share `192.168.50` and differ in the last number. No gateway is set because nothing lies beyond the two boards. If your home network already uses `192.168.50.x`, pick another range such as `192.168.60.x`.

## Setup (Raspberry Pi OS Bookworm or later, and Jetson)

These use NetworkManager's `nmcli`. If you are logged in over the same Ethernet port, you will be disconnected when the address changes.

1. Find the Ethernet interface name on each board:

   ```bash
   nmcli device status
   ```

   It is often `eth0`. Use the name you see in place of `eth0` below.

2. On board A:

   ```bash
   sudo nmcli connection add type ethernet ifname eth0 con-name peer-static \
     ipv4.method manual ipv4.addresses 192.168.50.1/24 \
     connection.autoconnect-priority 10
   sudo nmcli connection up peer-static
   ```

3. On board B, run the same commands with `192.168.50.2/24`.

The setting survives a reboot.

## Test it

On board A:

```bash
ip -4 addr show eth0     # should list 192.168.50.1/24
ping -c 4 192.168.50.2
```

Replies from `192.168.50.2` mean the link works. You can then log in from one board to the other, if SSH is enabled there:

```bash
ssh <user>@192.168.50.2
```

## Undo it

```bash
sudo nmcli connection delete peer-static
```

## If it does not work

- **No link lights:** check the cable and that both boards are powered.
- **`ping` gets no reply:** run `ip -4 addr show` on both boards and check the addresses and the `/24`.
- **The address is missing:** another profile may be active. Run `nmcli connection show --active`, then `sudo nmcli connection up peer-static`.

## Using a computer as one end

```mermaid
flowchart LR
    A["Board<br/>192.168.50.1/24"] <-->|Ethernet cable| C["Linux, Windows or macOS<br/>192.168.50.2/24"]
```

Set up the board as board A above. Set the computer to `192.168.50.2`, with no gateway:

| Computer | Where to set it |
|---|---|
| Linux desktop | Settings → Network → Wired (gear) → IPv4 → Manual, or the board B command with your interface name |
| Windows 11 | Settings → Network & internet → Ethernet → IP assignment → Edit → Manual → IPv4 |
| macOS | System Settings → Network → your Ethernet adapter → Details → TCP/IP |

Then run `ping 192.168.50.1` from the computer. Windows Firewall may block connections from the board; the [guide](guide.html) gives the rules to allow them, and the full steps for each system.

*These steps have not been tested on hardware yet.*
