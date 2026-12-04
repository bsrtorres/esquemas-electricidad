// I3 · MQTT: el ESP32 publica una medida y obedece órdenes
// Necesita la librería «PubSubClient» (Nick O'Leary) y un bróker MQTT en el aula (Mosquitto).
//   Publica  aula/puesto1/pot  -> valor del potenciómetro cada 5 s
//   Escucha  aula/puesto1/led  -> "ON" u "OFF"
#include <WiFi.h>
#include <PubSubClient.h>

const char* RED    = "NOMBRE_DE_LA_RED";
const char* CLAVE  = "CONTRASEÑA";
const char* BROKER = "192.168.1.10";   // IP del ordenador o Raspberry Pi con Mosquitto
const char* PUESTO = "puesto1";        // cambia el número: cada puesto, sus temas

const int POT = 34;
const int LED1 = 23;

WiFiClient red;
PubSubClient mqtt(red);
String temaPot, temaLed;
unsigned long ultimaPublicacion = 0;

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
  WiFi.begin(RED, CLAVE);
  while (WiFi.status() != WL_CONNECTED) delay(300);
  Serial.print("WiFi OK: ");
  Serial.println(WiFi.localIP());
  mqtt.setServer(BROKER, 1883);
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
