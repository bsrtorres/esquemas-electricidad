// I1 · El ESP32 como mando de un Shelly (API local RPC por HTTP)
// Cada pulsación en GPIO4 envía  http://IP_SHELLY/rpc/Switch.Toggle?id=0
// El ESP32 y el Shelly tienen que estar en la misma red WiFi.
#include <WiFi.h>
#include <WiFiManager.h>   // librería «WiFiManager» de tzapu (Administrar bibliotecas)
#include <Preferences.h>
#include <HTTPClient.h>

char ipShelly[40] = "192.168.1.80";   // valor de fábrica: se cambia en el portal

const int PULSADOR = 4;     // pulsador a GND
const int LED1 = 23;        // copia el estado del Shelly
bool anterior = HIGH;

// ---------- WiFi portátil (igual en I1, I2 e I3) ----------
// La primera vez, o si no encuentra la WiFi guardada, el ESP32 crea la red ESP32-PUESTO1
// (clave 12345678). Al conectarte con el móvil se abre una página para elegir la WiFi,
// escribir su clave y la IP del Shelly. Si no se abre sola: http://192.168.11.100
// Para cambiar algo más tarde: pulsa el botón BOOT en los 3 s después de encender
// (el LED de la placa parpadea rápido mientras espera).
const int BOOT = 0;         // botón BOOT de la placa
const int LED_WIFI = 2;     // LED de la placa: fijo = conectado
Preferences memoria;        // guarda la IP del Shelly aunque se quite la alimentación

void conectarWiFi(const char* clave, const char* etiqueta, char* valor, size_t largo) {
  pinMode(BOOT, INPUT_PULLUP);
  pinMode(LED_WIFI, OUTPUT);
  memoria.begin("aula", false);
  memoria.getString(clave, valor, largo);       // si no hay nada guardado, deja el valor de fábrica

  WiFiManager wm;
  WiFiManagerParameter campo(clave, etiqueta, valor, largo - 1);
  wm.addParameter(&campo);
  wm.setAPStaticIPConfig(IPAddress(192, 168, 11, 100), IPAddress(192, 168, 11, 100), IPAddress(255, 255, 255, 0));

  Serial.println("Pulsa BOOT en 3 s para cambiar la WiFi o la configuración");
  bool abrirPortal = false;
  unsigned long inicio = millis();
  while (millis() - inicio < 3000) {
    if (digitalRead(BOOT) == LOW) abrirPortal = true;
    digitalWrite(LED_WIFI, (millis() / 100) % 2);
    delay(10);
  }
  digitalWrite(LED_WIFI, LOW);

  bool conectado = abrirPortal ? wm.startConfigPortal("ESP32-PUESTO1", "12345678")
                               : wm.autoConnect("ESP32-PUESTO1", "12345678");
  if (!conectado) ESP.restart();

  if (strcmp(campo.getValue(), valor) != 0 && strlen(campo.getValue()) > 0) {  // cambiado en el portal
    strncpy(valor, campo.getValue(), largo - 1);
    valor[largo - 1] = 0;
    memoria.putString(clave, valor);
  }
  digitalWrite(LED_WIFI, HIGH);
  Serial.print("Conectado a ");
  Serial.print(WiFi.SSID());
  Serial.print(". Mi IP: ");
  Serial.println(WiFi.localIP());
  Serial.print(etiqueta);
  Serial.print(": ");
  Serial.println(valor);
}
// -----------------------------------------------------------

// Envía una orden RPC al Shelly y devuelve la respuesta (texto JSON)
String ordenShelly(const String& metodo) {
  HTTPClient http;
  http.begin("http://" + String(ipShelly) + "/rpc/" + metodo);
  int codigo = http.GET();
  String respuesta = (codigo == 200) ? http.getString() : "";
  http.end();
  Serial.print(metodo);
  Serial.print(" -> ");
  Serial.println(codigo == 200 ? respuesta : "ERROR " + String(codigo));
  return respuesta;
}

void setup() {
  pinMode(PULSADOR, INPUT_PULLUP);
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
  conectarWiFi("shelly", "IP del Shelly", ipShelly, sizeof(ipShelly));
}

void loop() {
  bool lectura = digitalRead(PULSADOR);
  if (lectura == LOW && anterior == HIGH) {           // se acaba de pulsar
    String r = ordenShelly("Switch.Toggle?id=0");     // cambia el relé
    // La respuesta dice cómo estaba ANTES: {"was_on":false}
    if (r.indexOf("\"was_on\":false") >= 0) digitalWrite(LED1, HIGH);
    if (r.indexOf("\"was_on\":true")  >= 0) digitalWrite(LED1, LOW);
    delay(50);                                        // antirrebote
  }
  anterior = lectura;
  digitalWrite(LED_WIFI, WiFi.status() == WL_CONNECTED);
}
