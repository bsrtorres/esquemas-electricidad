# Genera el apartado ESP32 de la web:
#   esp32.html                 portada del apartado (cuatro bloques)
#   esp32/<id>.html            una ficha por práctica
#   esp32/esp32-programas.zip  todos los programas y ficheros YAML
# Uso, desde la raíz del repositorio:
#   python3 herramientas/esp32/grafcet_esp32.py   (si cambian las ecuaciones GRAFCET)
#   sh herramientas/esp32/test.sh                 (comprueba el código)
#   python3 herramientas/esp32/build_web.py
import html, pathlib, re, sys, zipfile
AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(RAIZ / "herramientas" / "solucionario-grafcet"))
from practicas import PRACTICAS, BLOQUES, ARDUINO
from datos import EJERCICIOS
from grafcet_esp32 import c_expr
from esquemas import esquemas_practica, patillaje

MENU_V = "22"
CODIGO = RAIZ / "esp32" / "codigo"
E = html.escape

CSS = """
  :root { --bg: #f6f4ef; --panel: #fff; --ink: #1d1d1f; --muted: #5d5d63; --accent: #b4471a; --esp: #c2255c; }
  * { box-sizing: border-box; }
  body { margin: 0; background: var(--bg); color: var(--ink);
         font-family: Calibri, "Segoe UI", Arial, sans-serif; font-size: 19px; line-height: 1.5; }
  .wrap { max-width: 980px; margin: 0 auto; padding: 24px 16px 40px; }
  h1 { font-size: 32px; margin: 0 0 4px; line-height: 1.2; }
  h2 { font-size: 24px; margin: 0 0 12px; }
  h3 { font-size: 20px; margin: 18px 0 8px; }
  p.lead { color: var(--muted); margin: 0 0 24px; }
  .kick { color: var(--esp); font-weight: bold; font-size: 15px; text-transform: uppercase; letter-spacing: .06em; }
  .card { background: var(--panel); border-radius: 12px; padding: 20px; margin-bottom: 20px;
          box-shadow: 0 1px 4px rgba(0,0,0,.08); scroll-margin-top: 70px; }
  .card p { margin: 0 0 12px; }
  .card > :last-child { margin-bottom: 0; }
  a { color: var(--accent); }
  .big { display: inline-block; padding: 10px 18px; border-radius: 10px; background: var(--ink); color: #fff;
         text-decoration: none; font-weight: bold; margin: 0 6px 6px 0; }
  .big.alt { background: #fff; color: var(--ink); box-shadow: inset 0 0 0 2px var(--ink); }
  .tw { overflow-x: auto; }
  table { width: 100%; border-collapse: collapse; }
  th, td { text-align: left; padding: 8px 6px; border-bottom: 1px solid #eee; vertical-align: top; }
  th { font-size: 16px; color: var(--muted); font-weight: normal; }
  td.n { width: 64px; font-weight: bold; white-space: nowrap; }
  td.blank { min-width: 120px; height: 38px; }
  code { font-family: Consolas, "Courier New", monospace; font-size: 16px; background: #f1ece3; padding: 1px 5px; border-radius: 4px; }
  pre { background: #1e1f24; color: #e8e6e3; border-radius: 10px; padding: 14px 16px; overflow-x: auto;
        font-family: Consolas, "Courier New", monospace; font-size: 15px; line-height: 1.45; margin: 0 0 14px; }
  pre .c { color: #8fbf7f; }
  .file { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; margin: 8px 0; }
  .file b { font-family: Consolas, "Courier New", monospace; font-size: 17px; }
  .file button, .file a.dl { font: inherit; font-size: 16px; padding: 4px 12px; border-radius: 8px; border: 2px solid var(--ink);
        background: #fff; color: var(--ink); cursor: pointer; text-decoration: none; }
  ol li, ul li { margin-bottom: 8px; }
  .num { display: inline-grid; place-items: center; width: 32px; height: 32px; border-radius: 50%;
         background: var(--esp); color: #fff; font-size: 18px; margin-right: 6px; vertical-align: 2px; }
  .idx { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin-bottom: 20px; }
  .idx a { background: var(--panel); border-radius: 12px; padding: 14px 16px; text-decoration: none; color: var(--ink);
           font-weight: bold; box-shadow: 0 1px 4px rgba(0,0,0,.08); border-bottom: 4px solid var(--esp); }
  .idx a:hover, .idx a:focus-visible { background: #f1ece3; outline: none; }
  .idx b { color: var(--esp); margin-right: 4px; }
  .idx span { display: block; font-weight: normal; font-size: 16px; color: var(--muted); }
  .note { background: #fff8e6; border-left: 4px solid #ffc83d; padding: 8px 12px; border-radius: 6px; }
  svg.esq { width: 100%; min-width: 720px; height: auto; display: block; margin: 0 0 12px; }
  .nav { display: flex; justify-content: space-between; gap: 12px; flex-wrap: wrap; }
  @media (max-width: 760px) { .idx { grid-template-columns: 1fr 1fr; } }
  @media print { .card { break-inside: avoid; box-shadow: none; border: 1px solid #ddd; } .file button, .nav, .noprint { display: none; }
                 pre { background: #fff; color: #000; border: 1px solid #ccc; white-space: pre-wrap; } pre .c { color: #555; } }
"""

