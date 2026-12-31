#include <BLEDevice.h>
#include <BLEServer.h>

const char* SERVICE = "6f1c0001-2b4e-4d2a-9c1f-5a7b8c9d0e1f";
const char* VALUE = "6f1c0002-2b4e-4d2a-9c1f-5a7b8c9d0e1f";

void setup() {
  BLEDevice::init("EmbeddedHub");
  BLEServer* server = BLEDevice::createServer();
  BLEService* service = server->createService(SERVICE);
  BLECharacteristic* characteristic = service->createCharacteristic(
      VALUE, BLECharacteristic::PROPERTY_READ);
  characteristic->setValue("hello");
  service->start();
  BLEDevice::getAdvertising()->addServiceUUID(SERVICE);
  BLEDevice::startAdvertising();
}

void loop() {}
