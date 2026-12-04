// Cabeceras de prueba: imitan la API del núcleo Arduino-ESP32 3.x para comprobar con g++
// que los programas compilan (tipos y funciones) y para ejecutar los GRAFCET en el PC.
// No sustituyen a compilar en el Arduino IDE: no comprueban el hardware real.
#pragma once
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <string>
#include <algorithm>
typedef uint8_t byte;
#define HIGH 1
#define LOW 0
#define INPUT 0x01
#define OUTPUT 0x03
#define INPUT_PULLUP 0x05
#define PROGMEM
#define F(x) (x)
namespace sim { extern int pin[50]; extern int modo[50]; extern unsigned long ms; extern int analog[50]; extern uint32_t touch[50]; extern bool eco; extern std::string serie; }
inline void pinMode(uint8_t p, uint8_t m) { sim::modo[p] = m; if (m == INPUT_PULLUP) sim::pin[p] = HIGH; }
inline void digitalWrite(uint8_t p, uint8_t v) { sim::pin[p] = v ? 1 : 0; }
inline int digitalRead(uint8_t p) { return sim::pin[p]; }
inline uint16_t analogRead(uint8_t p) { return sim::analog[p]; }
inline uint32_t analogReadMilliVolts(uint8_t p) { return sim::analog[p] * 3300 / 4095; }
inline bool ledcAttach(uint8_t p, uint32_t freq, uint8_t res) { (void)freq; (void)res; sim::modo[p] = OUTPUT; return true; }
inline bool ledcWrite(uint8_t p, uint32_t duty) { sim::pin[p] = duty; return true; }
typedef uint32_t touch_value_t;
inline touch_value_t touchRead(uint8_t p) { return sim::touch[p]; }
inline unsigned long millis() { return sim::ms; }
inline void delay(uint32_t d) { sim::ms += d; }
inline long map(long x, long a, long b, long c, long d) { return (x - a) * (d - c) / (b - a) + c; }

class String : public std::string {
 public:
  String() {}
  String(const char* s) : std::string(s ? s : "") {}
  String(const std::string& s) : std::string(s) {}
  String(char c) : std::string(1, c) {}
  String(int v) : std::string(std::to_string(v)) {}
  String(unsigned int v) : std::string(std::to_string(v)) {}
  String(long v) : std::string(std::to_string(v)) {}
  String(unsigned long v) : std::string(std::to_string(v)) {}
  String(float v, unsigned d = 2) { char b[32]; snprintf(b, 32, "%.*f", d, v); assign(b); }
  String(double v, unsigned d = 2) { char b[32]; snprintf(b, 32, "%.*f", d, v); assign(b); }
  int indexOf(const String& s) const { auto i = find(s); return i == npos ? -1 : (int)i; }
  int indexOf(char c) const { auto i = find(c); return i == npos ? -1 : (int)i; }
  String substring(unsigned a) const { return a > size() ? String() : String(substr(a)); }
  String substring(unsigned a, unsigned b) const { return a > size() ? String() : String(substr(a, b - a)); }
  long toInt() const { return atol(c_str()); }
  float toFloat() const { return atof(c_str()); }
  unsigned int length() const { return size(); }
  String& operator+=(const String& s) { append(s); return *this; }
  String& operator+=(const char* s) { append(s); return *this; }
  String& operator+=(char c) { push_back(c); return *this; }
};
inline String operator+(const String& a, const String& b) { return String(std::string(a) + std::string(b)); }
inline String operator+(const String& a, const char* b) { return String(std::string(a) + b); }
inline String operator+(const char* a, const String& b) { return String(a + std::string(b)); }

class Print {
 public:
  template <typename T> void print(const T& v) { out(fmt(v)); }
  template <typename T> void println(const T& v) { out(fmt(v) + "\n"); }
  void println() { out("\n"); }
  void begin(unsigned long) {}
 protected:
  static std::string fmt(const char* s) { return s; }
  static std::string fmt(char* s) { return s; }
  static std::string fmt(const String& s) { return s; }
  static std::string fmt(char c) { return std::string(1, c); }
  static std::string fmt(int v) { return std::to_string(v); }
  static std::string fmt(unsigned v) { return std::to_string(v); }
  static std::string fmt(long v) { return std::to_string(v); }
  static std::string fmt(unsigned long v) { return std::to_string(v); }
  static std::string fmt(float v) { return String(v); }
  static std::string fmt(double v) { return String(v); }
  template <typename T> static std::string fmt(const T& v) { return v.toString(); }
  void out(const std::string& s) { sim::serie += s; if (sim::eco) fputs(s.c_str(), stdout); }
};
extern Print Serial;
void setup();
void loop();
