# Taller de Electricidad y Electrónica

Simuladores, esquemas para completar, cálculos de vivienda, automatismos, electrónica, ESP32, domótica y GRAFCET.

**Web:** https://bsrtorres.github.io/esquemas-electricidad/

## Contenido

- `index.html`: portada con el logotipo del osciloscopio (`logo.svg`, también icono de la pestaña) y un botón de color por sección (Electrónica, Fichas vivienda, Automatismos, GRAFCET, ESP32, Domótica, Simuladores y Cálculos).

- `menu.js`: menú común de todas las páginas. Al añadir una ficha o página nueva, añadirla también aquí. El apartado Electrónica enlaza a la web de prácticas de protoboard (https://bsrtorres.github.io/electronica-basica/); si se añade una práctica allí, añadirla también aquí.

- `simulador.html`: simulador interactivo de los esquemas con conmutada y cruzamiento (002, 003, 005, 006, 007, 008, 010, 011 y 012) y del telerruptor (013).
- `simulador-automatismos.html`: simulador de los automatismos 014–023 (pulsadores, contactores, temporizadores, relé térmico, finales de carrera y giro del motor). Se puede abrir un esquema concreto con `#014`, `#019`…
- `cuadro.html`: simulador del cuadro general de mando y protección (IGA, diferencial y PIA de C1 a C5).
- `domotica.html`: apartado Domótica, con el simulador KNX, el juego de conexionado Shelly y el ecosistema del aula.
- `juego-shelly.html`: juego de 10 pantallas para cablear módulos Shelly. Cada pantalla se desbloquea al dar tensión con el cableado correcto; el progreso se guarda en el navegador.
- `simulador-knx.html`: simulador para programar una instalación KNX con dos Shelly (equipos, direcciones de grupo, vínculos, descarga, monitor de telegramas y 8 prácticas). Funciona sin conexión y guarda el proyecto en el navegador.
- `ecosistema-domotico.html`: ecosistema domótico Shelly del aula de cocina (arquitectura, mapa de cargas, esquemas de conexionado, red e IPs, escenas, automatismos y API de la web de control).
- `calculos/`: calculadoras de circuitos de vivienda (ITC-BT-25 e ITC-BT-19), ejemplo de una toma del C2 y teoría en PDF.
- `pdf/A4/`: esquemas 001–006 y 013 (telerruptor, con su solución) en A4 apaisado.
- `pdf/A3/`: esquemas 007–012 en A3 apaisado, con marco y cajetín.
- `automatismos.html` y `pdf/automatismos/`: automatismos 014–023 (mando de motores con contactores), circuito de potencia y de mando para completar, cada uno con su solución. Juntos en `pdf/automatismos-014-023-A4.pdf` y `pdf/automatismos-014-023-A4-soluciones.pdf`.
- `grafcet.html` y `grafcet/`: GRAFCET en tres apartados: ejemplos resueltos (1–7), simulaciones (animaciones de los 12 procesos y los ejemplos en PIC16F84 con Proteus) y ejercicios propuestos (8–12). El solucionario `grafcet/solucionario-grafcet-rs-logosoft.pdf` tiene las ecuaciones RS de los 12 y se genera desde `herramientas/solucionario-grafcet/` (`datos.py` con las ecuaciones, `test.py` las comprueba en un simulador de bloques RS y `generar.py` crea el PDF). Cada ejercicio tiene además su flujo de Node-RED para LOGO! 8 en `grafcet/nodered/` (el LOGO! hace de tarjeta de E/S y Node-RED ejecuta las ecuaciones RS); los genera `nodered.py`, que también pone el botón de descarga en cada ficha, y `test_nodered.js` los comprueba con un modelo de cada máquina.
- `grafcet/animaciones.html` incluye un panel MQTT: el simulador publica el estado del GRAFCET (`<prefijo>/ejN/estado`) y acepta órdenes (`<prefijo>/ejN/cmd`) por el bróker público EMQX (`wss://broker.emqx.io:8084/mqtt`). `grafcet/esphome/pantalla-mezcladora.yaml` es el firmware ESPHome de la pantalla Waveshare ESP32-S3-Touch-LCD-4.3: menú táctil con la mezcladora (ejercicio 2) y la prensa de pegado (ejercicio 9).
- `grafcet/nodered/ejercicio9-prensa-pegado-nodered-pantalla.json`: flujo de Node-RED del ejercicio 9 con el LOGO! que, además, publica el estado en EMQX (`<prefijo>/ej9/estado`) para la pantalla ESP32 y recibe sus órdenes (`<prefijo>/ej9/cmd`: M y RESET).
- `esp32.html` y `esp32/`: prácticas con el ESP32 en cuatro bloques: 1 · Básicos (Arduino IDE), 2 · ESPHome, 3 · GRAFCET en el ESP32 (mismas ecuaciones RS que en LOGO!, con página web de la etapa activa) y 4 · Domótica e IoT (Shelly por HTTP y MQTT). El código está en `esp32/codigo/` y las fichas se generan con `herramientas/esp32/build_web.py` desde `practicas.py`; los programas GRAFCET salen de las ecuaciones del solucionario con `grafcet_esp32.py`, y `test.sh` comprueba todo el código.
- `pic16f84.html` y `pic16f84/` (dentro del apartado Simulaciones de GRAFCET): los GRAFCET 1–7 programados para PIC16F84A (código .asm comentado, .hex para Proteus o para grabar el PIC, conexiones y componentes para simularlos en Proteus). La página y los programas se generan desde `herramientas/pic16f84/` a partir de una única descripción de cada GRAFCET.
- `pdf/esquemas-001-006-A4.pdf` y `pdf/esquemas-007-012-A3.pdf`: todas las fichas de cada formato en un solo PDF.

Cada ficha incluye el esquema funcional, el unifilar (planta) y el multifilar de montaje con las cajas de derivación vacías para que el alumnado haga las conexiones.
