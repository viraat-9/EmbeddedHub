#include <Arduino_CAN.h>

uint8_t count = 0;

void setup() {
  Serial.begin(115200);
  if (!CAN.begin(CanBitRate::BR_500k)) {
    Serial.println("CAN failed to start");
    while (true) {}
  }
}

void loop() {
  uint8_t const data[] = {count++};
  CanMsg const message(CanStandardId(0x20), sizeof(data), data);
  CAN.write(message);

  if (CAN.available()) {
    CanMsg const received = CAN.read();
    Serial.println(received.data[0]);
  }
  delay(1000);
}
