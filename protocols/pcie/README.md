# PCIe

PCIe (PCI Express) is the fast link inside computers that connects the processor to drives, network cards and accelerators. On single-board computers it is mostly used for NVMe solid-state drives and M.2 cards.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/pcie_link.py](examples/pcie_link.py) | Raspberry Pi example |

## Basic words

| Word | Meaning |
|---|---|
| Root complex | The processor's end of the link |
| Endpoint | The card or drive at the other end |
| Switch | Splits one link into several |
| Lane | One pair of wires in each direction |
| Link | The one or more lanes between two parts |
| Packet | A block of bytes sent over the link |

## Wiring

Each PCIe link joins exactly two parts, unlike a shared bus. You do not wire it with jumpers: a card goes into a slot, or a flat cable goes into a connector.

```mermaid
flowchart LR
    A[Processor] <-->|lanes| B[NVMe drive]
```

Each lane has one [differential pair](../usb/README.md) to send and one to receive, so both directions work at once. A link is named by its lane count: x1, x2, x4 and so on. A link also needs a reference clock, a reset line and power.

## Generations and speeds

| Generation | Rate per lane | Usable data per lane, each direction |
|---|---|---|
| Gen 1 | 2.5 GT/s | about 250 MB/s |
| Gen 2 | 5 GT/s | about 500 MB/s |
| Gen 3 | 8 GT/s | about 985 MB/s |

GT/s means billions of transfers per second on the wire. Gen 1 and 2 send 10 bits for every 8 bits of data. Gen 3 sends 130 for every 128. Both ends agree on the highest generation and lane count they share.

## The packet

A read or write travels as a **transaction layer packet** (TLP). Three layers each add their part:

| Layer | Job | Adds |
|---|---|---|
| Transaction | What to do and at which address | Header and data |
| Data link | Delivery without errors | Sequence number and checksum |
| Physical | Bits on the wires | Start and end markers |

A Gen 1 or Gen 2 packet:

<!-- frame: Start:1 byte, Sequence:2 bytes, Header:12 or 16 bytes, Data:0 to 4096 bytes, ECRC:0 or 4 bytes, LCRC:4 bytes, End:1 byte -->

Gen 3 marks the start differently and has no end byte.

| Part | Job |
|---|---|
| Sequence | Numbers the packets so a lost one is noticed |
| Header | Type, length, address and who is asking |
| Data | The bytes being moved |
| ECRC | Optional check carried from one end to the other |
| LCRC | Check for this one link; a bad packet is sent again |

### A real example

Reading from a drive takes two packets: a read request with no data, and a **completion** that carries the data back.

```mermaid
sequenceDiagram
    participant C as Processor
    participant D as Drive
    C->>D: Memory read request, 64 bytes
    D->>C: Completion with 64 bytes
```

## How a device is found

At start-up the processor reads each device's **configuration space**: its vendor ID, device ID, class and the amount of address space it wants. Linux then assigns addresses and loads a driver. Devices can write straight into memory (**DMA**) and signal the processor with a message called **MSI**.

## Connectors

| Connector | Typical use |
|---|---|
| M.2 Key M | NVMe drives, up to four lanes |
| M.2 Key E | Wireless cards (these slots may also carry USB) |
| Raspberry Pi 5 flat connector | One lane, through an M.2 HAT or adapter |

A card that fits a slot may still not work: check the key, length, power and driver.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi 5 | 1 | Has the connector |
| M.2 HAT or adapter | 1 | Holds the drive |
| M.2 NVMe drive | 1 | The device |
| 5 V / 5 A supply | 1 | Enough power for board and drive |

Turn the power off before fitting or removing anything.

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi 5 | PCIe driver is built in; `dtparam=pciex1` for hardware that is not HAT+ | `lspci` |
| Jetson | Built into JetPack; some wireless cards need extra drivers | `lspci -k` |
| NVMe drive | The `nvme` driver | `lsblk` shows `nvme0n1` |

Gen 3 on a Raspberry Pi 5 (`dtparam=pciex1_gen=3`) is not certified and may be unstable.

## Try it

With a drive fitted, on the board:

```bash
lspci
sudo lspci -vv | grep -E "LnkCap|LnkSta"
python3 pcie_link.py
```

[examples/pcie_link.py](examples/pcie_link.py) prints each device's IDs and the speed and width its link is running at, next to the most it supports.

## Common mistakes

- Plugging in while the power is on
- A flat cable inserted the wrong way round or not latched
- Expecting a four-lane drive to use four lanes on a one-lane connector
- A card with the wrong M.2 key

## Exercises

1. About how much data can Gen 2 x1 move each second, in one direction?

   <details><summary>Answer</summary>

   About 500 MB, before packet overhead.
   </details>

2. Why is it less than 5 gigabits divided by 8, which is 625 MB?

   <details><summary>Answer</summary>

   Gen 2 sends 10 bits for every 8 bits of data.
   </details>

3. A Gen 3 x4 drive sits on a Gen 2 x1 connector. What does the script show?

   <details><summary>Answer</summary>

   A current link of 5 GT/s x1, with a higher maximum for the drive.
   </details>

4. How many packets carry one small memory read?

   <details><summary>Answer</summary>

   Two transaction packets: the request and the completion.
   </details>

## Specifications and references

- [PCI-SIG specifications](https://pcisig.com/specifications) (the full documents are for members)
- [Linux PCI documentation](https://docs.kernel.org/PCI/index.html)
- [`lspci` manual](https://man7.org/linux/man-pages/man8/lspci.8.html)

## Boards

| Board | Connector |
|---|---|
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | M.2 Key E (J18) |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | two M.2 Key M (Gen 3 x4 and x2), one M.2 Key E |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | flat connector, Gen 2 x1 |

The Raspberry Pi 4 uses PCIe inside the board for its USB 3.0 ports but has no connector for it.

*The example has not been run on hardware.*
