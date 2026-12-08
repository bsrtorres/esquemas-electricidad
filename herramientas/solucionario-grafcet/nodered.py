# Genera los flujos de Node-RED de los 12 ejercicios a partir de datos.py.
# El LOGO! 8 hace de tarjeta de E/S (protocolo S7) y un nodo de función ejecuta
# el GRAFCET con las mismas ecuaciones RS del solucionario:
#   - lee I1..I16 de la memoria VM (V923.0..V924.7) cada 200 ms
#   - escribe Qn en V0.(n-1); en el programa del LOGO! NIn (VM V0.(n-1)) -> Qn
# Uso: python3 nodered.py   (deja los .json en grafcet/nodered/ y pone el botón de
#      descarga en cada ficha); node test_nodered.js comprueba los flujos.
import json, re, pathlib
from datos import EJERCICIOS

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "grafcet" / "nodered"

# Bloques especiales de cada ejercicio (los mismos del solucionario)
TEMPORIZADORES = {   # n: {T: (etapa que lo dispara, segundos)}
    2: {"T1": ("X3", 5), "T2": ("X6", 4), "T3": ("X7", 3)},
    4: {"T1": ("X6", 4)},
    5: {"T1": ("X1", 3), "T2": ("X5", 4), "T3": ("X6", 5)},
    7: {"T1": ("X2", 5)},
    11: {"T1": ("X1", 3), "T2": ("X2", 10), "T3": ("X3", 2)},
}
CONTADORES = {       # n: (nombre, entrada Cnt, Reset, ON)
    5: ("C1", "X4", "X0 + I6", 2),
    10: ("C1", "X2", "X0 + I4", 3),
}
MEMORIAS = {         # n: [(nombre, Set, Reset)]  (se evalúan antes que las etapas)
    # Ej. 4: en el solucionario el Reset es X0 + I10; como el Set también exige X0 y
    # manda el Reset, la memoria no llegaría a activarse nunca. Se borra en reposo
    # solo cuando no hay ninguna llamada pulsada.
    4: [("Mem_P1", "X0 · I1 · I3", "(X0 · /I1 · /I2) + I10"),
        ("Mem_P2", "X0 · I2 · I3", "(X0 · /I1 · /I2) + I10")],
}

def js(expr):
    e = expr.replace("·", "&&").replace("+", "||")
    e = re.sub(r"/\s*", "!", e)
    e = re.sub(r"\b([A-Za-z_]\w*)\b", r"V.\1", e)
    return re.sub(r"\s+", " ", e).strip()

def salidas_de(ex):
    q = {}
    for x, _, _, txt in ex["rs"]:
        for m in re.finditer(r"Q(\d+)", txt):
            q.setdefault(int(m.group(1)), []).append(x)
    return dict(sorted(q.items()))

def nombres_q(ex):
    nom = {}
    for *_, txt in ex["rs"]:
        for m in re.finditer(r"Q(\d+)\s*\(([^)]+)\)", txt):
            nom.setdefault(int(m.group(1)), m.group(2).strip())
    return nom

def nombres_i(ex):
    txt = re.sub(r"<[^>]+>", " ", ex["es"])
    return {int(m.group(1)): m.group(2).strip()
            for m in re.finditer(r"\bI(\d+)\s*=\s*([^|]+?)(?=\s*\||\.\s|\s*$)", txt)}

def entradas_usadas(ex):
    usadas = set()
    for _, s, r, _ in ex["rs"]:
        usadas |= {int(i) for i in re.findall(r"\bI(\d+)\b", s + " " + r)}
    for _, s, r in MEMORIAS.get(ex["n"], []):
        usadas |= {int(i) for i in re.findall(r"\bI(\d+)\b", s + " " + r)}
    if ex["n"] in CONTADORES:
        usadas |= {int(i) for i in re.findall(r"\bI(\d+)\b", CONTADORES[ex["n"]][2])}
    return usadas

def titulo_corto(ex):
    return re.sub(r"\s*\(.*\)\s*$", "", ex["titulo"])

