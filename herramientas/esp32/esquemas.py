# Esquemas (SVG) del apartado ESP32: montaje de cada práctica, esquema de red y patillaje.
# La placa es la ESP32 DevKit V1 de 30 patillas, con el USB abajo.
from html import escape as E

W = 1080
IZQ = ["EN", "VP·36", "VN·39", "34", "35", "32", "33", "25", "26", "27", "14", "12", "13", "GND", "VIN"]
DER = ["23", "22", "TX·1", "RX·3", "21", "19", "18", "5", "TX2·17", "RX2·16", "4", "2", "15", "GND", "3V3"]
Y0, PASO = 170, 30
BX1, BX2 = 450, 630          # bordes de la placa
GND_X, V33_X, ETQ_X = 900, 930, 945   # coordenadas del lado derecho (el izquierdo es simétrico)
FONDO = Y0 + 14 * PASO + 52  # parte de abajo de la placa
RUTA = FONDO + 58            # cable de 3V3 que pasa por debajo de la placa

COLOR_LED = {"rojo": "#e03131", "verde": "#2f9e44", "ambar": "#f08c00", "azul": "#1c7ed6"}

def fila(pin):
    if pin in DER: return "D", DER.index(pin)
    return "I", IZQ.index(pin)

def yy(i): return Y0 + i * PASO

class Lienzo:
    def __init__(s, lado="D"): s.o = []; s.lado = lado
    def X(s, x): return x if s.lado == "D" else W - x
    def a(s, anchor):
        if s.lado == "D" or anchor == "middle": return anchor
        return {"start": "end", "end": "start"}[anchor]
    def linea(s, x1, y1, x2, y2, c="#1d1d1f", w=2, extra=""):
        s.o.append(f'<line x1="{s.X(x1)}" y1="{y1}" x2="{s.X(x2)}" y2="{y2}" stroke="{c}" stroke-width="{w}" {extra}/>')
    def poli(s, pts, c="#1d1d1f", w=2, fill="none"):
        p = " ".join(f"{s.X(x)},{y}" for x, y in pts)
        s.o.append(f'<polyline points="{p}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>')
    def poligono(s, pts, fill, c="#1d1d1f"):
        p = " ".join(f"{s.X(x)},{y}" for x, y in pts)
        s.o.append(f'<polygon points="{p}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')
    def rect(s, x1, y1, x2, y2, fill="#fff", c="#1d1d1f", r=0, w=2):
        xa, xb = sorted((s.X(x1), s.X(x2)))
        s.o.append(f'<rect x="{xa}" y="{y1}" width="{xb - xa}" height="{y2 - y1}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{w}"/>')
    def circ(s, x, y, r, fill="#1d1d1f", c="none"):
        s.o.append(f'<circle cx="{s.X(x)}" cy="{y}" r="{r}" fill="{fill}" stroke="{c}" stroke-width="1.5"/>')
    def txt(s, x, y, t, size=12, anchor="start", bold=False, c="#1d1d1f", it=False):
        s.o.append(f'<text x="{s.X(x)}" y="{y}" font-size="{size}" text-anchor="{s.a(anchor)}" fill="{c}"'
                   f'{" font-weight=\"bold\"" if bold else ""}{" font-style=\"italic\"" if it else ""}>{E(t)}</text>')

def resistencia_h(L, x1, x2, y, valor):
    L.rect(x1, y - 6, x2, y + 6, "#f8f0e3")
    L.txt((x1 + x2) / 2, y - 10, valor, 12, "middle", c="#5d5d63")

def resistencia_v(L, x, y1, y2):
    L.rect(x - 6, y1, x + 6, y2, "#f8f0e3")

# ---------- componentes (coordenadas del lado derecho) ----------
def c_led(L, y, color):
    L.linea(BX2, y, 670, y); resistencia_h(L, 670, 720, y, "220 Ω"); L.linea(720, y, 760, y)
    L.poligono([(760, y - 9), (760, y + 9), (778, y)], COLOR_LED.get(color, color))
    L.linea(778, y - 9, 778, y + 9)
    for d in (0, 7):
        L.linea(770 + d, y - 12, 776 + d, y - 18, w=1.3)
    L.linea(778, y, GND_X, y)
    return {"gnd": [y]}

