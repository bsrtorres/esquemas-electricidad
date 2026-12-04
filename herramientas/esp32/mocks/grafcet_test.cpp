// Ejecuta un programa GRAFCET del ESP32 en el PC con un modelo sencillo de la máquina
// y escribe la secuencia de etapas que aparece en el monitor serie.
#include "Arduino.h"
// Entradas: pulsador/interruptor a GND (LOW = activo). Salidas: Q1 = GPIO23, Q2 = 22...
static void in(int pin, bool activo) { sim::pin[pin] = activo ? LOW : HIGH; }
static const int I1 = 32, I2 = 33, I3 = 25, Q1 = 23, Q2 = 22, Q3 = 21, Q4 = 19, Q5 = 18;
int main() {
  for (int p : {32, 33, 25, 26, 27, 14}) sim::pin[p] = HIGH;
  setup();
  int pos = 0;                          // cilindro o puerta: 0 (dentro/cerrada) a 10
  for (int k = 0; k < 4000; k++) {
    sim::ms += 10;                      // cada ciclo son 10 ms
#if EJ == 6
    in(I1, k >= 20 && k < 25);          // M
    in(I2, pos == 0); in(I3, pos == 10);
    loop();
    if (sim::pin[Q1]) pos = std::min(10, pos + 1);
    if (sim::pin[Q2]) pos = std::max(0, pos - 1);
#elif EJ == 7
    in(I1, k >= 20 && k < 25);
    in(I2, pos == 0); in(I3, pos == 10);
    loop();
    if (sim::pin[Q1]) pos = std::min(10, pos + 1);
    if (sim::pin[Q2]) pos = std::max(0, pos - 1);
#elif EJ == 11
    in(I1, k >= 20 && k < 25);          // P
    loop();
    static int luces = -1; int l = sim::pin[Q1] | sim::pin[Q2] << 1 | sim::pin[Q3] << 2 | sim::pin[Q4] << 3 | sim::pin[Q5] << 4;
    if (l != luces) { printf("t=%5.2f s  coches[V A R]=%d%d%d  peatones[V R]=%d%d\n", sim::ms / 1000.0, sim::pin[Q1], sim::pin[Q2], sim::pin[Q3], sim::pin[Q4], sim::pin[Q5]); luces = l; }
#endif
  }
  // Resume las líneas "Etapa activa: Xn"
  std::string s = sim::serie, seq; size_t i = 0;
  while ((i = s.find("Etapa activa: X", i)) != std::string::npos) { i += 15; seq += (seq.empty() ? "X" : " -> X") + s.substr(i, s.find('\n', i) - i); }
  printf("%s\n", seq.c_str());
}