def codigo(ex):
    n = ex["n"]; etapas = [x for x, *_ in ex["rs"]]
    mems = [m for m, *_ in MEMORIAS.get(n, [])]
    Q = salidas_de(ex); nq = max(Q)
    L = []
    L.append(f"// GRAFCET ej. {n} · {titulo_corto(ex)}")
    L.append("// Generado desde el solucionario (herramientas/solucionario-grafcet/nodered.py).")
    L.append("// Bloques RS evaluados uno tras otro, prioridad al Reset y M8 en el primer ciclo, como en LOGO!.")
    L.append("// Cada lectura llega cada 200 ms, así que las ecuaciones se repiten hasta que no cambia nada:")
    L.append("// así no quedan dos etapas seguidas activas a la vez ni se pierde un Reset corto.")
    L.append(f"const ETAPAS = {json.dumps(etapas)};")
    L.append(f"const MEMORIAS = {json.dumps(mems)};")
    L.append("let st = context.get('st');")
    L.append("let M8 = false;")
    L.append("if (!st || msg.topic === 'reset') {")
    L.append("    const inicio = !st;")
    L.append("    st = { V: {}, t0: {}, cnt: {}, cprev: {} };")
    L.append("    ETAPAS.concat(MEMORIAS).forEach(x => st.V[x] = false);")
    L.append("    if (inicio) M8 = true; else st.V.X0 = true;   // botón Reset GRAFCET: a X0")
    L.append("}")
    L.append("const V = st.V;")
    L.append("if (msg.topic === 'reset') { context.set('st', st); return salidas(null); }")
    L.append("const p = msg.payload || {};")
    L.append("if (typeof p.I1 !== 'boolean') return null;   // sin datos del LOGO!")
    L.append("for (let i = 1; i <= 16; i++) V['I' + i] = p['I' + i] === true;")
    L.append("const ahora = Date.now();")
    L.append("const rs = (q, s, r) => r ? false : (s ? true : q);   // bloque RS con prioridad al Reset")
    L.append("for (let vuelta = 0; vuelta < 10; vuelta++) {")
    L.append("    const antes = JSON.stringify(V);")
    L.append("    V.M8 = M8;")
    for t, (trg, seg) in TEMPORIZADORES.get(n, {}).items():
        L.append(f"    // {t}: retardo a la conexión de {seg} s, disparado por {trg}")
        L.append(f"    if (V.{trg}) {{ if (st.t0.{t} == null) st.t0.{t} = ahora; }} else st.t0.{t} = null;")
        L.append(f"    V.{t} = st.t0.{t} != null && ahora - st.t0.{t} >= {seg * 1000};")
    for m, s, r in MEMORIAS.get(n, []):
        L.append(f"    V.{m} = rs(V.{m}, {js(s)}, {js(r)});")
    w = max(len(js(s)) for _, s, _, _ in ex["rs"])
    for x, s, r, _ in ex["rs"]:
        L.append(f"    V.{x} = rs(V.{x}, {js(s).ljust(w)}, {js(r)});")
    if n in CONTADORES:
        c, inp, rexp, on = CONTADORES[n]
        L.append(f"    // {c}: contador por flanco de {inp}, ON = {on}, puesta a cero con {rexp}")
        L.append(f"    if ({js(rexp)}) st.cnt.{c} = 0; else if (V.{inp} && !st.cprev.{c}) st.cnt.{c} = (st.cnt.{c} || 0) + 1;")
        L.append(f"    st.cprev.{c} = V.{inp};")
        L.append(f"    V.{c} = (st.cnt.{c} || 0) >= {on};")
    L.append("    M8 = false;")
    L.append("    if (JSON.stringify(V) === antes) break;")
    L.append("}")
    L.append("context.set('st', st);")
    L.append("return salidas(p);")
    L.append("")
    L.append("function salidas(p) {")
    L.append("    const Q = {")
    for q in range(1, nq + 1):
        expr = " || ".join(f"V.{x}" for x in Q.get(q, [])) or "false"
        L.append(f"        Q{q}: {expr},")
    L.append("    };")
    L.append("    const prev = context.get('Q') || {};")
    L.append(f"    const out = Object.keys(Q).map(k => prev[k] === Q[k] ? null : {{ topic: k, payload: Q[k] }});")
    L.append("    context.set('Q', Q);")
    L.append("    const activas = ETAPAS.filter(x => V[x]).join(' + ') || 'ninguna';")
    L.append("    node.status({ fill: activas === 'X0' ? 'grey' : 'green', shape: 'dot', text: 'Etapa: ' + activas });")
    L.append("    let estado = null;")
    L.append("    if (context.get('etapas') !== activas) {")
    L.append("        context.set('etapas', activas);")
    L.append("        const ent = {};")
    L.append("        if (p) for (let i = 1; i <= 16; i++) if (('I' + i) in p) ent['I' + i] = p['I' + i];")
    L.append("        estado = { topic: 'estado', payload: { etapas: activas, salidas: Q, entradas: p ? ent : 'reset manual' } };")
    L.append("    }")
    L.append("    return [...out, estado];")
    L.append("}")
    return "\n".join(L) + "\n"