def c_puls(L, y, _):
    L.linea(BX2, y, 760, y); L.circ(760, y, 2.8); L.circ(800, y, 2.8)
    L.linea(754, y - 10, 806, y - 10); L.linea(780, y - 10, 780, y - 19); L.linea(773, y - 19, 787, y - 19)
    L.linea(800, y, GND_X, y)
    return {"gnd": [y]}

def c_inter(L, y, _):
    L.linea(BX2, y, 760, y); L.circ(760, y, 2.8); L.circ(800, y, 2.8)
    L.linea(760, y, 796, y - 13)
    L.linea(800, y, GND_X, y)
    return {"gnd": [y]}

def c_tactil(L, y, _):
    L.linea(BX2, y, 722, y); L.circ(736, y, 13, "#e3b23c", "#8a6d1c"); L.txt(756, y + 4, "toca aquí", 13, c="#5d5d63", it=True)
    return {}

def c_placa(L, y, _):
    L.circ(645, y, 6, "#4dabf7", "#1c7ed6"); L.txt(658, y + 4, "LED de la placa (ya montado)", 13, c="#5d5d63", it=True)
    return {}

def c_rele(L, y, _):
    L.linea(BX2, y, 690, y); L.rect(690, y - 17, 860, y + 17, "#fff4e6", r=6)
    L.txt(775, y - 3, "Etapa de relé de PB18", 13, "middle", True)
    L.txt(775, y + 11, "220 Ω · 2N7000 · relé 12 V", 11, "middle", c="#5d5d63")
    L.linea(860, y, GND_X, y)
    return {"gnd": [y]}

def c_pot(L, y, _):
    L.linea(BX2, y, 706, y); L.poligono([(706, y - 5), (706, y + 5), (713, y)], "#1d1d1f")
    resistencia_v(L, 720, y - 22, y + 22); L.txt(733, y + 4, "10 kΩ", 12, c="#5d5d63")
    L.poli([(720, y - 22), (720, y - 34), (V33_X, y - 34)]); L.poli([(720, y + 22), (720, y + 34), (GND_X, y + 34)])
    return {"gnd": [y + 34], "v33": [y - 34]}

def c_ldr(L, y, _):
    L.linea(BX2, y, 690, y); L.circ(690, y, 3.5)
    L.linea(690, y, 690, y - 8); resistencia_v(L, 690, y - 30, y - 8)
    L.linea(704, y - 30, 698, y - 24, w=1.3); L.linea(712, y - 24, 706, y - 18, w=1.3)
    L.txt(716, y - 14, "LDR", 12, bold=True)
    L.linea(690, y, 690, y + 8); resistencia_v(L, 690, y + 8, y + 30); L.txt(702, y + 23, "10 kΩ", 12, c="#5d5d63")
    L.poli([(690, y - 30), (690, y - 38), (V33_X, y - 38)]); L.poli([(690, y + 30), (690, y + 38), (GND_X, y + 38)])
    return {"gnd": [y + 38], "v33": [y - 38]}

def c_dht(L, y, _):
    L.linea(BX2, y, 720, y); L.txt(676, y - 5, "DATA", 11, "middle", c="#5d5d63")
    L.rect(720, y - 26, 800, y + 26, "#e7f5ff", r=5); L.txt(760, y + 4, "DHT22", 14, "middle", True)
    L.linea(800, y - 16, V33_X, y - 16); L.txt(806, y - 20, "VCC", 11, c="#5d5d63")
    L.linea(800, y + 16, GND_X, y + 16); L.txt(806, y + 12, "GND", 11, c="#5d5d63")
    return {"gnd": [y + 16], "v33": [y - 16]}

COMP = {"led": c_led, "puls": c_puls, "inter": c_inter, "tactil": c_tactil, "placa": c_placa,
        "rele": c_rele, "pot": c_pot, "ldr": c_ldr, "dht": c_dht}

