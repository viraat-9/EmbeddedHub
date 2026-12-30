# NVIDIA Jetson Nano 4 GB Developer Kit

A compact Linux computer with a GPU compute module on a carrier board, used for edge AI, computer vision and robotics. This page covers the original 4 GB kit, not the 2 GB model.

| Page | Contents |
|---|---|
| [Specifications](specifications.md) | Module, connectors, power, interfaces |
| [Pinout](pinout.md) | 40-pin header, J40 buttons, J48 jumper |
| [Setup](setup.md) | Power, OS, display, networking, diagnostics |
| [Resources](resources.md) | Official documentation and downloads |
| [Bring-up log](projects/bring-up-log.md) | Notes from one specific board |

## Carrier-board revisions: A02 and B01

| | A02 | B01 |
|---|---|---|
| Camera connectors (MIPI CSI-2) | One (J13) | Two (J13, J49) |
| Button header | J40, 8-pin | J50, different arrangement |

Check the revision printed on your board before wiring. The J40 pin mapping does not apply to B01.
