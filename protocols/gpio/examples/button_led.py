"""Light an LED while a button is pressed. Run: python3 button_led.py"""
from signal import pause

from gpiozero import LED, Button

button = Button(2)  # GPIO2 to ground, uses the pull-up
led = LED(17)

button.when_pressed = led.on
button.when_released = led.off
pause()
