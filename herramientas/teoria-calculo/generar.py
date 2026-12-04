# Genera calculos/teoria_calculo_secciones_vivienda.pdf a partir de teoria.html.
# Uso, desde la raíz del repositorio:
#   python3 herramientas/teoria-calculo/generar.py
# Necesita playwright con Chromium (pip install playwright; playwright install chromium) y pypdf.
# Las reglas para que no se corten apartados ni tablas están en el <style> de teoria.html.
import pathlib
AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
SALIDA = RAIZ / "calculos" / "teoria_calculo_secciones_vivienda.pdf"
PIE = "Cálculo de secciones en viviendas · REBT ITC-BT-19 / ITC-BT-25"

def main():
    from playwright.sync_api import sync_playwright
    pie = (f'<div style="font-family:Arial,sans-serif;font-size:7.5pt;color:#888;width:100%;margin:0 18mm;'
           f'display:flex;justify-content:space-between;border-top:1px solid #ddd;padding-top:4px">'
           f'<span>{PIE}</span><span>Página <span class="pageNumber"></span></span></div>')
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.goto((AQUI / "teoria.html").as_uri())
        pg.pdf(path=str(SALIDA), format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>", footer_template=pie, prefer_css_page_size=True)
        b.close()
    try:
        from pypdf import PdfReader, PdfWriter
        r = PdfReader(str(SALIDA)); w = PdfWriter()
        for page in r.pages: w.add_page(page)
        w.add_metadata({"/Title": "Cálculo de secciones en viviendas", "/Author": "Departamento de Electricidad"})
        with open(SALIDA, "wb") as f: w.write(f)
    except ImportError:
        pass
    print("PDF generado:", SALIDA)

if __name__ == "__main__":
    main()
