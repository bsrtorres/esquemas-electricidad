// B1 · Primer programa: LED intermitente y monitor serie
// Placa: «ESP32 Dev Module». Monitor serie a 115200 baudios.
const int LED_PLACA = 2;    // LED azul que lleva la placa DevKit
const int LED1 = 23;        // GPIO23 -> 220 ohm -> LED -> GND

int vueltas = 0;

void setup() {
  pinMode(LED_PLACA, OUTPUT);
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
  Serial.println("Hola, soy el ESP32");
}

void loop() {
  digitalWrite(LED_PLACA, HIGH);   // 3,3 V en la patilla: LED encendido
  digitalWrite(LED1, LOW);
  delay(500);
  digitalWrite(LED_PLACA, LOW);    // 0 V: LED apagado
  digitalWrite(LED1, HIGH);
  delay(500);
  vueltas++;
  Serial.print("Vuelta ");
  Serial.println(vueltas);
}
