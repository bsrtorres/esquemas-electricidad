#pragma once
#include "Arduino.h"
class HTTPClient {
 public:
  bool begin(const String& url) { ultimaURL = url; return true; }
  int GET() { return 200; }
  String getString() { return respuesta; }
  void end() {}
  static String respuesta, ultimaURL;
};
