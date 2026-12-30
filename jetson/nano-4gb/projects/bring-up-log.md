# Bring-up log

One Jetson Nano 4 GB, likely revision A02 (one camera connector, J40 header, J48 jumper). Confirm against the board markings.

Last updated: 2026-10-28

## Status

| Item | Status |
|---|---|
| Power | Working on 5 V, 2 A Micro-USB after removing the J48 jumper (green LED lit) |
| microSD | OS image installed, boots successfully |
| Display | No DP output at first; working after troubleshooting |
| APP partition | Initial 13160 MB, maximum 60859 MB |
| Barrel-jack supply (5 V, 4 A) | Not yet purchased |
| Power and reset buttons | Available; wiring and test pending |
| QSPI image | No update confirmed |

## To do

- [ ] Record the exact board model and revision from the labels
- [ ] Record the OS and JetPack/L4T version
- [ ] Verify the APP partition size with `df -h /`
- [ ] Test the J40 power and reset buttons
- [ ] Decide whether to jumper J40 pins 7–8
- [ ] Buy a 5 V, 4 A barrel-jack supply
- [ ] Record the display model and cable or adapter
- [ ] Keep the SD image name and flashing settings for recovery
