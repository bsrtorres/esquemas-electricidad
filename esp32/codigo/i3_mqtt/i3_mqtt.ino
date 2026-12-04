// I3 · MQTT: el ESP32 publica una medida y obedece órdenes
// Necesita las librerías «PubSubClient» (Nick O'Leary) y «WiFiManager» (tzapu),
// y un bróker MQTT en el aula (Mosquitto).
//   Publica  aula/puesto1/pot  -> valor del potenciómetro cada 5 s
//   Escucha  aula/puesto1/led  -> "ON" u "OFF"
#include <WiFi.h>
#include <WiFiManager.h>   // librería «WiFiManager» de tzapu (Administrar bibliotecas)
#include <Preferences.h>
#include <PubSubClient.h>

char broker[40] = "192.168.1.10";   // IP del bróker: se cambia en el portal
const char* PUESTO = "puesto1";     // cambia el número: cada puesto, sus temas

const int POT = 34;
const int LED1 = 23;

WiFiClient red;
PubSubClient mqtt(red);
String temaPot, temaLed;
unsigned long ultimaPublicacion = 0;

// ---------- WiFi portátil (igual en I1, I2 e I3) ----------
// La primera vez, o si no encuentra la WiFi guardada, el ESP32 crea la red ESP32-PUESTO1
// (clave 12345678). Al conectarte con el móvil se abre una página para elegir la WiFi,
// escribir su clave y la IP del bróker MQTT. Si no se abre sola: http://192.168.11.100
// Para cambiar algo más tarde: pulsa el botón BOOT en los 3 s después de encender
// (el LED de la placa parpadea rápido mientras espera).
const int BOOT = 0;         // botón BOOT de la placa
const int LED_WIFI = 2;     // LED de la placa: fijo = conectado
Preferences memoria;        // guarda la IP del bróker aunque se quite la alimentación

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

// Se ejecuta cada vez que llega un mensaje de un tema al que estamos suscritos
void mensaje(char* tema, byte* datos, unsigned int largo) {
  String texto;
  for (unsigned int i = 0; i < largo; i++) texto += (char)datos[i];
  Serial.print("Recibido ");
  Serial.print(tema);
  Serial.print(": ");
  Serial.println(texto);
  if (texto == "ON")  digitalWrite(LED1, HIGH);
  if (texto == "OFF") digitalWrite(LED1, LOW);
}

void conectarMQTT() {
  while (!mqtt.connected()) {
    Serial.print("Conectando al bróker... ");
    String id = "esp32-" + String(PUESTO);
    if (mqtt.connect(id.c_str())) {
      Serial.println("OK");
      mqtt.subscribe(temaLed.c_str());
    } else {
      Serial.println("fallo, reintento en 2 s");
      delay(2000);
    }
  }
}

void setup() {
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
  temaPot = "aula/" + String(PUESTO) + "/pot";
  temaLed = "aula/" + String(PUESTO) + "/led";
  conectarWiFi("broker", "IP del broker MQTT", broker, sizeof(broker));
  mqtt.setServer(broker, 1883);
  mqtt.setCallback(mensaje);
}

void loop() {
  if (!mqtt.connected()) conectarMQTT();
  mqtt.loop();                                  // atiende los mensajes que llegan
  if (millis() - ultimaPublicacion > 5000) {
    ultimaPublicacion = millis();
    String valor = String(analogRead(POT));
    mqtt.publish(temaPot.c_str(), valor.c_str());
    Serial.print("Publicado ");
    Serial.print(temaPot);
    Serial.print(" = ");
    Serial.println(valor);
  }
}
