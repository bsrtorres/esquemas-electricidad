# Taller de Electricidad y Electrónica

Simuladores, esquemas para completar, cálculos de vivienda, automatismos, electrónica, domótica y GRAFCET.

**Web:** https://bsrtorres.github.io/esquemas-electricidad/

## Contenido

- `index.html`: portada con un botón de color por sección (Electrónica, Fichas vivienda, Automatismos, GRAFCET, Domótica, Simuladores y Cálculos).

- `menu.js`: menú común de todas las páginas. Al añadir una ficha o página nueva, añadirla también aquí. El apartado Electrónica enlaza a la web de prácticas de protoboard (https://bsrtorres.github.io/electronica-basica/); si se añade una práctica allí, añadirla también aquí.

- `simulador.html`: simulador interactivo de los esquemas con conmutada y cruzamiento (002, 003, 005, 006, 007, 008, 010, 011 y 012) y del telerruptor (013).
- `simulador-automatismos.html`: simulador de los automatismos 014–023 (pulsadores, contactores, temporizadores, relé térmico, finales de carrera y giro del motor). Se puede abrir un esquema concreto con `#014`, `#019`…
- `cuadro.html`: simulador del cuadro general de mando y protección (IGA, diferencial y PIA de C1 a C5).
- `ecosistema-domotico.html`: ecosistema domótico Shelly del aula de cocina (arquitectura, mapa de cargas, esquemas de conexionado, red e IPs, escenas, automatismos y API de la web de control).
- `calculos/`: calculadoras de circuitos de vivienda (ITC-BT-25 e ITC-BT-19), ejemplo de una toma del C2 y teoría en PDF.
- `pdf/A4/`: esquemas 001–006 y 013 (telerruptor, con su solución) en A4 apaisado.
- `pdf/A3/`: esquemas 007–012 en A3 apaisado, con marco y cajetín.
- `automatismos.html` y `pdf/automatismos/`: automatismos 014–023 (mando de motores con contactores), circuito de potencia y de mando para completar, cada uno con su solución. Juntos en `pdf/automatismos-014-023-A4.pdf` y `pdf/automatismos-014-023-A4-soluciones.pdf`.
- `grafcet.html` y `grafcet/`: GRAFCET en tres apartados: ejemplos resueltos (1–7), simulaciones (animaciones de los 12 procesos y los ejemplos en PIC16F84 con Proteus) y ejercicios propuestos (8–12). El solucionario `grafcet/solucionario-grafcet-rs-logosoft.pdf` tiene las ecuaciones RS de los 12 y se genera desde `herramientas/solucionario-grafcet/` (`datos.py` con las ecuaciones, `test.py` las comprueba en un simulador de bloques RS y `generar.py` crea el PDF).
- `pic16f84.html` y `pic16f84/` (dentro del apartado Simulaciones de GRAFCET): los GRAFCET 1–7 programados para PIC16F84A (código .asm comentado, .hex para Proteus o para grabar el PIC, conexiones y componentes para simularlos en Proteus). La página y los programas se generan desde `herramientas/pic16f84/` a partir de una única descripción de cada GRAFCET.
- `pdf/esquemas-001-006-A4.pdf` y `pdf/esquemas-007-012-A3.pdf`: todas las fichas de cada formato en un solo PDF.

Cada ficha incluye el esquema funcional, el unifilar (planta) y el multifilar de montaje con las cajas de derivación vacías para que el alumnado haga las conexiones.
