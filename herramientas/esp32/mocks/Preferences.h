#pragma once
#include "Arduino.h"
#include <cstring>
class Preferences {
 public:
  bool begin(const char*, bool = false) { return true; }
  size_t getString(const char*, char* value, size_t maxLen) { (void)value; (void)maxLen; return 0; }
  size_t putString(const char*, const char* v) { return strlen(v); }
};
