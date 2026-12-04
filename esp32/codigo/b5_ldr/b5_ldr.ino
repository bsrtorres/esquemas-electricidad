// B5 · Luz automática con LDR y histéresis (la versión programada de PB4 y PB16)
// Divisor: 3V3 -> LDR -> GPIO35 -> 10 kohm -> GND. Con luz, la tensión en GPIO35 sube.
const int LDR = 35;
const int LUZ = 23;              // LED (o la puerta del 2N7000 de PB18 para mover un relé)

const int ENCENDER = 1200;       // por debajo de este valor es de noche: enciende
const int APAGAR   = 1600;       // por encima de este valor es de día: apaga
bool encendida = false;

void setup() {
  pinMode(LUZ, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  int luz = analogRead(LDR);       // 0 (oscuro) a 4095 (mucha luz)
  if (!encendida && luz < ENCENDER) encendida = true;
  if (encendida && luz > APAGAR)    encendida = false;
  digitalWrite(LUZ, encendida);

  Serial.print("LDR: ");
  Serial.print(luz);
  Serial.println(encendida ? "   -> luz ENCENDIDA" : "   -> luz apagada");
  delay(300);
}
