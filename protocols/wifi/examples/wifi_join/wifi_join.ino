#include <WiFi.h>

void setup() {
  Serial.begin(115200);
  WiFi.begin("your-network", "your-password");   // never commit real values
  while (WiFi.status() != WL_CONNECTED) delay(500);
  Serial.println(WiFi.localIP());
}

void loop() {}
