#!/bin/sh
# Comprueba el código del apartado ESP32:
#  1. Compila todos los .ino con g++ y las cabeceras de prueba (API del núcleo ESP32 3.x).
#  2. Ejecuta los GRAFCET (G6, G7, G11) en el PC y muestra la secuencia de etapas.
#  3. Valida los .yaml de ESPHome con «esphome config» (si ESPHome está instalado).
set -e
cd "$(dirname "$0")/../.."
T=$(mktemp -d)
M=herramientas/esp32/mocks
for ino in esp32/codigo/*/*.ino; do
  g++ -std=gnu++17 -Wall -Wno-unused-variable -I$M -include Arduino.h -x c++ "$ino" -x c++ $M/sim.cpp $M/compila.cpp -o $T/p 2> $T/err || { cat $T/err; echo "FALLO $ino"; exit 1; }
  [ -s $T/err ] && { cat $T/err; }
  printf "%-50s %s\n" "$ino" "$($T/p)"
done
for n in 6 7 11; do
  ino=$(ls esp32/codigo/g${n}_*/*.ino)
  g++ -std=gnu++17 -DEJ=$n -I$M -include Arduino.h -x c++ "$ino" -x c++ $M/sim.cpp $M/grafcet_test.cpp -o $T/g
  echo "== GRAFCET $n"; $T/g
done
ESPHOME=${ESPHOME:-esphome}
if command -v $ESPHOME >/dev/null 2>&1; then
  for y in esp32/codigo/*.yaml; do
    case "$(basename $y)" in secrets.yaml|*_ha.yaml) continue;; esac
    $ESPHOME config "$y" > $T/y 2>&1 && echo "ESPHome OK  $y" || { tail -20 $T/y; echo "FALLO $y"; exit 1; }
  done
fi
rm -rf $T
