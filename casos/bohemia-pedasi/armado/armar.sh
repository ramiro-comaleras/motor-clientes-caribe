#!/bin/sh
# Rearma la demo de Bohemia: copia la plantilla y le suma movimiento y panel. Uso: sh casos/bohemia-pedasi/armado/armar.sh (desde la raíz del repo)
cp casos/bohemia-pedasi/armado/plantilla.html casos/bohemia-pedasi/index.html
python3 scripts/animar.py casos/bohemia-pedasi --acento "#b7cd2e" >/dev/null
python3 scripts/admin.py casos/bohemia-pedasi >/dev/null