# ---------- placa ----------
def placa(L, usados, colores=None):
    L.lado = "D"
    L.rect(BX1, 40, BX2, FONDO, "#1f3354", "#0e1f3a", 10)
    L.rect(470, 50, 610, 150, "#c9ced6", "#8a94a6", 4)
    L.poli([(482, 62), (482, 74), (496, 74), (496, 62), (510, 62), (510, 74), (524, 74), (524, 62), (538, 62)], "#8a94a6", 2)
    L.txt(540, 110, "ESP32", 16, "middle", True, "#3b4252"); L.txt(540, 128, "WROOM-32", 11, "middle", c="#3b4252")
    L.rect(515, FONDO, 565, FONDO + 20, "#adb5bd", "#6c757d", 3); L.txt(540, FONDO + 34, "USB", 10, "middle", c="#5d5d63")
    L.rect(470, FONDO - 26, 492, FONDO - 12, "#dee2e6", "#6c757d", 2); L.txt(481, FONDO - 30, "EN", 8, "middle", c="#ced4da")
    L.rect(588, FONDO - 26, 610, FONDO - 12, "#dee2e6", "#6c757d", 2); L.txt(599, FONDO - 30, "BOOT", 8, "middle", c="#ced4da")
    for lado, lista in (("I", IZQ), ("D", DER)):
        for i, p in enumerate(lista):
            y = yy(i); x = BX1 if lado == "I" else BX2
            nombre = p if not p.isdigit() else f"D{p}"
            if p in ("GND", "3V3", "VIN", "EN"): nombre = p
            usado = (lado, p) in usados
            color = (colores or {}).get(p, "#e3b23c" if usado else "#8a94a6")
            L.o.append(f'<circle cx="{x}" cy="{y}" r="5" fill="{color}" stroke="#0e1f3a" stroke-width="1.5"/>')
            tx = x - 10 if lado == "D" else x + 10
            L.o.append(f'<text x="{tx}" y="{y + 5}" font-size="13" text-anchor="{"end" if lado == "D" else "start"}" '
                       f'fill="{"#ffc83d" if usado else "#dbe4f0"}"{" font-weight=\"bold\"" if usado else ""}>{E(nombre)}</text>')

def svg(cuerpo, alto, titulo, margen=70):
    return (f'<svg class="esq" viewBox="{-margen} 0 {W + 2 * margen} {alto}" role="img" aria-label="{E(titulo)}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Calibri, Segoe UI, Arial, sans-serif">{cuerpo}</svg>')

def montaje(elementos, titulo):
    """elementos: [(patilla, tipo, etiqueta, color)]"""
    L = Lienzo()
    usados = {(fila(p)[0], p) for p, *_ in elementos}
    rieles = {"D": {"gnd": [], "v33": []}, "I": {"gnd": [], "v33": []}}
    comp = Lienzo()
    for p, tipo, etq, color in elementos:
        lado, i = fila(p); y = yy(i); comp.lado = lado
        r = COMP[tipo](comp, y, color)
        for k, v in r.items(): rieles[lado][k] += v
        if tipo != "placa":
            comp.txt(ETQ_X, y + 5, etq, 15, bold=True)
    # rieles de GND y 3V3 de cada lado
    for lado in ("D", "I"):
        comp.lado = lado
        g, v = rieles[lado]["gnd"], rieles[lado]["v33"]
        if g:
            yg = yy(13)
            comp.linea(GND_X, min(g), GND_X, yg, "#1d1d1f", 2.5)
            comp.linea(BX2, yg, GND_X, yg, "#1d1d1f", 2.5)
            for y in g: comp.circ(GND_X, y, 3.5)
            comp.circ(GND_X, yg, 3.5)
            comp.txt(GND_X, min(g) - 10, "GND", 13, "middle", True)
            usados.add((lado, "GND"))
        if v:
            if lado == "D":
                comp.linea(V33_X, min(v), V33_X, yy(14), "#c92a2a", 2.5); comp.linea(BX2, yy(14), V33_X, yy(14), "#c92a2a", 2.5)
                comp.circ(V33_X, yy(14), 3.5, "#c92a2a")
            else:
                comp.linea(V33_X, min(v), V33_X, RUTA, "#c92a2a", 2.5)
                comp.lado = "D"
                comp.poli([(BX2, yy(14)), (V33_X, yy(14)), (V33_X, RUTA)], "#c92a2a", 2.5)
                comp.linea(V33_X, RUTA, W - V33_X, RUTA, "#c92a2a", 2.5)
                comp.circ(V33_X, yy(14), 3.5, "#c92a2a")
                comp.lado = lado
            for y in v: comp.circ(V33_X, y, 3.5, "#c92a2a")
            comp.txt(V33_X, min(v) - 10, "3V3", 13, "middle", True, "#c92a2a")
            usados.add(("D", "3V3"))
    placa(L, usados)
    alto = RUTA + 20 if rieles["I"]["v33"] else FONDO + 50
    return svg("".join(L.o + comp.o), alto, titulo)

