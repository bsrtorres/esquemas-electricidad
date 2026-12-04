# Genera los programas GRAFCET para el ESP32 (esp32/codigo/g*/g*.ino) a partir de las
# ecuaciones RS del solucionario (herramientas/solucionario-grafcet/datos.py).
# Cada programa hace lo mismo que los bloques RS del LOGO!: un biestable por etapa con
# prioridad al Reset, M8 en el primer ciclo y temporizadores con retardo a la conexión.
# Además crea una red WiFi propia con una página que muestra la etapa activa y permite
# simular las entradas desde el móvil.
import pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ / "herramientas" / "solucionario-grafcet"))
from datos import EJERCICIOS

PIN_I = [32, 33, 25, 26, 27, 14]   # entradas I1, I2... (pulsador o interruptor a GND)
PIN_Q = [23, 22, 21, 19, 18]       # salidas Q1, Q2... (LED con 220 ohm a GND)

PROGRAMAS = {
    6: {"carpeta": "g6_prensa", "nombre": "Prensa neumática",
        "I": ["M (marcha)", "a0 (dentro)", "a1 (fuera)", "Reset"],
        "Q": [("Q1 A+ sale", "X[1]"), ("Q2 A- vuelve", "X[2]")],
        "T": []},
    7: {"carpeta": "g7_puerta_garaje", "nombre": "Puerta de garaje",
        "I": ["M (mando)", "Fc_C (cerrada)", "Fc_A (abierta)", "Reset"],
        "Q": [("Q1 Abrir", "X[1]"), ("Q2 Cerrar", "X[3]")],
        "T": [(1, 2, 5000)]},
    11: {"carpeta": "g11_semaforo", "nombre": "Semáforo de peatones",
         "I": ["P (pulsador)", "Reset"],
         "Q": [("Q1 Verde coches", "X[0]"), ("Q2 Ámbar coches", "X[1]"), ("Q3 Rojo coches", "X[2] || X[3]"),
               ("Q4 Verde peatones", "X[2]"), ("Q5 Rojo peatones", "X[0] || X[1] || X[3]")],
         "T": [(1, 1, 3000), (2, 2, 10000), (3, 3, 2000)]},
}

def c_expr(e):
    e = e.replace("·", "&&").replace("+", "||")
    e = re.sub(r"/\s*", "!", e)
    e = re.sub(r"\bX(\d+)\b", r"X[\1]", e)
    e = re.sub(r"\bI(\d+)\b", r"I[\1]", e)
    e = re.sub(r"\bT(\d+)\b", r"T[\1]", e)
    return re.sub(r"\s+", " ", e).strip()

def ascii_txt(s):
    return s.replace("−", "-").replace("→", "->")

PLANTILLA = r'''// __TITULO__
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
const int N_I = __N_I__;
const int PIN_I[N_I] = {__PIN_I__};
const char* NOMBRE_I[N_I] = {__NOMBRE_I__};

// ---- Salidas (Q1, Q2...) ----
const int N_Q = __N_Q__;
const int PIN_Q[N_Q] = {__PIN_Q__};
const char* NOMBRE_Q[N_Q] = {__NOMBRE_Q__};

// ---- Etapas y acciones (para la página web) ----
const int N_X = __N_X__;
const char* ACCION_X[N_X] = {__ACCION_X__};

bool X[N_X];            // un biestable RS por etapa
bool I[N_I + 1];        // I[1] = I1 ... (I[0] no se usa)
bool Q[N_Q];
bool web[N_I + 1];      // entradas activadas desde la página web
bool M8 = true;         // marca de arranque: solo vale 1 en el primer ciclo

// ---- Temporizadores con retardo a la conexión ----
const int N_T = __N_T__;            // T[1] ... T[N_T]
bool T[N_T + 1];
__TIMERS__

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
__TIMER_CODE__
}

void grafcet() {
__RS__
}

void salidas() {
__Q__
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
<h1>__TITULO_WEB__</h1><div class=c><div class=b><b>Etapas</b><div id=x></div></div>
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
'''

def genera(n):
    p = PROGRAMAS[n]
    ex = next(e for e in EJERCICIOS if e["n"] == n)
    rs = []
    for k, (x, s, r, q) in enumerate(ex["rs"]):
        rs.append(f"  // RS{k + 1} · {x}:  S = {s}   R = {r}")
        rs.append(f"  rs({x[1:]}, {c_expr(s)}, {c_expr(r)});")
    timers, tcode = [], []
    for t, etapa, ms in p["T"]:
        timers.append(f"const unsigned long T{t}_MS = {ms};   // T{t}: {ms / 1000:g} s, arranca con la etapa X{etapa}\n"
                      f"unsigned long t{t}Desde = 0;\nbool t{t}Cuenta = false;")
        tcode.append(f"  // T{t}: retardo a la conexión. Su entrada Trg es la etapa X{etapa}\n"
                     f"  if (X[{etapa}]) {{\n"
                     f"    if (!t{t}Cuenta) {{ t{t}Desde = millis(); t{t}Cuenta = true; }}\n"
                     f"    T[{t}] = millis() - t{t}Desde >= T{t}_MS;\n"
                     f"  }} else {{ t{t}Cuenta = false; T[{t}] = false; }}")
    titulo = f"G{n} · GRAFCET del ejercicio {n} ({p['nombre']}) en el ESP32"
    acc = [ascii_txt(q) for *_, q in ex["rs"]]
    sub = {
        "__TITULO__": titulo, "__TITULO_WEB__": f"Ejercicio {n} · {p['nombre']}",
        "__N_I__": str(len(p["I"])), "__PIN_I__": ", ".join(map(str, PIN_I[:len(p["I"])])),
        "__NOMBRE_I__": ", ".join(f'"{s}"' for s in p["I"]),
        "__N_Q__": str(len(p["Q"])), "__PIN_Q__": ", ".join(map(str, PIN_Q[:len(p["Q"])])),
        "__NOMBRE_Q__": ", ".join(f'"{s}"' for s, _ in p["Q"]),
        "__N_X__": str(len(ex["rs"])), "__ACCION_X__": ", ".join(f'"{a}"' for a in acc),
        "__N_T__": str(len(p["T"])), "__TIMERS__": "\n".join(timers) or "// (este GRAFCET no tiene temporizadores)",
        "__TIMER_CODE__": "\n".join(tcode) or "  // (sin temporizadores)",
        "__RS__": "\n".join(rs),
        "__Q__": "\n".join(f"  Q[{k}] = {e};   // {s}" for k, (s, e) in enumerate(p["Q"])),
    }
    out = PLANTILLA
    for k, v in sub.items(): out = out.replace(k, v)
    d = RAIZ / "esp32" / "codigo" / p["carpeta"]; d.mkdir(parents=True, exist_ok=True)
    (d / f"{p['carpeta']}.ino").write_text(out)
    return d / f"{p['carpeta']}.ino"

if __name__ == "__main__":
    for n in PROGRAMAS: print("Generado", genera(n).relative_to(RAIZ))
