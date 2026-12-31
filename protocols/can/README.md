# CAN

CAN is a robust bus for cars and machines. Many devices share one pair of wires, and messages are labelled by what they contain, not who they are for.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/can_send/can_send.ino](examples/can_send/can_send.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Node | A device on the bus |
| Controller | Hardware that builds and checks frames |
| Transceiver | A chip that turns controller signals into the two bus wires |
| CANH / CANL | The two wires; the difference between them carries the bit |
| Identifier | A number naming the message. Lower numbers win |

## Wiring

```mermaid
flowchart LR
    A[Controller and transceiver A] ---|CANH and CANL| B[Controller and transceiver B]
```

A controller pin cannot drive the bus: each node needs a transceiver. Put a 120 Ω resistor at each of the two ends of the bus.

## The frame

This is a classic data frame with an 11-bit identifier.

<!-- frame: SOF:1, ID:11, RTR:1, IDE:1, r0:1, DLC:4, Data:0-64, CRC:15, CRC del:1, ACK:1, ACK del:1, EOF:7 -->

| Field | Bits | Job |
|---|---|---|
| SOF | 1 | Start of frame |
| ID | 11 | What the message is, and its priority |
| RTR | 1 | Marks a request for data |
| IDE | 1 | Marks a 29-bit identifier |
| r0 | 1 | Reserved |
| DLC | 4 | Number of data bytes, 0 to 8 |
| Data | 0 to 64 | The payload |
| CRC and delimiter | 16 | Error check |
| ACK and delimiter | 2 | Any node that received the frame correctly confirms it |
| EOF | 7 | End of frame |

A frame with 8 data bytes is 108 bits, plus **stuffed bits**: after five equal bits an opposite one is added to keep receivers in step.

## Arbitration and errors

If two nodes start together, each watches the bus. A 0 overrides a 1, so the node sending a 1 while the bus shows 0 stops and retries later. The lower identifier wins and nothing is lost. A frame that fails its check is sent again automatically.

CAN FD is a newer form with up to 64 data bytes.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| UNO R4 WiFi or other CAN node | 2 | A node needs someone to ACK it |
| CAN transceiver module | 2 | One per node, matching its voltage |
| 120 Ω resistor | 2 | One at each end |
| Twisted-pair wire and common ground | 1 | The bus |
| CAN HAT or USB-CAN adapter | optional | For a Pi or computer |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| UNO R4 WiFi | `Arduino_CAN`, included with the board package | Sketch prints no start error |
| ESP32 | TWAI driver in ESP-IDF | ESP-IDF TWAI examples |
| Linux (Pi with HAT, USB adapter) | SocketCAN, plus the adapter's driver, such as `mcp251x` for MCP2515 HATs; `can-utils` | `ip -details link show can0` |

## Try it

A Raspberry Pi has no CAN controller, so this example uses two UNO R4 WiFi boards, or one plus any other CAN node. Each needs a 3.3 V or 5 V compatible transceiver, chosen to match the board. Open [examples/can_send/can_send.ino](examples/can_send/can_send.ino). Check the CAN pins in the [UNO R4 WiFi notes](../../boards/arduino/uno-r4-wifi/README.md), where the two sources disagree.

## Common mistakes

- No transceiver
- Missing or extra termination resistors
- Nodes set to different bit rates
- Testing with only one node: with nobody to ACK, the frame is repeated

## Exercises

1. Two nodes send identifiers 0x100 and 0x080 at once. Which goes first?

   <details><summary>Answer</summary>

   0x080, the lower number.
   </details>

2. How many termination resistors does a bus need?

   <details><summary>Answer</summary>

   Two, one at each end.
   </details>

3. What is the largest classic CAN payload?

   <details><summary>Answer</summary>

   8 bytes.
   </details>

4. With power off, what resistance do you expect between CANH and CANL on a correct bus?

   <details><summary>Answer</summary>

   About 60 Ω: two 120 Ω resistors in parallel.
   </details>

## Specifications and references

- [ISO 11898-1, the CAN data link layer](https://www.iso.org/standard/86384.html) (paid)
- [CAN in Automation](https://www.can-cia.org/)
- [Linux SocketCAN](https://docs.kernel.org/networking/can.html)
- [ESP-IDF TWAI](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/peripherals/twai.html)
- [Arduino UNO R4 WiFi CAN](https://docs.arduino.cc/tutorials/uno-r4-wifi/can/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | needs an external transceiver |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | TWAI controller, needs a transceiver |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | TWAI controller, needs a transceiver |

*The examples have not been run on hardware.*
