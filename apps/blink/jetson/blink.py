import time

import Jetson.GPIO as GPIO

PIN = 12  # physical header numbering

GPIO.setmode(GPIO.BOARD)
GPIO.setup(PIN, GPIO.OUT, initial=GPIO.LOW)
try:
    while True:
        GPIO.output(PIN, GPIO.HIGH)
        time.sleep(0.5)
        GPIO.output(PIN, GPIO.LOW)
        time.sleep(0.5)
finally:
    GPIO.cleanup()
