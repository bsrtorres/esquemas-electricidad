#pragma once
#include "Arduino.h"
#include "WiFi.h"
#include <functional>
class PubSubClient {
 public:
  explicit PubSubClient(WiFiClient&) {}
  PubSubClient& setServer(const char*, uint16_t) { return *this; }
  PubSubClient& setCallback(std::function<void(char*, uint8_t*, unsigned int)> f) { cb = f; return *this; }
  bool connect(const char*) { con = true; return true; }
  bool connected() { return con; }
  bool publish(const char*, const char*) { return true; }
  bool subscribe(const char*) { return true; }
  bool loop() { return true; }
  std::function<void(char*, uint8_t*, unsigned int)> cb;
  bool con = false;
};