def pagina(titulo, cuerpo, raiz=""):
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(titulo)} · Taller de Electricidad y Electrónica</title>
<style>{CSS}</style>
<script src="{raiz}menu.js?v={MENU_V}" defer></script>
</head>
<body>
<div class="wrap">
{cuerpo}
</div>
<script>
document.querySelectorAll('[data-copy]').forEach(b => b.addEventListener('click', () => {{
  navigator.clipboard.writeText(document.getElementById(b.dataset.copy).innerText)
    .then(() => {{ b.textContent = 'Copiado'; setTimeout(() => b.textContent = 'Copiar', 1500); }});
}}));
</script>
</body>
</html>
"""

def colorea(codigo, ext):
    out = []
    for linea in codigo.split("\n"):
        marca = "//" if ext == ".ino" else "#"
        i = -1
        if ext == ".ino":
            # comentario que no esté dentro de una cadena
            dentro = False
            for k, ch in enumerate(linea):
                if ch == '"' and (k == 0 or linea[k - 1] != "\\"): dentro = not dentro
                if not dentro and linea.startswith("//", k): i = k; break
        else:
            dentro = False
            for k, ch in enumerate(linea):
                if ch in "\"'": dentro = not dentro
                if ch == "#" and not dentro: i = k; break
        if i >= 0: out.append(E(linea[:i]) + '<span class="c">' + E(linea[i:]) + "</span>")
        else: out.append(E(linea))
    return "\n".join(out)

def bloque_de(bid): return next(b for b in BLOQUES if b[0] == bid)

def ficha(p, anterior, siguiente):
    bid, bn, bt, bsub = bloque_de(p["bloque"])
    partes = [f'<div class="kick">ESP32 · {bn}. {E(bt)}</div>',
              f'<h1>{p["id"].upper()} · {E(p["titulo"])}</h1>',
              f'<p class="lead">{p["objetivo"]}</p>']
    partes.append(f'<section class="card"><h2>Material</h2><p>{p["material"]}</p></section>')
    svgs = esquemas_practica(p["id"], p["titulo"])
    pie = "Esquema de montaje. Pulsadores e interruptores van a GND (el ESP32 pone la resistencia de pull-up por dentro)."
    if len(svgs) > 1: pie += " Debajo, cómo se comunican los aparatos por la red."
    if p["id"].startswith("p"): pie = "Arriba, cómo se ve la pantalla (dibujo aproximado). En medio, el cableado de las salidas. Abajo, la red."
    partes.append('<section class="card"><h2>Esquema</h2>' + "".join(f'<div class="tw">{x}</div>' for x in svgs) + f'<p style="color:var(--muted);font-size:16px">{pie}</p></section>')
    filas = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td></tr>" for a, b, c in p["conexiones"])
    partes.append(f'<section class="card"><h2>Conexiones</h2><div class="tw"><table><thead><tr><th>Elemento</th><th>Patilla del ESP32</th><th>Notas</th></tr></thead><tbody>{filas}</tbody></table></div>'
                  '<p class="note" style="margin-top:12px">El ESP32 trabaja a <b>3,3 V</b>: nunca se conectan 5 V ni 12 V a un GPIO. Todas las masas (GND) unidas.</p></section>')
    pasos = "".join(f"<li>{s}</li>" for s in p["montaje"])
    partes.append(f'<section class="card"><h2>Montaje</h2><ol>{pasos}</ol></section>')
    progs = []
    yaml = all(f.endswith(".yaml") for f in p["codigo"])
    intro = ("Ficheros de ESPHome." if yaml else ARDUINO)
    for k, f in enumerate(p["codigo"]):
        ruta = CODIGO / f; txt = ruta.read_text(); nombre = pathlib.Path(f).name
        pid = f"code{k}"
        progs.append(f'<div class="file"><b>{E(nombre)}</b> <a class="dl" href="codigo/{E(f)}" download>Descargar</a> <button data-copy="{pid}">Copiar</button></div>'
                     f'<pre id="{pid}">{colorea(txt, ruta.suffix)}</pre>')
    partes.append(f'<section class="card"><h2>Programa</h2><p>{intro}</p>{"".join(progs)}</section>')
    if p["funciona"] == "grafcet":
        partes.append(funciona_grafcet(p))
    else:
        partes.append('<section class="card"><h2>Cómo funciona</h2><ul>' + "".join(f"<li>{s}</li>" for s in p["funciona"]) + "</ul></section>")
    if p.get("calculos"):
        partes.append(f'<section class="card"><h2>Cálculos previos</h2><p>{p["calculos"]}</p></section>')
    cols = p["hoja_cols"]
    th = "".join(f"<th>{E(c)}</th>" for c in cols)
    tr = "".join(f"<tr><td>{r}</td>" + "".join('<td class="blank"></td>' for _ in cols[1:]) + "</tr>" for r in p["hoja"])
    partes.append(f'<section class="card"><h2>Hoja de resultados</h2><div class="tw"><table><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div></section>')
    partes.append('<section class="card"><h2>Preguntas</h2><ol>' + "".join(f"<li>{q}</li>" for q in p["preguntas"]) + "</ol></section>")
    nav = '<div class="nav noprint">'
    nav += f'<a href="{anterior["id"]}.html">← {anterior["id"].upper()} · {E(anterior["titulo"])}</a>' if anterior else "<span></span>"
    nav += f'<a href="{siguiente["id"]}.html">{siguiente["id"].upper()} · {E(siguiente["titulo"])} →</a>' if siguiente else "<span></span>"
    partes.append(nav + "</div>")
    return pagina(f'{p["id"].upper()} · {p["titulo"]}', "\n".join(partes), "../")

def funciona_grafcet(p):
    n = p["grafcet"]; ex = next(e for e in EJERCICIOS if e["n"] == n)
    filas = "".join(f"<tr><td>{x}</td><td><code>{E(s)}</code></td><td><code>{E(r)}</code></td><td><code>rs({x[1:]}, {E(c_expr(s))}, {E(c_expr(r))});</code></td></tr>" for x, s, r, _ in ex["rs"])
    return f"""<section class="card"><h2>Cómo funciona</h2>
