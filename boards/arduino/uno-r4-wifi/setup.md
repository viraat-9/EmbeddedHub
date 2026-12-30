# Setup

## 1. What you need

- A USB-C data cable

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

## 4. Recovery

If the board stops responding over USB, double-tap reset right after power-up.
