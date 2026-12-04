// B4 · Entrada analógica: el potenciómetro regula el brillo del LED
// Potenciómetro de 10 kohm: extremos a 3V3 y GND, cursor a GPIO34 (solo entrada, ADC1).
const int POT = 34;
const int LED1 = 23;

void setup() {
  ledcAttach(LED1, 5000, 8);
  Serial.begin(115200);
}

void loop() {
  int valor = analogRead(POT);                 // 0 a 4095 (12 bits)
  int milivoltios = analogReadMilliVolts(POT); // tensión ya calibrada, en mV
  int brillo = map(valor, 0, 4095, 0, 255);    // pasa de 12 bits a 8 bits
  ledcWrite(LED1, brillo);

  Serial.print("ADC: ");
  Serial.print(valor);
  Serial.print("   Tensión: ");
  Serial.print(milivoltios);
  Serial.print(" mV   Brillo: ");
  Serial.println(brillo);
  delay(200);
}
