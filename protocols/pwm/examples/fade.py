"""Fade an LED on GPIO18 up and down. Run: python3 fade.py"""
from signal import pause

from gpiozero import PWMLED

led = PWMLED(18)
led.pulse(fade_in_time=1, fade_out_time=1)
pause()
