// B3 · PWM: el LED se enciende y se apaga poco a poco
// Núcleo ESP32 3.x: ledcAttach(patilla, frecuencia, resolución) y ledcWrite(patilla, valor).
const int LED1 = 23;
const int FRECUENCIA = 5000;   // 5 kHz: el ojo no ve el parpadeo
const int RESOLUCION = 8;      // 8 bits: valores de 0 a 255

void setup() {
  ledcAttach(LED1, FRECUENCIA, RESOLUCION);
  Serial.begin(115200);
}

void loop() {
  for (int brillo = 0; brillo <= 255; brillo++) {   // sube
    ledcWrite(LED1, brillo);
    delay(8);
  }
  Serial.println("Brillo máximo (ciclo de trabajo 100 %)");
  for (int brillo = 255; brillo >= 0; brillo--) {   // baja
    ledcWrite(LED1, brillo);
    delay(8);
  }
  Serial.println("Apagado (ciclo de trabajo 0 %)");
  delay(300);
}
