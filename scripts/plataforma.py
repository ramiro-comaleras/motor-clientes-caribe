#!/usr/bin/env python3
"""Arma la Plataforma de demos: fabrica/plataforma/ (index.html + miniaturas).

Uso:
  python3 scripts/plataforma.py            # rehace la página con las capturas que haya
  python3 scripts/plataforma.py --frescas  # antes, saca capturas nuevas de cada demo publicada

La plataforma es la evolución del Tablero de casos (pedido de Rama, 13-dic-2026): una app con
barra lateral donde Rama ve todas las demos, anota cambios para cada una, tilda en qué paso del
contacto está y copia los mensajes. Los datos de las marcas salen del repo (los mismos que lee
tablero.py). Lo que Rama escribe o tilda NO vive en el repo: se guarda en la base del artifact
(colecciones `notas` y `demos`) y sobrevive a cada republicación. Ver fabrica/plataforma.md.

No inventa nada y no envía nada: los mensajes son para copiar.
"""
import json
import os
import subprocess
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image

import tablero
from tablero import CASOS, PANAMA, RAIZ, leer

AQUI = Path(__file__).resolve().parent
PLANTILLA = AQUI / "plantilla-plataforma.html"
SALIDA = RAIZ / "fabrica" / "plataforma"
MINIS = SALIDA / "thumbs"
CAPTURAS = SALIDA / "capturas"  # capturas frescas enteras; no van al repo (.gitignore)

# Pasos del contacto que Rama tilda. La clave es el mismo evento de venta.py, así lo que él
# tilda en la plataforma se puede pasar a la bitácora con `venta.py anotar <caso> <clave>`.
PASOS = ["t1", "t2", "t3", "t4", "respondio", "propuesta", "gano"]


def capturar(slug, url):
    """Captura fresca de la primera pantalla de la demo publicada, en escritorio y en celu."""
    CAPTURAS.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ)
    env.setdefault("CHROMIUM_PATH", "/opt/pw-browsers/chromium")
    hechas = 0
    for sufijo, extra in (("pc", []), ("celu", ["movil"])):
        salida = CAPTURAS / f"{slug}-{sufijo}.png"
        r = subprocess.run([sys.executable, str(AQUI / "captura.py"), url, str(salida)] + extra,
                           capture_output=True, text=True, env=env, timeout=180)
        try:
            ok = json.loads(r.stdout).get("estado_http") == 200
        except ValueError:
            ok = False
        if ok and salida.exists():
            hechas += 1
        else:
            salida.unlink(missing_ok=True)
    return hechas


def miniatura(origenes, destino, ancho, proporcion):
    """Recorta la primera pantalla (arriba) a la proporción pedida y la guarda en JPEG."""
    for origen in origenes:
        if not origen.exists():
            continue
        im = Image.open(origen).convert("RGB")
        alto = min(im.height, round(im.width * proporcion))
        im = im.crop((0, 0, im.width, alto))
        im = im.resize((ancho, round(ancho * alto / im.width)), Image.LANCZOS)
        im.save(destino, "JPEG", quality=74, progressive=True)
        return True
    return False


def main():
    frescas = "--frescas" in sys.argv[1:]
    casos, eventos, avisos = tablero.armar()
    MINIS.mkdir(parents=True, exist_ok=True)
    usadas = set()
    for c in casos:
        slug = c["slug"]
        v = leer(CASOS / slug / "venta.json") or {}
        # primer día en que cada paso quedó anotado en la bitácora (venta.py)
        bit = {}
        for h in v.get("hechos") or []:
            if h.get("evento") in PASOS and h.get("fecha"):
                bit.setdefault(h["evento"], h["fecha"])
        c["bitacora"] = bit
        if c["situacion"] != "activo":
            continue
        if frescas and c.get("demo"):
            if capturar(slug, c["demo"]) < 2:
                avisos.append(f"{slug}: no se pudo sacar la captura fresca, queda la del repo")
        for sufijo, archivo, ancho, prop in (("pc", "despues-escritorio.png", 720, 0.625),
                                            ("celu", "despues-movil.png", 300, 2.0)):
            destino = MINIS / f"{slug}-{sufijo}.jpg"
            if miniatura([CAPTURAS / f"{slug}-{sufijo}.png", CASOS / slug / archivo], destino, ancho, prop):
                c["img_" + sufijo] = f"thumbs/{destino.name}"
                usadas.add(destino.name)
            else:
                avisos.append(f"{slug}: sin captura de {sufijo}")
    for viejo in MINIS.glob("*.jpg"):  # miniaturas de casos que ya no están activos
        if viejo.name not in usadas:
            viejo.unlink()

    ahora = datetime.now(PANAMA)
    datos = {"casos": casos, "eventos": eventos, "pasos": PASOS, "hecho": ahora.strftime("%Y-%m-%dT%H:%M")}
    crudo = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    (SALIDA / "index.html").write_text(
        PLANTILLA.read_text(encoding="utf-8").replace("__DATOS__", crudo), encoding="utf-8")
    archivos = ["index.html"] + sorted(f"thumbs/{n}" for n in usadas)
    print(json.dumps({"ok": True, "carpeta": str(SALIDA.relative_to(RAIZ)), "archivos": archivos,
                      "activos": sum(1 for c in casos if c["situacion"] == "activo"),
                      "casos": len(casos), "avisos": avisos}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(main())