<ul>
<li>Cada etapa es una variable <code>X[n]</code> que hace de biestable. La función <code>rs()</code> imita el bloque RS de LOGO!: si Reset vale 1 la etapa se desactiva aunque Set también valga 1 (<b>prioridad al Reset</b>).</li>
<li>En cada vuelta de <code>loop()</code> se hace lo mismo que el autómata en un ciclo de scan: leer entradas, temporizadores, ecuaciones RS, salidas. <code>M8</code> vale 1 solo en la primera vuelta y activa X0.</li>
<li>Las entradas son pulsadores o interruptores a GND con <code>INPUT_PULLUP</code>: activo = 0 V. La página web puede activarlas también, así se puede probar sin montar nada.</li>
<li>Los temporizadores usan <code>millis()</code> en lugar de <code>delay()</code>: el programa nunca se para y la página web sigue respondiendo.</li>
</ul>
<h3>Del LOGO! al ESP32</h3>
<p>Las ecuaciones son las del <a href="../grafcet/solucionario-grafcet-rs-logosoft.pdf">solucionario GRAFCET</a> (ejercicio {n}):</p>
<div class="tw"><table><thead><tr><th>Etapa</th><th>Set (S)</th><th>Reset (R)</th><th>En el programa</th></tr></thead><tbody>{filas}</tbody></table></div>
<p style="margin-top:12px">Ver el ejercicio con bloques RS: <a href="../grafcet/{ejercicio_html(n)}">ejercicio {n}</a> · Comparar con el <a href="../pic16f84.html">PIC16F84</a>.</p>
</section>"""

def ejercicio_html(n):
    return next(f.name for f in (RAIZ / "grafcet").glob(f"ejercicio{n}-*.html"))

def portada():
    por_bloque = {b[0]: [p for p in PRACTICAS if p["bloque"] == b[0]] for b in BLOQUES}
    idx = "".join(f'<a href="#{bid}"><b>{bn}</b> {E(bt)} <span>{E(bsub)}</span></a>' for bid, bn, bt, bsub in BLOQUES)
    def tabla(ps):
        return ('<table><thead><tr><th>N.º</th><th>Práctica</th></tr></thead><tbody>' +
                "".join(f'<tr><td class="n"><a href="esp32/{p["id"]}.html">{p["id"].upper()}</a></td><td><b>{E(p["titulo"])}</b>. {re.sub("<[^>]+>", "", p["objetivo"])}</td></tr>' for p in ps) +
                "</tbody></table>")
    pb = "https://bsrtorres.github.io/electronica-basica/practicas/"
    textos = {
      "basicos": f"""<p>Programar el ESP32 con el Arduino IDE: salidas, entradas, PWM, entradas analógicas y el sensor táctil. Antes de empezar, la tabla de patillas.</p>
