from signal import pause

from gpiozero import LED

led = LED(17)  # GPIO17, physical pin 11
led.blink(on_time=0.5, off_time=0.5)
pause()