def flujo(ex, html):
    n = ex["n"]; P = f"g{n}_"; T = P + "tab"; EP = P + "ep"
    Q = salidas_de(ex); nq = max(Q); nomq = nombres_q(ex); nomi = nombres_i(ex)
    imax = max(max(entradas_usadas(ex)), max(nomi) if nomi else 0)
    vt = [{"addr": f"DB1,X{923 + (i - 1) // 8}.{(i - 1) % 8}", "name": f"I{i}"} for i in range(1, imax + 1)]
    vt += [{"addr": f"DB1,X0.{q - 1}", "name": f"Q{q}_cmd"} for q in range(1, nq + 1)]
    es_i = " · ".join(f"I{i} = {nomi[i]}" for i in sorted(nomi))
    es_q = " · ".join(f"Q{q} = {nomq.get(q, '')}".rstrip(" =") for q in range(1, nq + 1))
    amplia = imax > 8 or nq > 4
    info = (f"Ejercicio {n} · {ex['titulo']}.\n\nEl LOGO! 8 hace de tarjeta de E/S y Node-RED ejecuta el GRAFCET "
            f"con las ecuaciones RS del solucionario.\n\nEntradas: {es_i}\nSalidas: {es_q}\n\n"
            f"En el programa del LOGO!: entradas de red NI1–NI{nq} apuntando a VM V0.0–V0.{nq - 1} y conectadas a Q1–Q{nq}. "
            "Conexión de servidor S7 con TSAP local 02.00 y remoto 01.00.")
    if amplia:
        info += (f"\n\nEste ejercicio usa {imax} entradas y {nq} salidas: un LOGO! 8 solo tiene 8 entradas y 4 salidas, "
                 "así que necesita un módulo de ampliación (DM8 o DM16).")
    secuencia = f"GRAFCET {n} · {titulo_corto(ex)}"
    nodes = [
        {"id": T, "type": "tab", "label": f"GRAFCET {n} · {titulo_corto(ex)}", "disabled": False, "info": info},
        {"id": EP, "type": "s7 endpoint", "transport": "iso-on-tcp", "address": "192.168.0.3", "port": "102",
         "rack": "0", "slot": "1", "localtsaphi": "01", "localtsaplo": "00", "remotetsaphi": "02", "remotetsaplo": "00",
         "connmode": "tsap", "adapter": "", "busaddr": "2", "cycletime": "200", "timeout": "1500",
         "name": f"LOGO (GRAFCET {n})", "vartable": vt},
        {"id": P + "cm1", "type": "comment", "z": T, "name": secuencia, "info": info, "x": 320, "y": 40, "wires": []},
        {"id": P + "cm2", "type": "comment", "z": T,
         "name": f"Cambia la IP en el nodo de conexión. LOGO!: NI1–NI{nq} = V0.0–V0.{nq - 1} → Q1–Q{nq}"
                 + (" (con módulo de ampliación)" if amplia else ""),
         "info": "", "x": 380, "y": 80, "wires": []},
        {"id": P + "in", "type": "s7 in", "z": T, "endpoint": EP, "mode": "all", "variable": "", "diff": False,
         "name": "Leer LOGO (cada 200 ms)", "x": 170, "y": 180, "wires": [[P + "fn"]]},
        {"id": P + "rst", "type": "inject", "z": T, "name": "Reset GRAFCET (a X0)", "props": [{"p": "topic", "vt": "str"}],
         "repeat": "", "crontab": "", "once": False, "onceDelay": 0.1, "topic": "reset", "x": 170, "y": 240,
         "wires": [[P + "fn"]]},
        {"id": P + "fn", "type": "function", "z": T, "name": f"GRAFCET {n} (bloques RS)", "func": codigo(ex),
         "outputs": nq + 1, "timeout": 0, "noerr": 0, "initialize": "", "finalize": "", "libs": [],
         "outputLabels": [f"Q{q} {nomq.get(q, '')}".strip() for q in range(1, nq + 1)] + ["estado"],
         "x": 430, "y": 200, "wires": [[P + f"q{q}"] for q in range(1, nq + 1)] + [[P + "dbg"]]},
    ]
    for q in range(1, nq + 1):
        nombre = f"Q{q} {nomq.get(q, '')} · V0.{q - 1}".replace("  ", " ")
        nodes.append({"id": P + f"q{q}", "type": "s7 out", "z": T, "endpoint": EP, "variable": f"Q{q}_cmd",
                      "name": nombre, "x": 740, "y": 100 + 40 * q, "wires": []})
    nodes.append({"id": P + "dbg", "type": "debug", "z": T, "name": "Etapas y E/S", "active": True, "tosidebar": True,
                  "console": False, "tostatus": False, "complete": "payload", "targetType": "msg", "statusVal": "",
                  "statusType": "auto", "x": 710, "y": 140 + 40 * nq, "wires": []})
    return nodes, {"imax": imax, "nq": nq, "amplia": amplia}

