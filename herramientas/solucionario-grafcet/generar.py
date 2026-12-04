# Genera grafcet/solucionario-grafcet-rs-logosoft.pdf a partir de datos.py.
# Uso (desde la raíz del repositorio):
#   python3 herramientas/solucionario-grafcet/test.py      # comprueba las ecuaciones
#   python3 herramientas/solucionario-grafcet/generar.py   # crea el PDF (necesita playwright + chromium)
import html, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from datos import EJERCICIOS

RAIZ = pathlib.Path(__file__).resolve().parents[2]
SALIDA = RAIZ / "grafcet" / "solucionario-grafcet-rs-logosoft.pdf"
TITULO = "Solucionario GRAFCET — Bloques RS en LOGO!Soft Comfort"

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm; }
* { box-sizing: border-box; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 10.5pt; line-height: 1.45; color: #1d1d1f; margin: 0; }
.kicker { color: #1f5fa8; font-weight: bold; font-size: 8.5pt; letter-spacing: .12em; text-transform: uppercase; }
h1 { font-size: 21pt; margin: 4px 0 4px; color: #12233f; }
.sub { color: #5d5d63; margin: 0 0 10px; }
hr.top { border: 0; border-top: 3px solid #12233f; margin: 0 0 16px; }
.crit { background: #eef4fb; border-left: 4px solid #1f5fa8; padding: 10px 14px; margin-bottom: 16px; font-size: 9.6pt; }
.crit p { margin: 0 0 5px; }
.crit .t { font-weight: bold; color: #12233f; margin-bottom: 6px; }
.crit b { color: #1f5fa8; }
.idx { columns: 2; column-gap: 24px; font-size: 9.6pt; margin: 0 0 6px; padding-left: 18px; }
.idx li { margin-bottom: 2px; }
.tag { display: inline-block; font-size: 7.5pt; font-weight: bold; letter-spacing: .05em; text-transform: uppercase; color: #fff; background: #0ca678; border-radius: 3px; padding: 1px 5px; vertical-align: 2px; margin-left: 6px; }
section.ex { break-before: page; }
h2 { font-size: 13.5pt; color: #1f5fa8; margin: 0 0 8px; line-height: 1.3; }
p.desc { margin: 0 0 10px; }
p.desc > b:first-child { color: #12233f; }
.es { background: #f2f4f7; border-radius: 4px; padding: 8px 12px; font-size: 9.4pt; margin-bottom: 12px; }
.es > b:first-child { color: #12233f; }
code, td.eq { font-family: "Courier New", Courier, monospace; font-weight: bold; }
code { font-size: 9.4pt; }
table { width: 100%; border-collapse: collapse; font-size: 9.4pt; margin-bottom: 12px; }
th { background: #1f4e8c; color: #fff; text-align: left; padding: 7px 8px; font-size: 9pt; }
td { padding: 6px 8px; border-bottom: 1px solid #dfe3e8; vertical-align: top; }
tr:nth-child(even) td { background: #f7f9fb; }
td.st { color: #1f5fa8; font-weight: bold; }
tr { break-inside: avoid; }
.notas { margin-top: 4px; }
.notas h3 { font-size: 10.5pt; color: #1f5fa8; margin: 0 0 6px; }
.notas ul { margin: 0; padding-left: 18px; font-size: 9.6pt; }
.notas li { margin-bottom: 6px; }
"""

def esc_eq(s):
    return html.escape(s)

def seccion(e):
    filas = "".join(
        f"<tr><td>RS{i + 1}</td><td class='st'>{x}</td><td class='eq'>{esc_eq(s)}</td><td class='eq'>{esc_eq(r)}</td><td>{html.escape(q)}</td></tr>"
        for i, (x, s, r, q) in enumerate(e["rs"]))
    tag = '<span class="tag">Propuesto</span>' if e.get("propuesto") else ""
    notas = ""
    if e.get("notas"):
        notas = "<div class='notas'><h3>Notas para LOGO!Soft Comfort</h3><ul>" + "".join(f"<li>{n}</li>" for n in e["notas"]) + "</ul></div>"
    return f"""<section class="ex">
<h2>Ejercicio {e['n']}: {html.escape(e['titulo'])}{tag}</h2>
<p class="desc"><b>Descripción del proceso:</b> {e['desc']}</p>
<div class="es"><b>{e['es_titulo']}:</b> {e['es']}</div>
<table><thead><tr><th style="width:9%">Bloque</th><th style="width:8%">Etapa</th><th style="width:30%">Activación — Set (S)</th><th style="width:24%">Desactivación — Reset (R)</th><th>{e['col']}</th></tr></thead>
<tbody>{filas}</tbody></table>
{notas}
</section>"""

def documento():
    idx = "".join(f"<li>Ejercicio {e['n']}: {html.escape(re.sub(r' \\(.*\\)$', '', e['titulo']))}{' (propuesto)' if e.get('propuesto') else ''}</li>" for e in EJERCICIOS)
    portada = f"""<div class="kicker">Automatización industrial · Programación FBD / GRAFCET</div>
<h1>Solucionario de Ejercicios GRAFCET con Bloques RS</h1>
<p class="sub">Implementación mediante relés autoenclavadores (RS), temporizadores y contadores en Siemens LOGO!Soft Comfort. Ejemplos resueltos 1 a 7 y ejercicios propuestos 8 a 12.</p>
<hr class="top">
<div class="crit">
<p class="t">Criterios generales de cableado en LOGO!Soft Comfort (FBD):</p>
<p>1. <b>Inicialización automática (Marca M8):</b> La marca especial <b>M8</b> permanece a nivel alto (1) exclusivamente durante el primer ciclo de escaneo al pasar el autómata a modo <i>RUN</i>. Conectándola mediante una puerta <b>OR</b> a la entrada <b>Set (S)</b> del biestable de la etapa inicial (<b>X0</b>), el sistema arranca en reposo sin requerir pulsación previa de Reset.</p>
<p>2. <b>Prioridad al Reset:</b> En el bloque <i>Relé autoenclavador (RS)</i> de LOGO!Soft, la entrada <b>R</b> tiene prioridad sobre <b>S</b>. Al activarse la etapa siguiente (ej. <b>X1</b>), su salida realimenta el <b>Reset</b> de la etapa anterior (<b>X0</b>).</p>
<p>3. <b>Notación booleana:</b> El producto lógico (·) corresponde a una puerta <b>AND</b>, la suma (+) a una puerta <b>OR</b>, y la barra inclinada (/) a una negación (<b>NOT</b> o patilla invertida en el bloque).</p>
<p>4. <b>Bucles de dos etapas:</b> Cuando una etapa vuelve a activar directamente a la que la activó (ejercicios 8 y 10), su Reset no puede ser solo la otra etapa: por la prioridad al Reset el GRAFCET se quedaría bloqueado. Se añade la condición contraria a la receptividad (ver las notas de esos ejercicios).</p>
</div>
<p style="margin:0 0 4px"><b>Contenido</b></p>
<ul class="idx">{idx}</ul>"""
    cuerpo = "\n".join(seccion(e) for e in EJERCICIOS)
    return f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{TITULO}</title><style>{CSS}</style></head><body>{portada}{cuerpo}</body></html>"

def main():
    from playwright.sync_api import sync_playwright
    pie = f"""<div style="font-family:Arial,sans-serif;font-size:7.5pt;color:#5d5d63;width:100%;padding:0 15mm;display:flex;justify-content:space-between;border-top:1px solid #dfe3e8;padding-top:4px;margin:0 15mm">
<span>{TITULO}</span><span>Página <span class="pageNumber"></span> de <span class="totalPages"></span></span></div>"""
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.set_content(documento()); pg.emulate_media(media="print")
        pg.pdf(path=str(SALIDA), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>", footer_template=pie,
               margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"})
        b.close()
    print("PDF generado:", SALIDA)

if __name__ == "__main__":
    main()
