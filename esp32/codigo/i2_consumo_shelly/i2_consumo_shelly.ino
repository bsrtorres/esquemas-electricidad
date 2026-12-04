// I2 · Leer el consumo de la campana (Shelly 1PM Gen3) y avisar con LEDs
// Cada 2 s pide  http://IP_SHELLY/rpc/Switch.GetStatus?id=0  y busca "apower" en la respuesta.
#include <WiFi.h>
#include <HTTPClient.h>

const char* RED   = "NOMBRE_DE_LA_RED";
const char* CLAVE = "CONTRASEÑA";
const char* IP_SHELLY = "192.168.1.84";   // IP del 1PM de la campana

const int LED_VERDE = 22;   // apagada (menos de 5 W)
const int LED_ROJO  = 23;   // funcionando
const float UMBRAL = 5.0;   // W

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
  WiFi.begin(RED, CLAVE);
  while (WiFi.status() != WL_CONNECTED) delay(300);
  Serial.print("Conectado. Mi IP: ");
  Serial.println(WiFi.localIP());
}

void loop() {
  HTTPClient http;
  http.begin("http://" + String(IP_SHELLY) + "/rpc/Switch.GetStatus?id=0");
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
