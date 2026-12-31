# Peer-to-peer Ethernet with dynamic IP addresses

Two boards, one Ethernet cable, and addresses that are handed out automatically instead of typed in.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/find_peer.py](examples/find_peer.py) | Finds the other board's address by its name |

## What "dynamic" means

A **dynamic** address is given to a device when it connects, and it can be different next time. With a [static address](../01_static/README.md) you choose it yourself.

A direct cable has no router, so something else has to provide the address. There are two ways:

| Way | Who provides the address | Good for |
|---|---|---|
| Link-local | Each board picks its own, starting `169.254` | The same small setup on both sides |
| Shared | One board runs a small DHCP server | The other side keeps its normal settings, and can reach the internet through the first |

Use one of the two, not both.

## What you need

- Two boards with Ethernet, such as a [Raspberry Pi 4](../../../../boards/raspberry-pi/pi-4/README.md), [Raspberry Pi 5](../../../../boards/raspberry-pi/pi-5/README.md) or [Jetson](../../../../boards/jetson/nano-4gb/README.md)
- One ordinary Ethernet cable
- A keyboard and screen, or a Wi-Fi or serial connection, to type commands
- A different hostname on each board, such as `board-a` and `board-b`

Set a hostname with `sudo hostnamectl set-hostname board-a`, then restart the board.

## Way 1: link-local

```mermaid
flowchart LR
    A["board-a<br/>169.254.x.x"] <-->|Ethernet cable| B["board-b<br/>169.254.y.y"]
```

On **both** boards (Raspberry Pi OS Bookworm or later, or Jetson):

```bash
sudo nmcli connection add type ethernet ifname eth0 con-name peer-link \
  ipv4.method link-local connection.autoconnect-priority 10
sudo nmcli connection up peer-link
```

Replace `eth0` with the name shown by `nmcli device status`.

The numbers can change, so use names. Raspberry Pi OS announces each board as `<hostname>.local` using **mDNS**, a way of asking the whole cable "who has this name?".

```bash
ping -c 4 board-b.local
ssh <user>@board-b.local
```

## Way 2: one board shares

```mermaid
flowchart LR
    A["board-a<br/>10.42.0.1<br/>DHCP server"] <-->|Ethernet cable| B["board-b<br/>10.42.0.x"]
```

On **board A** only:

```bash
sudo nmcli connection add type ethernet ifname eth0 con-name peer-shared \
  ipv4.method shared connection.autoconnect-priority 10
sudo nmcli connection up peer-shared
```

Board B needs no change if its Ethernet is set to automatic (DHCP), which is the default. Board A usually takes `10.42.0.1`. If board A also has Wi-Fi, board B can reach the internet through it.

**Do not plug a board set to shared into your home or office network.** It would hand out addresses there and can disrupt other devices.

### How the address is handed out

DHCP uses four messages over UDP, ports 67 (server) and 68 (client):

```mermaid
sequenceDiagram
    participant B as board-b
    participant A as board-a
    B->>A: Discover: is there a DHCP server?
    A->>B: Offer: you can have 10.42.0.50
    B->>A: Request: I will take it
    A->>B: Acknowledge: it is yours for a while
```

The "for a while" is the **lease**. The client renews it before it runs out.

### Find board B's address

On board A:

```bash
ip neigh show dev eth0
```

It lists the addresses seen on the cable. If it is empty, `ping board-b.local` first.

## Find the other board from a program

[examples/find_peer.py](examples/find_peer.py) turns a name into an address:

```bash
python3 find_peer.py board-b.local
```

Programs that use the name keep working when the number changes. The [messaging programs](../01_static/guide.html) in the static guide work here too: replace the fixed address with `board-b.local`.

## Using a computer as one end

| Computer | Link-local | Board shares |
|---|---|---|
| Linux desktop | Set wired IPv4 to "Link-Local Only" | Leave it on automatic |
| Windows | Leave it on automatic; it picks `169.254.x.x` after a short wait | Leave it on automatic |
| macOS | Leave it on automatic; it picks `169.254.x.x` | Leave it on automatic |

`.local` names work on macOS and most Linux desktops, and usually on Windows 10 and 11.

## Undo it

```bash
sudo nmcli connection delete peer-link
sudo nmcli connection delete peer-shared
```

Run the line for the way you used.

## If it does not work

- **No link lights:** check the cable and power.
- **The name is not found:** check the hostnames differ, and that `systemctl status avahi-daemon` shows it running.
- **One side has `169.254` and the other `10.42`:** both ways are mixed. Delete the profiles and pick one.
- **Board B gets no address:** check board A with `nmcli connection show --active`. Sharing needs NetworkManager's `dnsmasq-base` package.

## Exercises

1. You see `169.254.10.7` on a board. What does that tell you?

   <details><summary>Answer</summary>

   It picked the address itself because no DHCP server answered.
   </details>

2. Why use `board-b.local` instead of the number?

   <details><summary>Answer</summary>

   The number can change, and the name stays.
   </details>

3. Which DHCP message does the client send first?

   <details><summary>Answer</summary>

   Discover.
   </details>

## Specifications and references

- [RFC 2131: DHCP](https://www.rfc-editor.org/rfc/rfc2131)
- [RFC 3927: link-local IPv4 addresses](https://www.rfc-editor.org/rfc/rfc3927)
- [RFC 6762: multicast DNS](https://www.rfc-editor.org/rfc/rfc6762)
- [NetworkManager IPv4 settings](https://networkmanager.dev/docs/api/latest/settings-ipv4.html)

*These steps have not been tested on hardware yet.*
