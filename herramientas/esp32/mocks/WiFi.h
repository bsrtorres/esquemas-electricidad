#pragma once
#include "Arduino.h"
struct IPAddress {
  std::string s;
  IPAddress(const char* t = "0.0.0.0") : s(t) {}
  IPAddress(std::string t) : s(t) {}
  IPAddress(int a, int b, int c, int d) : s(std::to_string(a) + "." + std::to_string(b) + "." + std::to_string(c) + "." + std::to_string(d)) {}
  std::string toString() const { return s; }
};
enum { WL_IDLE_STATUS = 0, WL_CONNECTED = 3 };
struct WiFiClass {
  bool softAP(const char*, const char* = nullptr) { return true; }
  bool softAPConfig(IPAddress a, IPAddress, IPAddress) { ap = a; return true; }
  IPAddress softAPIP() { return ap; }
  IPAddress ap{"192.168.4.1"};
  bool disconnect(bool = false) { return true; }
  int begin(const char*, const char*) { return 0; }
  int status() { return WL_CONNECTED; }
  IPAddress localIP() { return IPAddress("192.168.1.50"); }
  String SSID() { return "RED_DEL_AULA"; }
};
extern WiFiClass WiFi;
class WiFiClient {};