<details><summary><b>Qué patillas usar</b></summary>
<div class="tw"><table><thead><tr><th>Patillas</th><th>Uso</th></tr></thead><tbody>
<tr><td>GPIO 4, 13, 14, 16–19, 21–23, 25–27, 32, 33</td><td><b>Libres para entradas y salidas.</b> Son las que usamos en las prácticas.</td></tr>
<tr><td>GPIO 34, 35, 36 (VP), 39 (VN)</td><td><b>Solo entrada</b> y sin pull-up interna. Buenas para entradas analógicas (ADC1).</td></tr>
<tr><td>GPIO 0, 2, 5, 12, 15</td><td>Deciden cómo arranca el chip. Se pueden usar con cuidado (GPIO2 es el LED de la placa).</td></tr>
<tr><td>GPIO 1 y 3</td><td>TX y RX del USB: los usa el monitor serie.</td></tr>
<tr><td>GPIO 6 a 11</td><td><b>No usar</b>: están conectadas a la memoria flash.</td></tr>
<tr><td>ADC2 (GPIO 0, 2, 4, 12–15, 25–27)</td><td>No sirven como entradas analógicas mientras la WiFi está activa.</td></tr>
</tbody></table></div></details>
<div class="tw" style="margin-top:12px">{tabla(por_bloque['basicos'])}</div>
<p style="margin-top:12px">Con el relé y la WiFi siguen las prácticas de protoboard: <a href="{pb}pb18.html" target="_blank" rel="noopener">PB18 · El ESP32 activa un relé</a>, <a href="{pb}pb19.html" target="_blank" rel="noopener">PB19 · Telerruptor con pulsador</a> y <a href="{pb}pb20.html" target="_blank" rel="noopener">PB20 · Relé controlado desde el móvil</a>.</p>""",
      "esphome": f"""<p>Los mismos montajes, pero sin programar: se describe en un fichero YAML qué hay conectado en cada patilla y ESPHome crea el programa, la página web y la conexión con Home Assistant. Para cargarlo basta con <b>web.esphome.io</b> en Chrome o Edge, o con el complemento ESPHome de Home Assistant.</p>
