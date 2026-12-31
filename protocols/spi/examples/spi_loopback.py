"""Send bytes with MOSI wired to MISO. Run: python3 spi_loopback.py"""
import spidev

spi = spidev.SpiDev()
spi.open(0, 0)  # bus 0, chip select 0
spi.max_speed_hz = 1_000_000
spi.mode = 0
print("received:", spi.xfer2([0xA5, 0x3C]))
spi.close()
