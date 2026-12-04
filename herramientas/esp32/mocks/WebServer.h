#pragma once
#include "Arduino.h"
#include <functional>
class WebServer {
 public:
  explicit WebServer(int) {}
  void on(const String&, std::function<void(void)>) {}
  void begin() {}
  void handleClient() {}
  void send(int, const char*, const String&) {}
  void send_P(int, const char*, const char*) {}
  String arg(const String&) { return ""; }
  bool hasArg(const String&) { return false; }
};
