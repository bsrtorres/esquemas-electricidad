#pragma once
#include "Arduino.h"
struct IPAddress { std::string s; std::string toString() const { return s; } };
enum { WL_IDLE_STATUS = 0, WL_CONNECTED = 3 };
struct WiFiClass {
  bool softAP(const char*, const char* = nullptr) { return true; }
  IPAddress softAPIP() { return {"192.168.4.1"}; }
  int begin(const char*, const char*) { return 0; }
  int status() { return WL_CONNECTED; }
  IPAddress localIP() { return {"192.168.1.50"}; }
};
extern WiFiClass WiFi;
class WiFiClient {};
