// Send back every line received on UART2: RX on GPIO16, TX on GPIO17.
// Serial is the USB monitor, so you can watch what arrives.

const int RX_PIN = 16;
const int TX_PIN = 17;

void setup() {
  Serial.begin(115200);
  Serial2.begin(115200, SERIAL_8N1, RX_PIN, TX_PIN);
}

void loop() {
  if (Serial2.available()) {
    String line = Serial2.readStringUntil('\n');
    Serial.println(line);
    Serial2.print("echo: " + line + "\n");
  }
}