def ejercicio_html(n):
    return next(f.name for f in (RAIZ / "grafcet").glob(f"ejercicio{n}-*.html"))

def genera():
    SALIDA.mkdir(parents=True, exist_ok=True)
    res = {}
    for ex in EJERCICIOS:
        html = ejercicio_html(ex["n"])
        nodes, meta = flujo(ex, html)
        nombre = html.replace(".html", "-nodered.json")
        (SALIDA / nombre).write_text(json.dumps(nodes, ensure_ascii=False, indent=1) + "\n")
        res[ex["n"]] = dict(meta, archivo=nombre, html=html)
    return res

# ---------- botón de descarga en las fichas de los ejercicios ----------
INI, FIN = "<!-- nodered -->", "<!-- /nodered -->"

def bloque(ex, m, tarjeta, titulo):
    n = ex["n"]
    h = []
    if titulo:
        h.append('<h3 style="margin-top:18px">🔗 Node-RED con LOGO! 8</h3>')
        h.append('<div class="enunciado-box">Flujo de Node-RED que ejecuta este GRAFCET con las mismas ecuaciones de los bloques RS. '
                 'El LOGO! hace de tarjeta de entradas y salidas: Node-RED lee las entradas por Ethernet (protocolo S7) cada 200 ms '
                 f'y escribe cada salida Qn en la marca V0.(n−1); en el programa del LOGO!, las entradas de red NI1–NI{m["nq"]} '
                 f'leen esas marcas y activan Q1–Q{m["nq"]}.</div>')
    if m["amplia"]:
        h.append('<div class="enunciado-box" style="background:#fff3e0;border-left-color:#ffb74d">⚠️ Este ejercicio usa '
                 f'{m["imax"]} entradas y {m["nq"]} salidas. Un LOGO! 8 tiene 8 entradas y 4 salidas, así que hace falta '
                 'un módulo de ampliación (DM8 o DM16).</div>')
    if n == 4:
        h.append('<div class="enunciado-box" style="background:#fff3e0;border-left-color:#ffb74d">⚠️ En el flujo, las memorias '
                 'Mem_P1 y Mem_P2 se borran con <code>(X0 · /I1 · /I2) + I10</code> en lugar de <code>X0 + I10</code>: con prioridad al '
                 'Reset, una memoria que se activa en X0 y se borra con X0 no llegaría a activarse nunca.</div>')
    h.append(f'<p style="margin:12px 0 6px"><a href="nodered/{m["archivo"]}" download '
             'style="display:inline-block;background:#8f0000;color:#fff;text-decoration:none;font-weight:bold;'
             'padding:9px 14px;border-radius:7px;font-size:13px">⬇️ Descargar flujo de Node-RED (.json)</a></p>')
    h.append('<p style="font-size:12.5px;line-height:1.5;margin:0">Para usarlo: instala <code>node-red-contrib-s7</code> '
             '(Menú → Gestionar paleta), importa el archivo (Menú → Importar), cambia la IP en el nodo de conexión y pulsa '
             '<b>Desplegar</b>. En LOGO!Soft Comfort crea una conexión de servidor S7 (TSAP local 02.00, remoto 01.00).</p>')
    cuerpo = "\n".join(h)
    if tarjeta:
        cuerpo = f'<div class="card" style="margin-top:20px">\n{cuerpo}\n</div>'.replace('<h3 style="margin-top:18px">', "<h3>")
    return f"{INI}\n{cuerpo}\n{FIN}\n"

def web(res):
    for ex in EJERCICIOS:
        m = res[ex["n"]]; f = RAIZ / "grafcet" / m["html"]; s = f.read_text()
        if INI in s:
            a = s.index(INI); b = s.index(FIN) + len(FIN) + 1
            s = s[:a] + s[b:]
        if ex["n"] == 9:      # ya tiene el apartado de Node-RED con la captura
            ancla = s.index("\n", s.index('img/ejercicio9-nodered-flujo.png')) + 1
            s = s[:ancla] + bloque(ex, m, False, False) + s[ancla:]
        elif '<div class="nav">' in s:
            ancla = s.index('  <div class="nav">')
            s = s[:ancla] + bloque(ex, m, True, True) + s[ancla:]
        else:
            ancla = s.index('<div class="log" id="log"></div>')
            ancla = s.index("\n", ancla) + 1
            s = s[:ancla] + bloque(ex, m, False, True) + s[ancla:]
        f.write_text(s)

if __name__ == "__main__":
    res = genera()
    web(res)
    for n, m in res.items():
        print(f"Ej {n:2}: {m['archivo']:45} I1–I{m['imax']:<2} Q1–Q{m['nq']}" + ("  (ampliación)" if m["amplia"] else ""))
