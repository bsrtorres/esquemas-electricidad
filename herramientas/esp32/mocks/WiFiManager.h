#pragma once
#include "Arduino.h"
#include "WiFi.h"
#include <cstring>
class WiFiManagerParameter {
 public:
  WiFiManagerParameter(const char* id, const char* label, const char* def, int length) : v(def) { (void)id; (void)label; (void)length; }
  const char* getValue() const { return v.c_str(); }
  std::string v;
};
class WiFiManager {
 public:
  bool addParameter(WiFiManagerParameter*) { return true; }
  void setAPStaticIPConfig(IPAddress, IPAddress, IPAddress) {}
  bool autoConnect(const char*, const char* = nullptr) { return true; }
  bool startConfigPortal(const char*, const char* = nullptr) { return true; }
};
struct EspClass { void restart() {} };
extern EspClass ESP;
