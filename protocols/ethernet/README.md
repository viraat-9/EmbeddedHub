# Ethernet

Ethernet is the usual way to connect devices by cable. This page starts from zero and ends with you sending your own frame. It applies to any board; examples use a Raspberry Pi.

## Files in this folder

| File | What it is | When to use it |
|---|---|---|
| `README.md` (this page) | The full explanation | Start here, reading on GitHub or in an editor |
| [guide.html](guide.html) | The same explanation with a drawing of the frame | Reading offline in a browser |
| [examples/send_frame.py](examples/send_frame.py) | Sends one frame | Section 9 |
| [examples/receive_frame.py](examples/receive_frame.py) | Prints the frames received | Section 9 |

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi or Jetson | 1, or 2 for section 9 | Runs the commands |
| Ethernet cable, Cat 5e or better | 1 | Gigabit needs all four pairs |
| Switch or router | optional | For more than two devices |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | Built in: `bcmgenet` on Pi 4, `macb` on Pi 5 | `sudo ethtool -i eth0` |
| Jetson | Included in JetPack | `sudo ethtool -i <interface>` |
| Tools | `ethtool`, `tcpdump`, Wireshark | `tcpdump --version` |

## 1. Basic words

| Word | Meaning |
|---|---|
| Bit | A single 0 or 1 |
| Byte | 8 bits. Network documents also call it an octet |
| Hexadecimal | A short way to write bytes with 0-9 and a-f. One byte is two characters, so `ff` is 255. `0x` marks a hex number |
| Protocol | Rules that both sides follow so that bytes make sense |
| Frame | One package of bytes sent over Ethernet, with addresses on the front and a check on the end |
| Interface | A network connection point, such as `eth0`, the Ethernet socket on a Raspberry Pi |

Think of a frame as an envelope: it says who it is for and who sent it, holds some content, and can be checked for damage.

## 2. The cable and the link

An Ethernet cable holds four twisted pairs of wires and ends in an RJ45 plug. Twisting the pairs reduces interference. A copper cable run can be up to 100 m.

| Name | Speed | Wire pairs used |
|---|---|---|
| 10BASE-T | 10 Mbit/s | 2 |
| 100BASE-TX | 100 Mbit/s | 2 |
| 1000BASE-T (gigabit) | 1000 Mbit/s | 4 |

When you plug in, the two ends agree on a speed. This is auto-negotiation. Modern links are full duplex: both ends can send at the same time.

Two chips do the work on a board:

- **MAC** (media access controller): builds and checks frames
- **PHY** (physical layer chip): turns bits into electrical signals on the cable

## 3. Who is connected to whom

```mermaid
flowchart LR
    A[Board A] --- S[Switch]
    B[Board B] --- S
    C[Computer] --- S
    S --- R[Router] --- I[Internet]
```

| Device | What it does |
|---|---|
| Switch | Connects devices in one local network. It learns which address is on which socket and forwards frames there |
| Router | Connects one network to another, such as your home to the internet |

Two devices can also connect [directly with one cable](../../board_communications/01_ethernet/01_peer_ethernet_peer/01_static/README.md), or [with automatic addresses](../../board_communications/01_ethernet/01_peer_ethernet_peer/02_dynamic/README.md).

## 4. MAC addresses

Every Ethernet interface has a MAC address of 6 bytes, written like `02:00:00:12:34:56`. The first 3 bytes of a factory address usually identify the manufacturer.

| Kind | Looks like | Who receives it |
|---|---|---|
| Unicast | first byte is even | one interface |
| Multicast | first byte is odd | a group |
| Broadcast | `ff:ff:ff:ff:ff:ff` | everyone on the local network |

A MAC address only matters inside the local network. A router does not carry it further.

## 5. The frame

<!-- frame: Preamble:7, SFD:1, Destination:6, Source:6, Type:2, Payload:46-1500, FCS:4 -->

| Field | Size in bytes | What it holds |
|---|---|---|
| Preamble | 7 | A repeating pattern that lets the receiver get in step |
| Start frame delimiter | 1 | Marks that the frame starts now |
| Destination MAC | 6 | Who it is for |
| Source MAC | 6 | Who sent it |
| EtherType or length | 2 | What the payload is (1536 and above), or its length (1500 and below) |
| Payload | 46 to 1500 | The data. Short data is padded with zeros up to 46 |
| FCS (frame check sequence) | 4 | A CRC-32 calculated over destination to payload |

After each frame the line stays idle for at least 12 byte times, the interframe gap.

A frame is **64 to 1518 bytes**, counted from destination to FCS. A VLAN tag, which splits one network into several, adds 4 bytes.

Common EtherType values:

| Value | Payload |
|---|---|
| `0x0800` | IPv4 |
| `0x0806` | ARP |
| `0x86dd` | IPv6 |
| `0x8100` | VLAN tag follows |
| `0x88b5` | Local experiments (used below) |

If the receiver's CRC does not match the FCS, it throws the frame away. Ethernet does not send it again.

### A real example

A frame carrying the text `hi`, sent to everyone:

```text
ff ff ff ff ff ff   destination: broadcast
02 00 00 12 34 56   source
88 b5               EtherType: experiment
68 69               payload: "h" "i"
00 ... 00           44 bytes of padding
xx xx xx xx         FCS, added by the hardware
```

That is 6 + 6 + 2 + 46 + 4 = 64 bytes, the smallest frame.

### How fast is it?