# ---------- esquema de red ----------
ICONO = {
  "esp32": '<rect x="-16" y="-12" width="32" height="24" rx="3" fill="#1f3354"/><rect x="-10" y="-8" width="20" height="10" fill="#c9ced6"/>',
  "movil": '<rect x="-10" y="-17" width="20" height="34" rx="4" fill="#495057"/><rect x="-7" y="-12" width="14" height="22" fill="#a5d8ff"/>',
  "router": '<rect x="-18" y="-2" width="36" height="14" rx="3" fill="#495057"/><path d="M-9 -6a13 13 0 0 1 18 0M-14 -11a20 20 0 0 1 28 0" stroke="#495057" stroke-width="2.5" fill="none"/>',
  "shelly": '<rect x="-14" y="-14" width="28" height="28" rx="5" fill="#1971c2"/><text y="5" font-size="13" text-anchor="middle" fill="#fff" font-weight="bold">S</text>',
  "ha": '<path d="M-17 2 0 -15 17 2v14h-34z" fill="#18bcf2"/><circle cy="3" r="4" fill="#fff"/>',
  "broker": '<circle r="15" fill="#660066"/><text y="5" font-size="11" text-anchor="middle" fill="#fff" font-weight="bold">MQTT</text>',
  "pc": '<rect x="-18" y="-14" width="36" height="22" rx="2" fill="#495057"/><rect x="-15" y="-11" width="30" height="16" fill="#d0ebff"/><rect x="-8" y="10" width="16" height="4" fill="#495057"/>',
  "pulsador": '<circle r="13" fill="#e03131" stroke="#862e2e" stroke-width="2"/>',
}

def red(nodos, flechas, titulo):
    """nodos: [(icono, título, subtítulo)]; flechas: [(texto ida →, texto vuelta ←)] entre nodos seguidos"""
    n = len(nodos); ancho = 200 if n <= 3 else 160; hueco = (W - 40 - n * ancho) / max(1, n - 1)
    o = []; xs = []
    for k, (ic, t, sub) in enumerate(nodos):
        x = 20 + k * (ancho + hueco); xs.append(x)
        o.append(f'<rect x="{x}" y="22" width="{ancho}" height="110" rx="12" fill="#fff" stroke="#ced4da" stroke-width="2"/>')
        o.append(f'<g transform="translate({x + ancho / 2} 52)">{ICONO[ic]}</g>')
        o.append(f'<text x="{x + ancho / 2}" y="94" font-size="16" font-weight="bold" text-anchor="middle">{E(t)}</text>')
        o.append(f'<text x="{x + ancho / 2}" y="114" font-size="13" text-anchor="middle" fill="#5d5d63">{E(sub)}</text>')
    for k, (ida, vuelta) in enumerate(flechas):
        x1 = xs[k] + ancho + 6; x2 = xs[k + 1] - 6; xm = (x1 + x2) / 2
        o.append(f'<line x1="{x1}" y1="62" x2="{x2 - 8}" y2="62" stroke="#c2255c" stroke-width="2.5"/><polygon points="{x2},62 {x2 - 10},57 {x2 - 10},67" fill="#c2255c"/>')
        for j, t in enumerate(reversed(ida.split("\n"))):
            o.append(f'<text x="{xm}" y="{54 - 15 * j}" font-size="13" text-anchor="middle" fill="#c2255c" font-weight="bold">{E(t)}</text>')
        if vuelta:
            o.append(f'<line x1="{x1 + 8}" y1="88" x2="{x2}" y2="88" stroke="#1c7ed6" stroke-width="2.5"/><polygon points="{x1},88 {x1 + 10},83 {x1 + 10},93" fill="#1c7ed6"/>')
            for j, t in enumerate(vuelta.split("\n")):
                o.append(f'<text x="{xm}" y="{106 + 15 * j}" font-size="13" text-anchor="middle" fill="#1c7ed6" font-weight="bold">{E(t)}</text>')
    return svg("".join(o), 150, titulo, 10)

