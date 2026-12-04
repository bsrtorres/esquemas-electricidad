// B2 · Pulsador con resistencia de pull-up interna y contador de pulsaciones
// Pulsador entre GPIO4 y GND. Sin pulsar, la patilla lee 1 (HIGH); pulsado, lee 0 (LOW).
const int PULSADOR = 4;
const int LED1 = 23;

int pulsaciones = 0;
bool anterior = HIGH;              // lectura del ciclo anterior
unsigned long ultimoCambio = 0;    // para el antirrebote

void setup() {
  pinMode(PULSADOR, INPUT_PULLUP); // activa la resistencia interna a 3,3 V
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  bool lectura = digitalRead(PULSADOR);
  digitalWrite(LED1, lectura == LOW);          // LED encendido mientras se pulsa

  // Flanco de bajada (se acaba de pulsar) y han pasado 50 ms desde el último cambio
  if (lectura == LOW && anterior == HIGH && millis() - ultimoCambio > 50) {
    pulsaciones++;
    Serial.print("Pulsaciones: ");
    Serial.println(pulsaciones);
  }
  if (lectura != anterior) ultimoCambio = millis();
  anterior = lectura;
}
