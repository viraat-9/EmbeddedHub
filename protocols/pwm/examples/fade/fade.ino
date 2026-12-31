const int LED = 9;   // a PWM pin on UNO and Nano; change for other boards

void setup() {
  pinMode(LED, OUTPUT);
}

void loop() {
  for (int duty = 0; duty <= 255; duty++) {
    analogWrite(LED, duty);
    delay(5);
  }
}
