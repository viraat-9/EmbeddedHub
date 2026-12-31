# Troubleshooting

## The status LED

| You see | Meaning |
|---|---|
| Red | Power is connected, or the board is shut down |
| Green | Running |
| Green with short breaks | Reading the microSD card |

### Flash codes

Long flashes come first, then short ones, then a pause.

| Long | Short | Meaning |
|---|---|---|
| 0 | 3 | General failure to boot |
| 0 | 4 | `start*.elf` not found |
| 0 | 7 | Kernel image not found |
| 0 | 8 | Memory failure |
| 0 | 9 | Not enough memory |
| 0 | 10 | Halted |
| 1 | 2 | microSD drawing too much current |
| 2 | 1 | Partition is not FAT |
| 2 | 2 | Cannot read the partition |
| 2 | 3 | Extended partition is not FAT |
| 2 | 4 | File signature mismatch |
| 3 | 1 | EEPROM error |
| 3 | 2 | EEPROM is write protected |
| 3 | 3 | I2C error |
| 3 | 4 | Secure boot settings not valid |
| 4 | 3 | RP1 chip not found |
| 4 | 4 | Unsupported board |
| 4 | 5 | Fatal firmware error |
| 4 | 6 or 7 | Power failure |

## Common problems

| Problem | Try |
|---|---|
| Nothing on screen | Use HDMI0, connect the screen before power, and check that the card was written |
| Restarts or warnings about power | Use the 5 A supply and a good cable |
| USB drive not working or not booting | A 3 A supply limits USB current |
| Slow under load | Check the temperature and fit cooling |
| `.local` name not found | Use the IP address from your router |
| NVMe drive not seen | Reseat the flat cable; for adapters that are not HAT+, add `dtparam=pciex1` |

## Useful commands

```bash
vcgencmd measure_temp
vcgencmd get_throttled
vcgencmd pmic_read_adc
dmesg | tail -30
lsblk
lsusb
lspci
```

`get_throttled` returns a number whose bits mean:

| Bit value | Meaning |
|---|---|
| `0x1` | Under-voltage now |
| `0x2` | Processor speed capped now |
| `0x4` | Throttled now |
| `0x8` | Soft temperature limit now |
| `0x10000` | Under-voltage has happened |
| `0x20000` | Speed capping has happened |
| `0x40000` | Throttling has happened |
| `0x80000` | Soft temperature limit has happened |

`throttled=0x0` means no problem since start.

## Still stuck

Ask on the [Raspberry Pi forums](https://forums.raspberrypi.com/). For a serial view of the boot, connect a debug probe to the UART connector: see [pinout](pinout.md).
