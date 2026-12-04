// G11 · GRAFCET del ejercicio 11 (Semáforo de peatones) en el ESP32
// GRAFCET programado con las MISMAS ecuaciones RS que en LOGO!Soft (solucionario GRAFCET).
// Programa generado por herramientas/esp32/grafcet_esp32.py: si cambias las ecuaciones,
// cámbialas allí y vuelve a generar.
// Placa: «ESP32 Dev Module». Entradas: pulsador o interruptor entre la patilla y GND.
// Salidas: LED con resistencia de 220 ohm a GND.
// El ESP32 crea la red WiFi «ESP32-PUESTO1» (clave 12345678): abre http://192.168.11.100 en el móvil.
// No necesita ninguna otra WiFi: funciona en cualquier sitio.
#include <WiFi.h>
#include <WebServer.h>

const char* RED_WIFI = "ESP32-PUESTO1";   // cambia el número de puesto
const char* CLAVE_WIFI = "12345678";

// ---- Entradas (I1, I2...) ----
const int N_I = 2;
const int PIN_I[N_I] = {32, 33};
const char* NOMBRE_I[N_I] = {"P (pulsador)", "Reset"};

// ---- Salidas (Q1, Q2...) ----
const int N_Q = 5;
const int PIN_Q[N_Q] = {23, 22, 21, 19, 18};
const char* NOMBRE_Q[N_Q] = {"Q1 Verde coches", "Q2 Ámbar coches", "Q3 Rojo coches", "Q4 Verde peatones", "Q5 Rojo peatones"};

// ---- Etapas y acciones (para la página web) ----
const int N_X = 4;
const char* ACCION_X[N_X] = {"Q1 (Verde coches) + Q5 (Rojo peat.)", "Q2 (Ámbar coches) + Q5 + Trg T1", "Q3 (Rojo coches) + Q4 (Verde peat.) + Trg T2", "Q3 (Rojo coches) + Q5 (Rojo peat.) + Trg T3"};

bool X[N_X];            // un biestable RS por etapa
bool I[N_I + 1];        // I[1] = I1 ... (I[0] no se usa)
bool Q[N_Q];
bool web[N_I + 1];      // entradas activadas desde la página web
bool M8 = true;         // marca de arranque: solo vale 1 en el primer ciclo

// ---- Temporizadores con retardo a la conexión ----
const int N_T = 3;            // T[1] ... T[N_T]
bool T[N_T + 1];
const unsigned long T1_MS = 3000;   // T1: 3 s, arranca con la etapa X1
unsigned long t1Desde = 0;
bool t1Cuenta = false;
const unsigned long T2_MS = 10000;   // T2: 10 s, arranca con la etapa X2
unsigned long t2Desde = 0;
bool t2Cuenta = false;
const unsigned long T3_MS = 2000;   // T3: 2 s, arranca con la etapa X3
unsigned long t3Desde = 0;
bool t3Cuenta = false;

WebServer servidor(80);

// Bloque RS de LOGO!: el Reset tiene prioridad sobre el Set
void rs(int etapa, bool S, bool R) {
  if (R) X[etapa] = false;
  else if (S) X[etapa] = true;
}

void leerEntradas() {
  for (int i = 0; i < N_I; i++) I[i + 1] = (digitalRead(PIN_I[i]) == LOW) || web[i + 1];
}

void temporizadores() {
  // T1: retardo a la conexión. Su entrada Trg es la etapa X1
  if (X[1]) {
    if (!t1Cuenta) { t1Desde = millis(); t1Cuenta = true; }
    T[1] = millis() - t1Desde >= T1_MS;
  } else { t1Cuenta = false; T[1] = false; }
  // T2: retardo a la conexión. Su entrada Trg es la etapa X2
  if (X[2]) {
    if (!t2Cuenta) { t2Desde = millis(); t2Cuenta = true; }
    T[2] = millis() - t2Desde >= T2_MS;
  } else { t2Cuenta = false; T[2] = false; }
  // T3: retardo a la conexión. Su entrada Trg es la etapa X3
  if (X[3]) {
    if (!t3Cuenta) { t3Desde = millis(); t3Cuenta = true; }
    T[3] = millis() - t3Desde >= T3_MS;
  } else { t3Cuenta = false; T[3] = false; }
}

void grafcet() {
  // RS1 · X0:  S = (X3 · T3) + I2 + M8   R = X1
  rs(0, (X[3] && T[3]) || I[2] || M8, X[1]);
  // RS2 · X1:  S = X0 · I1   R = X2 + I2
  rs(1, X[0] && I[1], X[2] || I[2]);
  // RS3 · X2:  S = X1 · T1   R = X3 + I2
  rs(2, X[1] && T[1], X[3] || I[2]);
  // RS4 · X3:  S = X2 · T2   R = X0 + I2
  rs(3, X[2] && T[2], X[0] || I[2]);
}