# ---------- patillaje (portada) ----------
CATEG = [
  ("#40c057", "Libre: entrada o salida", ["4", "13", "14", "16", "17", "18", "19", "21", "22", "23", "25", "26", "27", "32", "33", "TX2·17", "RX2·16"]),
  ("#339af0", "Solo entrada (sin pull-up)", ["34", "35", "VP·36", "VN·39"]),
  ("#fab005", "Arranque: usar con cuidado", ["2", "5", "12", "15"]),
  ("#adb5bd", "USB / monitor serie", ["TX·1", "RX·3"]),
  ("#fa5252", "Alimentación", ["3V3", "VIN"]),
  ("#212529", "Masa", ["GND"]),
  ("#f783ac", "Reinicio", ["EN"]),
]

def patillaje():
    L = Lienzo(); col = {}
    for c, _, ps in CATEG:
        for p in ps: col[p] = c
    placa(L, set(), col)
    for lado, lista in (("I", IZQ), ("D", DER)):
        L.lado = lado
        for i, p in enumerate(lista):
            y = yy(i); c = col.get(p, "#adb5bd")
            L.linea(BX2 + 6, y, 700, y, c, 3)
            extra = {"2": "LED de la placa", "4": "pulsador (prácticas)", "23": "LED / relé (prácticas)", "34": "potenciómetro",
                     "35": "LDR", "13": "sensor táctil (B6)", "27": "DHT22", "VIN": "5 V del USB", "3V3": "salida 3,3 V",
                     "12": "debe estar a 0 al arrancar", "15": "", "TX·1": "", "RX·3": ""}.get(p, "")
            ADC = {"32", "33", "34", "35", "VP·36", "VN·39"}
            notas = []
            if p in ADC: notas.append("ADC1")
            if p in {"4", "13", "14", "12", "15", "25", "26", "27", "2"}: notas.append("ADC2")
            if p in {"4", "13", "14", "12", "15", "27", "32", "33", "2"}: notas.append("táctil")
            if p in {"25", "26"}: notas.append("DAC")
            if extra: notas.append(extra)
            L.txt(708, y + 5, " · ".join(notas), 13, c="#495057")
    L.lado = "D"
    ley = []
    for k, (c, t, _) in enumerate(CATEG):
        x = 30 + (k % 4) * 260; y = FONDO + 70 + (k // 4) * 26
        ley.append(f'<rect x="{x}" y="{y - 11}" width="16" height="16" rx="3" fill="{c}"/><text x="{x + 24}" y="{y + 2}" font-size="15">{E(t)}</text>')
    nota = (f'<text x="{W / 2}" y="{FONDO + 140}" font-size="14" text-anchor="middle" fill="#5d5d63">'
            "Las patillas GPIO 6 a 11 (memoria flash) no salen en esta placa. Las del ADC2 no miden mientras la WiFi está activa.</text>")
    return svg("".join(L.o) + "".join(ley) + nota, FONDO + 155, "Patillas de la placa ESP32 DevKit V1")

# ---------- esquemas de cada práctica ----------
AP = ("movil", "Móvil", "red ESP32-PUESTO1")
PORTAL = [("movil", "Móvil", "elige la WiFi"), ("esp32", "ESP32 (ESPHome)", "punto de acceso 192.168.11.100"), ("router", "WiFi del aula", "web en puesto1.local")]
PORTAL_F = [("red y clave (portal)", "lista de redes"), ("se conecta", "IP del router")]
ESQ = {
  "b1": [("2", "placa", "", ""), ("23", "led", "LED1", "rojo")],
  "b2": [("4", "puls", "Pulsador", ""), ("23", "led", "LED1", "rojo")],
  "b3": [("23", "led", "LED1 (PWM)", "rojo")],
  "b4": [("34", "pot", "Potenciómetro", ""), ("23", "led", "LED1", "rojo")],
  "b5": [("35", "ldr", "Sensor de luz", ""), ("23", "led", "Luz", "ambar")],
  "b6": [("13", "tactil", "Cable o moneda (T4)", ""), ("23", "led", "LED1", "rojo")],
  "e1": [("4", "puls", "Pulsador", ""), ("23", "led", "LED 1", "rojo")],
  "e2": [("27", "dht", "Temperatura y humedad", ""), ("23", "led", "LED aviso", "rojo")],
  "e3": [("4", "puls", "Pulsador escalera", ""), ("23", "rele", "Luz escalera", "")],
  "e4": [("27", "dht", "Temperatura y humedad", ""), ("4", "puls", "Pulsador", ""), ("23", "rele", "Relé", "")],
  "g6": [("32", "puls", "I1 · M", ""), ("33", "inter", "I2 · a0", ""), ("25", "inter", "I3 · a1", ""), ("26", "puls", "I4 · Reset", ""),
         ("23", "led", "Q1 · A+ sale", "rojo"), ("22", "led", "Q2 · A− vuelve", "verde")],
  "g7": [("32", "puls", "I1 · M", ""), ("33", "inter", "I2 · Fc_C", ""), ("25", "inter", "I3 · Fc_A", ""), ("26", "puls", "I4 · Reset", ""),
         ("23", "led", "Q1 · Abrir", "verde"), ("22", "led", "Q2 · Cerrar", "rojo")],
  "g11": [("32", "puls", "I1 · P", ""), ("33", "puls", "I2 · Reset", ""),
          ("23", "led", "Q1 · Verde coches", "verde"), ("22", "led", "Q2 · Ámbar coches", "ambar"), ("21", "led", "Q3 · Rojo coches", "rojo"),
          ("19", "led", "Q4 · Verde peatones", "verde"), ("18", "led", "Q5 · Rojo peatones", "rojo")],
  "i1": [("2", "placa", "", ""), ("4", "puls", "Pulsador", ""), ("23", "led", "Estado del Shelly", "azul")],
  "i2": [("2", "placa", "", ""), ("22", "led", "Campana parada", "verde"), ("23", "led", "Campana en marcha", "rojo")],
  "i3": [("2", "placa", "", ""), ("34", "pot", "Potenciómetro", ""), ("23", "led", "LED1 (órdenes)", "rojo")],
}
RED = {
  "e1": (PORTAL, PORTAL_F),
  "e2": (PORTAL, PORTAL_F),
  "e3": ([("movil", "Móvil", "elige la WiFi"), ("esp32", "ESP32 (ESPHome)", "punto de acceso 192.168.11.100"), ("router", "WiFi del aula", "web en puesto1.local")],
         [("red y clave (portal)", "lista de redes"), ("se conecta", "IP del router")]),
  "e4": ([("esp32", "ESP32 del puesto", "ESPHome · api"), ("router", "WiFi del aula", "router"), ("ha", "Home Assistant", "servidor del aula"), ("shelly", "Shelly 1PM", "campana")],
         [("temperatura", "encender\nrelé"), ("", ""), ("encender\ncampana", "consumo")]),
  "g6": ([AP, ("esp32", "ESP32 (GRAFCET)", "192.168.11.100")], [("entradas simuladas", "etapa activa y salidas")]),
  "g7": ([AP, ("esp32", "ESP32 (GRAFCET)", "192.168.11.100")], [("entradas simuladas", "etapa activa y salidas")]),
  "g11": ([AP, ("esp32", "ESP32 (GRAFCET)", "192.168.11.100")], [("entradas simuladas", "etapa activa y salidas")]),
  "i1": ([("pulsador", "Pulsador", "GPIO4"), ("esp32", "ESP32", "WiFi elegida en el portal"), ("router", "Router", "misma red"), ("shelly", "Shelly", "IP escrita en el portal")],
         [("pulsación", ""), ("", ""), ("GET /rpc/\nSwitch.Toggle?id=0", '{"was_on":false}')]),
  "i2": ([("esp32", "ESP32", "cada 2 s"), ("router", "Router", "misma red"), ("shelly", "Shelly 1PM", "campana")],
         [("", ""), ("GET /rpc/Switch.GetStatus?id=0", '"apower": 123.4 W')]),
  "i3": ([("esp32", "ESP32", "puesto1"), ("broker", "Bróker", "Mosquitto · 1883"), ("pc", "Ordenador", "mosquitto_sub / Node-RED")],
         [("publica\naula/puesto1/pot", "aula/puesto1/led\nON / OFF"), ("aula/puesto1/pot", "publica\naula/puesto1/led")]),
}

def esquemas_practica(pid, titulo):
    partes = [montaje(ESQ[pid], f"Esquema de montaje: {titulo}")]
    if pid in RED:
        nodos, flechas = RED[pid]
        partes.append(red(nodos, flechas, f"Esquema de red: {titulo}"))
    return partes

# ---------- Pantalla Waveshare ESP32-S3-Touch-LCD-4.3B ----------
def maqueta_panel():
    """Dibujo aproximado de la pantalla de P1 (800 x 480) con sus 4 botones."""
    o = ['<defs><linearGradient id="fp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0E1726"/><stop offset="1" stop-color="#1A2C4A"/></linearGradient>'
         '<linearGradient id="bo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1E2A3D"/><stop offset="1" stop-color="#162131"/></linearGradient>'
         '<linearGradient id="bn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB020"/><stop offset="1" stop-color="#F08C00"/></linearGradient></defs>']
    X0, Y0 = 140, 20
    o.append(f'<rect x="{X0 - 22}" y="{Y0 - 18}" width="844" height="516" rx="22" fill="#20242c" stroke="#0b0d11" stroke-width="3"/>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="800" height="480" fill="url(#fp)"/>')
    o.append(f'<rect x="{X0}" y="{Y0}" width="800" height="64" fill="#0A1220" opacity=".85"/>')
    o.append(f'<text x="{X0 + 24}" y="{Y0 + 41}" font-size="24" font-weight="bold" fill="#FFC83D">⚡ Taller de Electricidad</text>')
    o.append(f'<text x="{X0 + 470}" y="{Y0 + 39}" font-size="16" text-anchor="middle" fill="#9FB3CF">WiFi 192.168.1.57</text>')
    o.append(f'<text x="{X0 + 776}" y="{Y0 + 43}" font-size="28" text-anchor="end" fill="#E8EEF7">17:20</text>')
    botones = [("⚡", "Luz", True), ("⟳", "Campana", False), ("⏻", "Tomas", False), ("🔔", "Alarma", False)]
    for k, (ic, t, on) in enumerate(botones):
        bx = X0 + 20 + (k % 2) * 390; by = Y0 + 84 + (k // 2) * 198
        o.append(f'<rect x="{bx}" y="{by}" width="370" height="178" rx="22" fill="url(#{"bn" if on else "bo"})" stroke="{"#FFD166" if on else "#2F4260"}" stroke-width="2"/>')
        c = "#1D1D1F" if on else "#E8EEF7"
        o.append(f'<text x="{bx + 185}" y="{by + 88}" font-size="52" text-anchor="middle" fill="{c}">{E(ic)}</text>')
        o.append(f'<text x="{bx + 185}" y="{by + 140}" font-size="28" text-anchor="middle" fill="{c}" font-weight="bold">{E(t)}</text>')
    o.append(f'<text x="{X0 + 400}" y="{Y0 + 500 + 16}" font-size="13" text-anchor="middle" fill="#5d5d63">Pulsado (naranja) = encendido. El botón Luz está encendido en el dibujo.</text>')
    return svg("".join(o), 545, "Así se ve la pantalla del panel con sus 4 botones", 10)

def cableado_panel():
    """Salidas aisladas DO0 y DO1 (drenador abierto) moviendo dos relés de 24 V."""
    o = []
    def caja(x, y, w, h, fill, stroke="#1d1d1f", r=10):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    def t(x, y, s, size=14, anchor="start", bold=False, c="#1d1d1f"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{c}"{" font-weight=\"bold\"" if bold else ""}>{E(s)}</text>')
    def l(x1, y1, x2, y2, c="#1d1d1f", w=2.5):
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}"/>')
    # panel
    caja(20, 40, 300, 300, "#20242c", "#0b0d11", 16)
    caja(40, 60, 260, 150, "#1A2C4A", "#0b0d11", 4)
    t(170, 145, "ESP32-S3 4.3B", 18, "middle", True, "#FFC83D")
    t(170, 170, "pantalla 800 × 480", 13, "middle", c="#9FB3CF")
    bornas = [("DO0", 240), ("DO1", 270), ("GND", 300)]
    for nombre, y in bornas:
        caja(300, y - 11, 34, 22, "#2b8a3e", "#1b5e20", 3); t(290, y + 5, nombre, 13, "end", True, "#ffffff")
    t(170, 330, "bornas de salidas", 12, "middle", c="#ced4da")
    # fuente 24 V
    caja(860, 60, 170, 90, "#fff4e6", r=10); t(945, 98, "Fuente 24 V CC", 15, "middle", True); t(945, 122, "(7–36 V)", 12, "middle", c="#5d5d63")
    l(900, 150, 900, 175, "#c92a2a"); t(908, 168, "+24 V", 13, c="#c92a2a", bold=True)
    l(990, 150, 990, 330); t(998, 168, "0 V", 13, bold=True)
    l(560, 175, 900, 175, "#c92a2a"); l(560, 175, 560, 185, "#c92a2a"); l(760, 175, 760, 185, "#c92a2a")
    # relés
    for k, (nombre, y) in enumerate(bornas[:2]):
        x = 560 + k * 200
        caja(x - 30, 185, 60, 70, "#e7f5ff", r=6); t(x, 215, "Relé", 13, "middle", True); t(x, 233, "24 V", 12, "middle", c="#5d5d63")
        o.append(f'<polygon points="{x + 44},196 {x + 56},196 {x + 50},206" fill="#1d1d1f"/>'); l(x + 44, 206, x + 56, 206)
        l(x + 50, 190, x + 50, 196, w=1.5); l(x + 50, 206, x + 50, 250, w=1.5); l(x + 30, 190, x + 50, 190, w=1.5); l(x + 30, 250, x + 50, 250, w=1.5)
        t(x + 60, 203, "1N4007", 11, c="#5d5d63")
        l(x, 255, x, y); l(334, y, x, y)
        t(x - 10, 290 + k * 0, "", 1)
    t(560, 160, "Luz", 14, "middle", True); t(760, 160, "Campana", 14, "middle", True)
    l(334, 300, 990, 300); l(990, 300, 990, 330)
    t(620, 372, "DO0 y DO1 son salidas aisladas en drenador abierto: cierran el circuito a GND. Máximo 36 V y 450 mA por canal.", 13, "middle", c="#5d5d63")
    t(620, 392, "Comprueba la serigrafía de las bornas en el esquema de Waveshare antes de cablear.", 13, "middle", c="#5d5d63")
    return svg("".join(o), 405, "Cableado de las salidas DO0 y DO1 a dos relés de 24 V", 10)

_esquemas_base = esquemas_practica
def esquemas_practica(pid, titulo):
    if pid == "p1":
        return [maqueta_panel(), cableado_panel(), red(PORTAL_P1, PORTAL_F, f"Esquema de red: {titulo}")]
    return _esquemas_base(pid, titulo)

PORTAL_P1 = [("movil", "Móvil", "elige la WiFi"), ("esp32", "Panel 4.3B", "punto de acceso 192.168.11.100"), ("router", "WiFi del aula", "web en panel-taller.local")]
