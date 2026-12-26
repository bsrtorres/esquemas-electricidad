// Menú común de la web. Cada página lo carga con <script src="(ruta)/menu.js" defer></script>.
// Para añadir una ficha o una página nueva basta con añadirla aquí.
(function () {
  const BASE = new URL(".", document.currentScript.src);
  const MENU = [
    {t: "Inicio", href: "index.html"},
    {t: "Electrónica", items: [
      {t: "Todas las prácticas (inicio)", href: "https://bsrtorres.github.io/electronica-basica/index.html#practicas", ext: true},
      {t: "Cuaderno completo", href: "https://bsrtorres.github.io/electronica-basica/Practicas_Protoboard_Basicas.pdf", ext: true},
      {h: "Alimentación"},
      {t: "PB1 · Regulador de 5 V con 7805", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb01.html", ext: true},
      {t: "PB2 · Fuente regulable con LM317", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb02.html", ext: true},
      {h: "El transistor"},
      {t: "PB3 · El transistor BC547 como interruptor", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb03.html", ext: true},
      {t: "PB4 · Luz automática con LDR y transistor", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb04.html", ext: true},
      {h: "El relé"},
      {t: "PB5 · El relé por dentro", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb05.html", ext: true},
      {t: "PB6 · Relé gobernado por un transistor", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb06.html", ext: true},
      {t: "PB7 · Relé con autoenclavamiento (marcha y paro)", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb07.html", ext: true},
      {h: "El optoacoplador"},
      {t: "PB8 · El optoacoplador PC817", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb08.html", ext: true},
      {t: "PB9 · Optoacoplador que activa un relé", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb09.html", ext: true},
      {h: "El temporizador 555"},
      {t: "PB10 · 555 astable: LED intermitente", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb10.html", ext: true},
      {t: "PB11 · 555 astable en el osciloscopio", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb11.html", ext: true},
      {t: "PB12 · 555 monoestable: temporizador", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb12.html", ext: true},
      {t: "PB13 · Temporizador de escalera con relé", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb13.html", ext: true},
      {h: "El operacional LM741"},
      {t: "PB14 · LM741 como comparador", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb14.html", ext: true},
      {t: "PB15 · LM741: seguidor y amplificador no inversor", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb15.html", ext: true},
      {h: "El comparador LM393"},
      {t: "PB16 · LM393: detector de oscuridad", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb16.html", ext: true},
      {t: "PB17 · Interruptor crepuscular con LM393 y relé", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb17.html", ext: true},
      {h: "El ESP32"},
      {t: "PB18 · El ESP32 activa un relé", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb18.html", ext: true},
      {t: "PB19 · Telerruptor con pulsador", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb19.html", ext: true},
      {t: "PB20 · Relé controlado desde el móvil por WiFi", href: "https://bsrtorres.github.io/electronica-basica/practicas/pb20.html", ext: true},
    ]},
    {t: "Fichas vivienda", items: [
      {t: "Todas las fichas", href: "fichas.html"},
      {h: "A4"},
      {t: "001 · Interruptor, conmutador, pulsador y timbre", href: "pdf/A4/esquema-001-A4.pdf"},
      {t: "002 · Conmutada, interruptor y enchufe", href: "pdf/A4/esquema-002-A4.pdf"},
      {t: "003 · Cruzamiento, pulsador y timbre", href: "pdf/A4/esquema-003-A4.pdf"},
      {t: "004 · Dos interruptores, pulsador y timbre", href: "pdf/A4/esquema-004-A4.pdf"},
      {t: "005 · Conmutada, conmutador y enchufe", href: "pdf/A4/esquema-005-A4.pdf"},
      {t: "006 · Dos interruptores y una conmutada", href: "pdf/A4/esquema-006-A4.pdf"},
      {t: "013 · Telerruptor y 2 lámparas en paralelo", href: "pdf/A4/esquema-013-A4.pdf"},
      {t: "013 · Solución", href: "pdf/A4/esquema-013-A4-solucion.pdf"},
      {t: "001–006 juntas", href: "pdf/esquemas-001-006-A4.pdf"},
      {h: "A3"},
      {t: "007 · Conmutada, interruptor, timbre y enchufe", href: "pdf/A3/esquema-007-A3.pdf"},
      {t: "008 · Doble cruzamiento y 2 enchufes", href: "pdf/A3/esquema-008-A3.pdf"},
      {t: "009 · Conmutador, interruptor, timbre y enchufe", href: "pdf/A3/esquema-009-A3.pdf"},
      {t: "010 · Cruzamiento, conmutada y enchufe", href: "pdf/A3/esquema-010-A3.pdf"},
      {t: "011 · Timbre con dos pulsadores, interruptor y conmutada", href: "pdf/A3/esquema-011-A3.pdf"},
      {t: "012 · Cruzamiento y dos interruptores", href: "pdf/A3/esquema-012-A3.pdf"},
      {t: "007–012 juntas", href: "pdf/esquemas-007-012-A3.pdf"},
      {t: "Plano de vivienda · instalación eléctrica", href: "pdf/A3/plano-vivienda-instalacion-electrica-A3.pdf"},
    ]},
    {t: "Automatismos", items: [
      {t: "Todos los automatismos (con soluciones)", href: "automatismos.html"},
      {t: "Simulador de automatismos", href: "simulador-automatismos.html"},
      {t: "014 · Marcha-paro de motor (KM1)", href: "pdf/automatismos/esquema-014-A4.pdf"},
      {t: "015 · Marcha-paro desde dos puntos", href: "pdf/automatismos/esquema-015-A4.pdf"},
      {t: "016 · Marcha continua y por impulsos", href: "pdf/automatismos/esquema-016-A4.pdf"},
      {t: "017 · Inversión de giro con paro previo", href: "pdf/automatismos/esquema-017-A4.pdf"},
      {t: "018 · Inversión de giro sin paro previo", href: "pdf/automatismos/esquema-018-A4.pdf"},
      {t: "019 · Arranque estrella-triángulo", href: "pdf/automatismos/esquema-019-A4.pdf"},
      {t: "020 · Arranque secuencial de dos motores", href: "pdf/automatismos/esquema-020-A4.pdf"},
      {t: "021 · Marcha con paro temporizado", href: "pdf/automatismos/esquema-021-A4.pdf"},
      {t: "022 · Inversión de giro con finales de carrera", href: "pdf/automatismos/esquema-022-A4.pdf"},
      {t: "023 · Arranque por resistencias estatóricas", href: "pdf/automatismos/esquema-023-A4.pdf"},
      {t: "014–023 juntas", href: "pdf/automatismos-014-023-A4.pdf"},
    ]},
    {t: "GRAFCET", items: [
      {t: "Todo GRAFCET", href: "grafcet.html"},
      {h: "1 · Ejemplos resueltos"},
      {t: "1 · Clasificadora de piezas", href: "grafcet/ejercicio1-clasificadora.html"},
      {t: "2 · Mezcladora y dosificadora", href: "grafcet/ejercicio2-mezcladora.html"},
      {t: "3 · Taladradora automática", href: "grafcet/ejercicio3-taladradora.html"},
      {t: "4 · Montacargas de 3 plantas", href: "grafcet/ejercicio4-montacargas.html"},
      {t: "5 · Túnel de lavado", href: "grafcet/ejercicio5-tunel-lavado.html"},
      {t: "6 · Prensa neumática", href: "grafcet/ejercicio6-prensa.html"},
      {t: "7 · Puerta de garaje", href: "grafcet/ejercicio7-puerta-garaje.html"},
      {t: "Solucionario GRAFCET (ejercicios 1 a 12)", href: "grafcet/solucionario-grafcet-rs-logosoft.pdf"},
      {h: "2 · Simulaciones"},
      {t: "Animaciones de los procesos", href: "grafcet/animaciones.html"},
      {t: "PIC16F84 y Proteus (ejemplos 1 a 7)", href: "pic16f84.html"},
      {t: "Los 7 programas del PIC (.zip)", href: "pic16f84/pic16f84-grafcet.zip"},
      {h: "3 · Ejercicios propuestos"},
      {t: "8 · Cinta clasificadora por altura", href: "grafcet/ejercicio8-cinta-clasificadora.html"},
      {t: "9 · Prensa de pegado con dos cilindros", href: "grafcet/ejercicio9-prensa-pegado.html"},
      {t: "10 · Remachadora de tres golpes", href: "grafcet/ejercicio10-remachadora.html"},
      {t: "11 · Semáforo de paso de peatones", href: "grafcet/ejercicio11-semaforo.html"},
      {t: "12 · Mesa elevadora de palets", href: "grafcet/ejercicio12-mesa-elevadora.html"},
    ]},
    {t: "ESP32", items: [
      {t: "Todo ESP32", href: "esp32.html"},
      {h: "1 · Básicos"},
      {t: "B1 · Primer programa: LED intermitente y monitor serie", href: "esp32/b1.html"},
      {t: "B2 · Pulsador con pull-up interna y contador", href: "esp32/b2.html"},
      {t: "B3 · PWM: regular el brillo de un LED", href: "esp32/b3.html"},
      {t: "B4 · Entrada analógica: el potenciómetro regula el LED", href: "esp32/b4.html"},
      {t: "B5 · Luz automática con LDR e histéresis", href: "esp32/b5.html"},
      {t: "B6 · Pulsador táctil sin componentes", href: "esp32/b6.html"},
      {h: "2 · ESPHome"},
      {t: "E1 · Primer nodo ESPHome: LED y pulsador en una página web", href: "esp32/e1.html"},
      {t: "E2 · Temperatura y humedad con un DHT22", href: "esp32/e2.html"},
      {t: "E3 · Temporizador de escalera con relé", href: "esp32/e3.html"},
      {t: "E4 · El puesto en Home Assistant", href: "esp32/e4.html"},
      {h: "3 · GRAFCET en el ESP32"},
      {t: "G6 · Prensa neumática (ejercicio 6)", href: "esp32/g6.html"},
      {t: "G7 · Puerta de garaje con temporizador (ejercicio 7)", href: "esp32/g7.html"},
      {t: "G11 · Semáforo de peatones (ejercicio 11)", href: "esp32/g11.html"},
      {h: "4 · Domótica e IoT"},
      {t: "I1 · El ESP32 como mando de un Shelly", href: "esp32/i1.html"},
      {t: "I2 · Leer el consumo de la campana", href: "esp32/i2.html"},
      {t: "I3 · MQTT: publicar medidas y recibir órdenes", href: "esp32/i3.html"},
      {h: "5 · Pantalla táctil"},
      {t: "P1 · Panel táctil del taller con 4 botones", href: "esp32/p1.html"},
    ]},
    {t: "Domótica", items: [
      {t: "Toda la domótica", href: "domotica.html"},
      {t: "Simulador KNX", href: "simulador-knx.html"},
      {t: "Juego: conexiona Shelly", href: "juego-shelly.html"},
      {t: "Ecosistema domótico del aula (Shelly)", href: "ecosistema-domotico.html"},
    ]},
    {t: "Simuladores", items: [
      {t: "Todos los simuladores", href: "simuladores.html"},
      {h: "Simulador vivienda"},
      {t: "Conmutadas, cruzamiento y telerruptor", href: "simulador.html"},
      {t: "Cuadro general de mando y protección", href: "cuadro.html"},
      {h: "Simulador automatismos"},
      {t: "Automatismos con contactores (014–023)", href: "simulador-automatismos.html"},
    ]},
    {t: "Cálculos", items: [
      {t: "Todos los cálculos", href: "calculos.html"},
      {h: "Cálculos vivienda"},
      {t: "Circuitos de la vivienda (C1 a C11)", href: "calculos/calculo_circuitos_vivienda.html"},
      {t: "Tomas de uso general (C2)", href: "calculos/calculo_tomas_C2.html"},
      {t: "Ejemplo: toma del C2 a 12 m", href: "calculos/ejemplo_toma_C2_12m.html"},
      {t: "Teoría del cálculo de secciones (PDF)", href: "calculos/teoria_calculo_secciones_vivienda.pdf"},
      {t: "Vivienda 3D·2B: plano y memoria de cálculo", href: "vivienda-3d2b-instalacion-electrica.html"},
    ]},
  ];

  const css = `
  .mnu { position: sticky; top: 0; z-index: 1000; background: linear-gradient(90deg, #0e1f3a, #17335e); color: #fff;
         font-family: Calibri, "Segoe UI", Arial, sans-serif; font-size: 18px; line-height: 1.4;
         box-shadow: 0 2px 6px rgba(0,0,0,.2); border-bottom: 3px solid #ffc83d; }
  .mnu, .mnu-back { align-self: stretch; }
  .mnu * { box-sizing: border-box; }
  .mnu-in { max-width: 1400px; margin: 0 auto; padding: 0 16px; display: flex; align-items: center; gap: 4px; min-height: 52px; flex-wrap: wrap; }
  .mnu-brand { color: #fff; font-weight: bold; text-decoration: none; margin-right: 12px; padding: 8px 0; white-space: nowrap; display: flex; align-items: center; gap: 8px; }
  .mnu-brand .bolt { width: 30px; height: 30px; border-radius: 8px; background: #ffc83d; display: grid; place-items: center; flex: none; }
  .mnu .mnu-brand .bolt svg { display: block; width: 18px; height: 18px; min-width: 0; max-width: none; position: static; background: none; border: 0; fill: #0e1f3a; }
  .mnu-toggle { display: none; margin-left: auto; font: inherit; color: #fff; background: transparent;
                border: 2px solid #fff; border-radius: 8px; padding: 4px 12px; cursor: pointer; }
  .mnu-list { display: flex; gap: 4px; list-style: none; margin: 0; padding: 0; flex-wrap: wrap; }
  .mnu-list > li { position: relative; }
  .mnu-top { display: block; font: inherit; color: #fff; background: transparent; border: 0; border-radius: 8px;
             padding: 8px 12px; cursor: pointer; text-decoration: none; white-space: nowrap; }
  .mnu-top:hover, .mnu-top:focus-visible, .mnu-top[aria-expanded="true"] { background: rgba(255,255,255,.14); outline: none; }
  .mnu-top.cur { box-shadow: inset 0 -3px 0 #ffc83d; color: #ffc83d; }
  .mnu-top .car { display: inline-block; margin-left: 6px; font-size: 12px; transition: transform .15s; }
  .mnu-top[aria-expanded="true"] .car { transform: rotate(180deg); }
  .mnu-drop { display: none; position: absolute; left: 0; top: calc(100% + 4px); min-width: 380px; max-width: 92vw;
              max-height: 75vh; overflow-y: auto; background: #fff; color: #1d1d1f; border-radius: 10px;
              box-shadow: 0 6px 24px rgba(0,0,0,.25); padding: 6px; list-style: none; margin: 0; }
  .mnu-drop.open { display: block; }
  .mnu-drop.wide { min-width: 760px; columns: 2; column-gap: 8px; }
  .mnu-drop.wide li { break-inside: avoid; }
  .mnu-list > li:nth-last-child(-n+2) .mnu-drop { left: auto; right: 0; }
  .mnu-drop a { display: block; color: #1d1d1f; text-decoration: none; padding: 7px 10px; border-radius: 6px; }
  .mnu-drop a:hover, .mnu-drop a:focus-visible { background: #f1ece3; color: #b4471a; outline: none; }
  .mnu-drop a.cur { font-weight: bold; color: #b4471a; }
  .mnu-drop .mnu-h { font-size: 14px; font-weight: bold; color: #5d5d63; padding: 8px 10px 2px; text-transform: uppercase; letter-spacing: .05em; }
  .mnu-drop .pdf { font-size: 13px; color: #5d5d63; margin-left: 6px; }
  @media (max-width: 760px) {
    .mnu-brand { white-space: normal; flex: 1; min-width: 0; }
    .mnu-toggle { display: block; }
    .mnu-list { display: none; flex-direction: column; width: 100%; padding: 0 0 10px; }
    .mnu.open .mnu-list { display: flex; }
    .mnu-top { width: 100%; text-align: left; }
    .mnu-drop { position: static; min-width: 0; max-width: none; max-height: none; box-shadow: none; margin: 2px 0 6px; }
    .mnu-drop.wide { columns: 1; min-width: 0; }
  }
  .mnu-back { max-width: 1400px; margin: 0 auto; padding: 10px 16px 0; font-family: Calibri, "Segoe UI", Arial, sans-serif; font-size: 17px; text-align: left; }
  .mnu-back a { display: inline-block; color: #b4471a; text-decoration: none; font-weight: bold; padding: 4px 10px; border-radius: 8px; background: #fff; box-shadow: 0 1px 3px rgba(0,0,0,.12); }
  .mnu-back a:hover, .mnu-back a:focus-visible { background: #f1ece3; outline: none; }
  @media print { .mnu, .mnu-back { display: none; } }`;

  const here = location.href.split("#")[0].split("?")[0];
  const abs = h => new URL(h, BASE).href;
  const isCur = h => abs(h) === here || (h === "index.html" && here === BASE.href);
  const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");

  let html = `<div class="mnu-in"><a class="mnu-brand" href="${abs("index.html")}"><span class="bolt" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg></span>Taller de Electricidad y Electrónica</a>`
    + `<button class="mnu-toggle" aria-expanded="false" aria-controls="mnu-list">Menú</button><ul class="mnu-list" id="mnu-list">`;
  MENU.forEach((g, i) => {
    if (g.href) {
      html += `<li><a class="mnu-top ${isCur(g.href) ? "cur" : ""}" href="${abs(g.href)}" ${isCur(g.href) ? 'aria-current="page"' : ""}>${esc(g.t)}</a></li>`;
      return;
    }
    const cur = g.items.some(it => it.href && isCur(it.href));
    html += `<li><button class="mnu-top ${cur ? "cur" : ""}" aria-expanded="false" aria-controls="mnu-d${i}">${esc(g.t)}<span class="car" aria-hidden="true">▼</span></button>`
      + `<ul class="mnu-drop${g.items.length > 15 ? " wide" : ""}" id="mnu-d${i}">`
      + g.items.map(it => it.h ? `<li class="mnu-h">${esc(it.h)}</li>`
        : `<li><a href="${it.ext ? it.href : abs(it.href)}" ${it.ext ? 'target="_blank" rel="noopener"' : ""} class="${isCur(it.href) ? "cur" : ""}" ${isCur(it.href) ? 'aria-current="page"' : ""}>${esc(it.t)}${/\.pdf$/.test(it.href) ? '<span class="pdf">PDF</span>' : ""}</a></li>`).join("")
      + `</ul></li>`;
  });
  html += `</ul></div>`;

  const style = document.createElement("style"); style.textContent = css; document.head.appendChild(style);
  const nav = document.createElement("nav"); nav.className = "mnu"; nav.setAttribute("aria-label", "Menú principal");
  nav.innerHTML = html;
  document.body.prepend(nav);

  // Enlace "Volver" a la página superior: la página principal de la sección
  // (primer elemento del desplegable) o Inicio si ya estamos en ella.
  if (!isCur("index.html")) {
    let up = {t: "Inicio", href: "index.html"};
    for (const g of MENU) {
      if (!g.items) continue;
      const i = g.items.findIndex(it => it.href && !it.ext && isCur(it.href));
      if (i < 0) continue;
      const first = g.items.find(it => it.href && !it.ext);
      if (first && first !== g.items[i]) up = {t: g.t, href: first.href};
      break;
    }
    const back = document.createElement("div"); back.className = "mnu-back";
    back.innerHTML = `<a href="${abs(up.href)}">← Volver a ${esc(up.t)}</a>`;
    nav.after(back);
  }

  const closeAll = except => nav.querySelectorAll(".mnu-drop.open").forEach(d => {
    if (d === except) return;
    d.classList.remove("open"); nav.querySelector(`[aria-controls="${d.id}"]`).setAttribute("aria-expanded", "false");
  });
  nav.querySelectorAll("button.mnu-top").forEach(b => b.addEventListener("click", () => {
    const d = document.getElementById(b.getAttribute("aria-controls"));
    const open = !d.classList.contains("open");
    closeAll(d); d.classList.toggle("open", open); b.setAttribute("aria-expanded", open);
    // Si el desplegable no cabe a la derecha de la pantalla, se alinea por la derecha del botón
    if (open && matchMedia("(min-width: 761px)").matches) {
      d.style.left = ""; d.style.right = "";
      if (d.getBoundingClientRect().right > innerWidth - 8) { d.style.left = "auto"; d.style.right = "0"; }
      if (d.getBoundingClientRect().left < 8) { d.style.right = "auto"; d.style.left = (8 - b.getBoundingClientRect().left) + "px"; }
    }
  }));
  const tg = nav.querySelector(".mnu-toggle");
  tg.addEventListener("click", () => { const o = nav.classList.toggle("open"); tg.setAttribute("aria-expanded", o); });
  document.addEventListener("click", e => { if (!nav.contains(e.target)) closeAll(); });
  document.addEventListener("keydown", e => {
    if (e.key !== "Escape") return;
    const open = nav.querySelector(".mnu-drop.open");
    if (open) { closeAll(); nav.querySelector(`[aria-controls="${open.id}"]`).focus(); }
  });
})();