void salidas() {
  Q[0] = X[0];   // Q1 Verde coches
  Q[1] = X[1];   // Q2 Ámbar coches
  Q[2] = X[2] || X[3];   // Q3 Rojo coches
  Q[3] = X[2];   // Q4 Verde peatones
  Q[4] = X[0] || X[1] || X[3];   // Q5 Rojo peatones
  for (int q = 0; q < N_Q; q++) digitalWrite(PIN_Q[q], Q[q]);
}

// ---- Página web ----
const char PAGINA[] PROGMEM = R"html(<!doctype html><html lang=es><meta charset=utf-8>
<meta name=viewport content="width=device-width,initial-scale=1"><title>GRAFCET</title>
<style>body{font-family:sans-serif;margin:12px;background:#f6f4ef}h1{font-size:20px;margin:0 0 10px}
.c{display:flex;gap:16px;flex-wrap:wrap}.b{background:#fff;border-radius:10px;padding:10px 14px;box-shadow:0 1px 3px #0002}
.x{display:flex;align-items:center;gap:8px;margin:6px 0}.n{width:34px;height:34px;border:2px solid #111;display:grid;place-items:center;font-weight:bold}
.n.on{background:#22a55a;color:#fff}.n0{outline:2px solid #111;outline-offset:-6px}.a{font-size:14px}
label{display:block;margin:6px 0}.q{display:flex;align-items:center;gap:8px;margin:6px 0}.l{width:18px;height:18px;border-radius:50%;background:#ccc}
.l.on{background:#2196f3;box-shadow:0 0 8px #2196f3}small{color:#666}</style>
<h1>Ejercicio 11 · Semáforo de peatones</h1><div class=c><div class=b><b>Etapas</b><div id=x></div></div>
<div class=b><b>Entradas</b> <small>(simuladas)</small><div id=i></div></div><div class=b><b>Salidas</b><div id=q></div></div></div>
<script>
let d;function h(id,html){document.getElementById(id).innerHTML=html}
async function f(){d=await(await fetch('/estado')).json();
h('x',d.x.map((v,k)=>`<div class=x><div class="n ${v?'on':''} ${k?'':'n0'}">${k}</div><span class=a>${d.ax[k]}</span></div>`).join(''));
if(!document.getElementById('i').children.length)h('i',d.ni.map((n,k)=>`<label><input type=checkbox onchange="fetch('/in?n=${k+1}&v='+(this.checked?1:0))"> I${k+1} ${n}</label>`).join(''));
h('q',d.q.map((v,k)=>`<div class=q><div class="l ${v?'on':''}"></div>${d.nq[k]}</div>`).join(''))}
setInterval(f,300);f();
</script></html>)html";

String listaJSON(const char* const* textos, int n) {
  String s = "[";
  for (int k = 0; k < n; k++) { s += "\""; s += textos[k]; s += "\""; if (k < n - 1) s += ","; }
  return s + "]";
}

String listaJSON(const bool* v, int n) {
  String s = "[";
  for (int k = 0; k < n; k++) { s += v[k] ? "1" : "0"; if (k < n - 1) s += ","; }
  return s + "]";
}

void estado() {
  String j = "{\"x\":" + listaJSON(X, N_X) + ",\"q\":" + listaJSON(Q, N_Q)
           + ",\"ax\":" + listaJSON(ACCION_X, N_X) + ",\"ni\":" + listaJSON(NOMBRE_I, N_I)
           + ",\"nq\":" + listaJSON(NOMBRE_Q, N_Q) + "}";
  servidor.send(200, "application/json", j);
}

void entradaWeb() {
  int n = servidor.arg("n").toInt();
  if (n >= 1 && n <= N_I) web[n] = servidor.arg("v") == "1";
  servidor.send(200, "text/plain", "ok");
}

void setup() {
  for (int i = 0; i < N_I; i++) pinMode(PIN_I[i], INPUT_PULLUP);
  for (int q = 0; q < N_Q; q++) pinMode(PIN_Q[q], OUTPUT);
  Serial.begin(115200);
  WiFi.softAP(RED_WIFI, CLAVE_WIFI);
  WiFi.softAPConfig(IPAddress(192, 168, 11, 100), IPAddress(192, 168, 11, 100), IPAddress(255, 255, 255, 0));
  Serial.print("Abre en el móvil: http://");
  Serial.println(WiFi.softAPIP());
  servidor.on("/", []() { servidor.send_P(200, "text/html", PAGINA); });
  servidor.on("/estado", estado);
  servidor.on("/in", entradaWeb);
  servidor.begin();
}

int etapaAnterior = -1;

void loop() {
  leerEntradas();
  temporizadores();
  grafcet();
  salidas();
  M8 = false;                      // a partir del segundo ciclo M8 vale 0
  servidor.handleClient();

  int activa = -1;                 // muestra en el monitor serie cada cambio de etapa
  for (int k = N_X - 1; k >= 0; k--) if (X[k]) activa = k;
  if (activa != etapaAnterior) {
    Serial.print("Etapa activa: X");
    Serial.println(activa);
    etapaAnterior = activa;
  }
}