At 1000 Mbit/s the largest frame takes 1538 byte times (8 preamble and delimiter + 1518 + 12 gap), about 12.3 µs. 1500 of those bytes are payload, so at most about 97.5% of the speed carries your data.

## 6. What travels inside

Ethernet only moves frames between MAC addresses. Programs usually use more layers, each wrapped inside the one below.

```mermaid
flowchart TB
    D[Your data] --> T["TCP or UDP adds port numbers"]
    T --> IP["IP adds IP addresses"]
    IP --> E["Ethernet adds MAC addresses and FCS"]
    E --> W[Signals on the cable]
```

| Protocol | Job |
|---|---|
| IP | Gets a packet to an address, even across networks |
| TCP | Reliable, ordered stream. Resends what is lost |
| UDP | Single messages, no resending. Low delay |
| ARP | Finds the MAC address that belongs to an IPv4 address |

Before board A can send to `192.168.50.2`, it asks who has that address:

```mermaid
sequenceDiagram
    participant A as Board A
    participant B as Board B
    A->>B: ARP request to everyone: who has 192.168.50.2?
    B->>A: ARP reply: 192.168.50.2 is at my MAC address
    A->>B: IPv4 frame to that MAC address
```

## 7. Look at your link

On a Raspberry Pi with a cable connected:

```bash
ip link show eth0          # MAC address (after link/ether) and state
sudo ethtool eth0          # speed, duplex, link detected
ip -s link show eth0       # bytes, packets and errors
ip neigh                   # MAC addresses learned with ARP
```

If `ethtool` is missing, install it with `sudo apt install ethtool`.

## 8. Capture real frames

```bash
sudo apt install tcpdump
sudo tcpdump -i eth0 -e -XX -c 5
```

`-e` shows the MAC addresses and EtherType, `-XX` shows every byte in hex, and `-c 5` stops after five frames. Capture only on networks you are allowed to inspect.

[Wireshark](https://www.wireshark.org/) shows the same thing with each field labelled.

A capture usually has **no preamble and no FCS**, because the hardware removes or adds them. Frames your own board sends can also look shorter than 64 bytes, because padding may be added after the capture point.

## 9. Send your own frame

This needs two Linux devices on the same cable or switch. No IP addresses are needed. Copy [send_frame.py](examples/send_frame.py) and [receive_frame.py](examples/receive_frame.py).

```bash
# receiver
sudo python3 receive_frame.py eth0

# sender
sudo python3 send_frame.py eth0 "hello"
```

The receiver prints the source, destination, type and text. `sudo` is needed because raw frames skip the normal network layers. These scripts use a Linux feature (`AF_PACKET`) and do not run on Windows or macOS.

## Common mistakes

- Expecting Ethernet to resend a lost frame. TCP does that
- Confusing MAC addresses (local) with IP addresses (across networks)
- Confusing Mbit/s with MB/s: 1000 Mbit/s is 125 MB/s
- Assuming Power over Ethernet works without the hardware for it
- Using the wrong interface name. Check with `ip -br link`

## Exercises

1. Find your board's MAC address. Is it unicast or multicast?

   <details><summary>Answer</summary>

   It follows `link/ether` in `ip link show eth0`. An interface's own address is unicast, so the first byte is even.
   </details>

2. What speed did your link agree on?

   <details><summary>Answer</summary>

   The `Speed` line of `sudo ethtool eth0`. If two gigabit devices show 100Mb/s, suspect the cable.
   </details>

3. Capture one frame. Mark the destination, source and EtherType in the hex.

   <details><summary>Answer</summary>

   Bytes 1-6 are the destination, 7-12 the source, 13-14 the EtherType.
   </details>

4. You send 10 bytes of payload. How long is the frame on the cable, from destination to FCS?

   <details><summary>Answer</summary>

   64 bytes. The payload is padded to 46: 6 + 6 + 2 + 46 + 4.
   </details>

5. Send a frame to the receiver's MAC address instead of broadcast.

   <details><summary>Answer</summary>

   `sudo python3 send_frame.py eth0 "hello" <receiver MAC>`
   </details>

6. Clear the address table with `sudo ip neigh flush dev eth0`, start `sudo tcpdump -i eth0 -e -n arp`, and `ping` the other board from a second terminal. What appears first?

   <details><summary>Answer</summary>

   An ARP request to `ff:ff:ff:ff:ff:ff`, then a reply to your MAC address.
   </details>

## Boards

| Board | Pins or connector |
|---|---|
| [NVIDIA Jetson Nano 2GB Developer Kit](../../boards/jetson/nano-2gb/README.md) | Gigabit port |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | Gigabit port (J43) |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | Gigabit port |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | Gigabit port |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | Gigabit port |

## Specifications and references

- [ByteLens](https://bytelens.dev/): inspect the bytes of a frame. Do not paste captures that contain private data into a website
- [Protocol Explorer](https://protocol-explorer-alpha.vercel.app/) by Dilum Sanjaya: an interactive site about internet protocols
- [IEEE 802.3 working group](https://www.ieee802.org/3/)
- [IANA list of EtherType values](https://www.iana.org/assignments/ieee-802-numbers/ieee-802-numbers.xhtml)
- [RFC 791: IP](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 826: ARP](https://www.rfc-editor.org/rfc/rfc826)
- [RFC 768: UDP](https://www.rfc-editor.org/rfc/rfc768)
- [RFC 9293: TCP](https://www.rfc-editor.org/rfc/rfc9293)

*The commands have not been tested on a board.*
