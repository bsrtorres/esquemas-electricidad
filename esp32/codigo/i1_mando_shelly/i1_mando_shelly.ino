// I1 · El ESP32 como mando de un Shelly (API local RPC por HTTP)
// Cada pulsación en GPIO4 envía  http://IP_SHELLY/rpc/Switch.Toggle?id=0
// El ESP32 y el Shelly tienen que estar en la misma red WiFi.
#include <WiFi.h>
#include <HTTPClient.h>

const char* RED   = "NOMBRE_DE_LA_RED";     // WiFi del aula
const char* CLAVE = "CONTRASEÑA";
const char* IP_SHELLY = "192.168.1.80";     // IP del Shelly que vas a mandar

const int PULSADOR = 4;     // pulsador a GND
const int LED_WIFI = 2;     // LED de la placa: encendido = conectado
const int LED1 = 23;        // copia el estado del Shelly

bool anterior = HIGH;

// Envía una orden RPC al Shelly y devuelve la respuesta (texto JSON)
String ordenShelly(const String& metodo) {
  HTTPClient http;
  http.begin("http://" + String(IP_SHELLY) + "/rpc/" + metodo);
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
  pinMode(LED_WIFI, OUTPUT);
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
  WiFi.begin(RED, CLAVE);
  Serial.print("Conectando");
  while (WiFi.status() != WL_CONNECTED) { delay(300); Serial.print("."); }
  digitalWrite(LED_WIFI, HIGH);
  Serial.print("\nConectado. Mi IP: ");
  Serial.println(WiFi.localIP());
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
