// I2 · Leer el consumo de la campana (Shelly 1PM Gen3) y avisar con LEDs
// Cada 2 s pide  http://IP_SHELLY/rpc/Switch.GetStatus?id=0  y busca "apower" en la respuesta.
#include <WiFi.h>
#include <WiFiManager.h>   // librería «WiFiManager» de tzapu (Administrar bibliotecas)
#include <Preferences.h>
#include <HTTPClient.h>

char ipShelly[40] = "192.168.1.84";   // IP del 1PM de la campana: se cambia en el portal

const int LED_VERDE = 22;   // apagada (menos de 5 W)
const int LED_ROJO  = 23;   // funcionando
const float UMBRAL = 5.0;   // W

// ---------- WiFi portátil (igual en I1, I2 e I3) ----------
// La primera vez, o si no encuentra la WiFi guardada, el ESP32 crea la red ESP32-PUESTO1
// (clave 12345678). Al conectarte con el móvil se abre una página para elegir la WiFi,
// escribir su clave y la IP del Shelly 1PM. Si no se abre sola: http://192.168.11.100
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

// Saca el número que sigue a "clave": en un texto JSON sencillo
float valorJSON(const String& json, const String& clave) {
  int i = json.indexOf("\"" + clave + "\":");
  if (i < 0) return -1;
  return json.substring(i + clave.length() + 3).toFloat();
}

void setup() {
  pinMode(LED_VERDE, OUTPUT);
  pinMode(LED_ROJO, OUTPUT);
  Serial.begin(115200);
  conectarWiFi("shelly", "IP del Shelly 1PM", ipShelly, sizeof(ipShelly));
}

void loop() {
  HTTPClient http;
  http.begin("http://" + String(ipShelly) + "/rpc/Switch.GetStatus?id=0");
  if (http.GET() == 200) {
    String json = http.getString();
    float potencia = valorJSON(json, "apower");    // W
    float tension  = valorJSON(json, "voltage");   // V
    Serial.print("Campana: ");
    Serial.print(potencia);
    Serial.print(" W   Red: ");
    Serial.print(tension);
    Serial.println(" V");
    digitalWrite(LED_ROJO,  potencia >= UMBRAL);
    digitalWrite(LED_VERDE, potencia < UMBRAL);
  } else {
    Serial.println("No responde el Shelly");
  }
  http.end();
  delay(2000);
}
