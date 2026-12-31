# PWM

PWM (pulse-width modulation) switches a pin on and off quickly so that a digital pin can act like a variable one: dimming LEDs, setting motor speed, positioning servos.

## Files in this folder

| File | What it is |
|---|---|
| `README.md` (this page) | The full explanation |
| [guide.html](guide.html) | The same explanation for a browser |
| [examples/fade.py](examples/fade.py) | Raspberry Pi example |
| [examples/fade/fade.ino](examples/fade/fade.ino) | Arduino sketch |

## Basic words

| Word | Meaning |
|---|---|
| Period | The time of one on-off cycle |
| Frequency | Cycles per second, in hertz (Hz). It is 1 / period |
| Duty cycle | The share of each period that the pin is high |
| Servo | A motor that moves to an angle set by the pulse width |

## How it works

PWM has no frames or addresses. It is a repeating pulse whose width carries the value.

| Duty cycle | Each period | Average on a 3.3 V pin |
|---|---|---|
| 0% | always low | 0 V |
| 25% | high a quarter of the time | about 0.8 V |
| 50% | high half the time | about 1.65 V |
| 100% | always high | 3.3 V |

The pin is never at 1.65 V: it alternates between 0 and 3.3 V, and the LED or motor responds to the average.

## Hardware and software PWM

**Hardware PWM** is made by a timer and stays steady. Only some pins have it. **Software PWM** is made by the program; it works on any pin but can jitter.

## Servos

A hobby servo usually expects a pulse every 20 ms (50 Hz) about 1 to 2 ms wide, which sets the angle. Check its datasheet, and power it separately from the board with a shared ground.

## Hardware you need

| Item | Quantity | Purpose |
|---|---|---|
| Raspberry Pi or Arduino | 1 | Makes the pulses |
| LED and 330 Ω resistor | 1 each | Shows the duty cycle |
| Servo and separate 5 V supply | optional | Position control |

## Drivers and software

| Where | What is needed | How to check |
|---|---|---|
| Raspberry Pi | `gpiozero` (software PWM by default); hardware PWM needs a device tree overlay | `ls /sys/class/pwm` |
| Arduino and ESP32 | `analogWrite`, built in | Upload the sketch |

## Try it

Wire an LED with a 330 Ω resistor from GPIO18 (pin 12) to ground and run [examples/fade.py](examples/fade.py):

```bash
python3 fade.py
```

The library's default makes the pulses in software, which is enough for an LED. On an Arduino, open [examples/fade/fade.ino](examples/fade/fade.ino).

## Common mistakes

- Expecting a smooth voltage without a filter
- Using a pin without PWM
- Powering a motor or servo from a signal pin
- A frequency so low that an LED visibly flickers

## Exercises

1. What is the period of a 50 Hz signal?

   <details><summary>Answer</summary>

   20 ms.
   </details>

2. A pulse is high 1.5 ms of every 20 ms. What is the duty cycle?

   <details><summary>Answer</summary>

   7.5%.
   </details>

3. `analogWrite(9, 64)` gives about what duty cycle?

   <details><summary>Answer</summary>

   25%, since the range is 0 to 255.
   </details>

4. Set the LED to a steady 10% brightness.

   <details><summary>Answer</summary>

   Use `led.value = 0.1` in place of `led.pulse(...)`.
   </details>

## Specifications and references

- PWM has no standard: check the datasheet of the LED driver, motor driver or servo
- [Linux PWM interface](https://docs.kernel.org/driver-api/pwm.html)
- [Arduino analogWrite](https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/)

## Boards

| Board | Pins or connector |
|---|---|
| [Arduino Nano](../../boards/arduino/nano/README.md) | D3, D5, D6, D9, D10, D11 |
| [Arduino UNO R3](../../boards/arduino/uno-r3/README.md) | D3, D5, D6, D9, D10, D11 |
| [Arduino UNO R4 WiFi](../../boards/arduino/uno-r4-wifi/README.md) | D3, D5, D6, D9, D10, D11 |
| [ESP32-C3-DevKitM-1](../../boards/esp32/esp32-c3/README.md) | header GPIOs |
| [ESP32-DevKitC V4](../../boards/esp32/esp32-devkit/README.md) | header GPIOs |
| [ESP32-S3-DevKitC-1 (v1.1)](../../boards/esp32/esp32-s3/README.md) | header GPIOs |
| [NVIDIA Jetson Nano 4 GB](../../boards/jetson/nano-4gb/README.md) | pins 32, 33 |
| [NVIDIA Jetson Orin Nano Developer Kit](../../boards/jetson/orin-nano/README.md) | pins 15, 32, 33 |
| [Raspberry Pi 4 Model B](../../boards/raspberry-pi/pi-4/README.md) | pins 32, 33 |
| [Raspberry Pi 5](../../boards/raspberry-pi/pi-5/README.md) | pins 32, 33 |

*The examples have not been run on hardware.*