<div class="tw">{tabla(por_bloque['esphome'])}</div>""",
      "grafcet": f"""<p>Los GRAFCET de la sección <a href="grafcet.html">GRAFCET</a> en el ESP32, con <b>las mismas ecuaciones RS</b> que en LOGO!Soft: un biestable por etapa con prioridad al Reset. Cada programa crea su red WiFi y una página en 192.168.11.100 que muestra en el móvil la etapa activa y permite simular las entradas.</p>
<div class="tw">{tabla(por_bloque['grafcet'])}</div>
<p style="margin-top:12px">El resto de ejercicios se hacen igual: copiar las ecuaciones del <a href="grafcet/solucionario-grafcet-rs-logosoft.pdf">solucionario</a> en la función <code>grafcet()</code>. Para comparar, los mismos GRAFCET en el <a href="pic16f84.html">PIC16F84</a>.</p>""",
      "pantalla": f"""<p>Paneles con la <b>Waveshare ESP32-S3-Touch-LCD-4.3B</b>: pantalla táctil de 4,3" (800 × 480), entradas y salidas aisladas de 5–36 V, RS485 y CAN. Se programa con ESPHome y su componente LVGL, como las fichas de ESPHome.</p>
<div class="tw">{tabla(por_bloque['pantalla'])}</div>""",
      "iot": f"""<p>El ESP32 se comunica con la instalación del aula: órdenes y medidas de los Shelly por su API local, y MQTT para que muchos dispositivos hablen a la vez. La WiFi y las IP se eligen desde el móvil (portal en la red ESP32-PUESTO1), así la placa sirve en cualquier aula sin reprogramarla. Enlaza con el <a href="ecosistema-domotico.html">ecosistema domótico</a>.</p>
<div class="tw">{tabla(por_bloque['iot'])}</div>""",
    }
    secs = "".join(f'<section class="card" id="{bid}"><h2><span class="num">{bn}</span> {E(bt)}</h2>{textos[bid]}</section>' for bid, bn, bt, _ in BLOQUES)
    cuerpo = f"""<h1>ESP32</h1>
<p class="lead">Prácticas con la placa ESP32 DevKit: de encender un LED a integrarlo en la domótica del aula. Todas usan las mismas patillas (LED en GPIO23, pulsador en GPIO4) para reutilizar el montaje.</p>
<nav class="idx" aria-label="Apartados de ESP32">{idx}</nav>
<section class="card" id="patillas"><h2>Patillas de la placa ESP32 DevKit</h2><p>La placa de 30 patillas que usamos, con el USB abajo. En verde, las que se pueden usar libremente. Las prácticas usan siempre las mismas: LED en D23, pulsador en D4.</p><div class="tw">{patillaje()}</div></section>
{secs}
<section class="card"><h2>Descargas</h2><p>Todos los programas (.ino) y ficheros de ESPHome (.yaml) del apartado.</p>
<p><a class="big" href="esp32/esp32-programas.zip" download>Descargar todo (.zip)</a></p></section>"""
    return pagina("ESP32", cuerpo, "").replace("<style>", "<style>\n  details { margin: 0 0 8px; } summary { cursor: pointer; color: var(--accent); }", 1)

def main():
    out = RAIZ / "esp32"
    for k, p in enumerate(PRACTICAS):
        ant = PRACTICAS[k - 1] if k > 0 else None
        sig = PRACTICAS[k + 1] if k + 1 < len(PRACTICAS) else None
        (out / f'{p["id"]}.html').write_text(ficha(p, ant, sig))
    (RAIZ / "esp32.html").write_text(portada())
    with zipfile.ZipFile(out / "esp32-programas.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(CODIGO.rglob("*")):
            if f.is_file(): z.write(f, "esp32-programas/" + str(f.relative_to(CODIGO)))
    print(f"Generadas {len(PRACTICAS)} fichas, esp32.html y el .zip")

if __name__ == "__main__":
    main()
