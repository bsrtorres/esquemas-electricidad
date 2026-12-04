// B6 · Pulsador táctil: el ESP32 nota el dedo sin ningún componente
// Un cable (o una moneda pegada a un cable) en GPIO13, que es la entrada táctil T4.
const int TACTIL = 13;
const int LED1 = 23;

uint32_t reposo = 0;        // valor sin tocar, medido al arrancar
bool encendido = false;
bool tocandoAntes = false;

void setup() {
  pinMode(LED1, OUTPUT);
  Serial.begin(115200);
  delay(500);
  for (int i = 0; i < 10; i++) { reposo += touchRead(TACTIL); delay(20); }
  reposo /= 10;
  Serial.print("Valor sin tocar: ");
  Serial.println(reposo);
}

void loop() {
  uint32_t valor = touchRead(TACTIL);     // al tocar, el valor BAJA
  bool tocando = valor < reposo * 7 / 10; // menos del 70 % del reposo = dedo
  if (tocando && !tocandoAntes) {         // cada toque cambia el LED (telerruptor)
    encendido = !encendido;
    digitalWrite(LED1, encendido);
  }
  tocandoAntes = tocando;

  Serial.print("touchRead: ");
  Serial.print(valor);
  Serial.println(tocando ? "  (tocando)" : "");
  delay(100);
}
