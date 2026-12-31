#include <SPI.h>

void setup() {
  Serial.begin(115200);
  SPI.begin();
}

void loop() {
  SPI.beginTransaction(SPISettings(1000000, MSBFIRST, SPI_MODE0));
  byte reply = SPI.transfer(0xA5);
  SPI.endTransaction();
  Serial.println(reply, HEX);   // A5 when MOSI is wired to MISO
  delay(1000);
}
