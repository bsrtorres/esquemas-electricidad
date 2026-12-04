#include "Arduino.h"
#include "WiFi.h"
#include "HTTPClient.h"
namespace sim { int pin[50]; int modo[50]; unsigned long ms = 0; int analog[50]; uint32_t touch[50]; bool eco = false; std::string serie; }
Print Serial;
#include "WiFiManager.h"
EspClass ESP;
WiFiClass WiFi;
String HTTPClient::respuesta = "{\"id\":0,\"apower\":123.4,\"voltage\":231.2,\"was_on\":false}";
String HTTPClient::ultimaURL;
