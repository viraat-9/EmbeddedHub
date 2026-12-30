# Setup

## 1. What you need

- A USB-B cable

## 2. Install the toolchain

Install the [Arduino IDE](https://www.arduino.cc/en/software), then select your board and port.

## 3. First run

Upload this to blink the onboard LED:

```cpp
void setup() {
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  digitalWrite(LED_BUILTIN, HIGH);
  delay(500);
  digitalWrite(LED_BUILTIN, LOW);
  delay(500);
}
```
