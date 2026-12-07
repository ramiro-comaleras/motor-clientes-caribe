#!/usr/bin/env python3
"""Arma la página resumen de un caso cerrado: casos/<slug>/resumen.html.

Uso: python3 scripts/resumen.py casos/<slug>

Lee casos/<slug>/resumen.json (lo escribe el agente a partir de los archivos del caso,
ver .claude/skills/resumen/SKILL.md) y estado.json, achica las capturas a JPEG y las
mete dentro del HTML, así la página es un solo archivo que se publica como artifact.
"""
import base64
import io
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    print(json.dumps({"ok": False, "error": "falta Pillow: pip install Pillow"}, ensure_ascii=False))
    sys.exit(1)

RAIZ = Path(__file__).resolve().parent
PLANTILLA = RAIZ / "plantilla-resumen.html"
PANAMA = timezone(timedelta(hours=-5))
PASOS = {"buscador": "Buscador", "radiologo": "Radiólogo", "arquitecto": "Arquitecto",
         "comunicador": "Comunicador", "humano": "Rama"}
MESES = "ene feb mar abr may jun jul ago sep oct nov dic".split()


def salir(**k):
    print(json.dumps(k, ensure_ascii=False, indent=2))
    sys.exit(0 if k.get("ok") else 1)


def imagen(ruta: Path, ancho_max=720, alto_max=1600):
    im = Image.open(ruta)
    im = im.convert("RGB")
    w, h = im.size
    if h > w * 2.4:  # capturas de página completa: solo el principio
        im = im.crop((0, 0, w, int(w * 2.4)))
        w, h = im.size
    esc = min(1.0, ancho_max / w, alto_max / h)
    if esc < 1:
        im = im.resize((round(w * esc), round(h * esc)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=72, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode(), im.width / im.height


def hora(iso):
    t = datetime.fromisoformat(iso).astimezone(PANAMA)
    return f"{t.day} {MESES[t.month - 1]} · {t:%H:%M}"


def historial(estado):
    filas = []
    for h in estado.get("historial", []):
        acc, nota = h.get("accion"), h.get("nota", "")
        if acc == "tomar":
            continue
        if acc == "crear":
            texto = "Se abre el caso"
        elif acc == "reabrir":
            texto = f"Reabierto ({PASOS.get(h.get('a'), h.get('a'))})"
        elif acc == "pasar" and h.get("de") == h.get("a"):
            texto = "Director de arte: cambios"
        elif acc == "pasar":
            texto = f"{PASOS.get(h.get('de'), h.get('de'))} → {PASOS.get(h.get('a'), h.get('a'))}"
        else:
            texto = acc
        filas.append([f"{hora(h['fecha'])} · {texto}", nota])
    return filas


def rutas_de_imagenes(d):
    rutas = []
    p = d.get("portada", {})
    rutas += [p.get("antes"), p.get("despues")]
    for clave in ("buscador", "radiologo", "demo_web"):
        rutas += [c[0] for c in d.get(clave, {}).get("capturas", [])]
    return [r for r in dict.fromkeys(rutas) if r]


def main():
    if len(sys.argv) != 2:
        salir(ok=False, error="uso: resumen.py casos/<slug>")
    caso = Path(sys.argv[1])
    fuente = caso / "resumen.json"
    if not fuente.exists():
        salir(ok=False, error=f"falta {fuente}: escribilo siguiendo .claude/skills/resumen/SKILL.md")
    d = json.loads(fuente.read_text(encoding="utf-8"))
    faltan = [k for k in ("marca", "lugar", "en_una_frase", "buscador", "radiologo", "demo_web", "contacto") if not d.get(k)]
    if faltan:
        salir(ok=False, error="faltan claves en resumen.json", claves=faltan)

    estado = {}
    if (caso / "estado.json").exists():
        estado = json.loads((caso / "estado.json").read_text(encoding="utf-8"))
    if not d.get("demo") and (caso / "url.txt").exists():
        d["demo"] = (caso / "url.txt").read_text(encoding="utf-8").strip()

    imgs, proporciones, no_estan = {}, {}, []
    for r in rutas_de_imagenes(d):
        f = caso / r
        if not f.exists():
            no_estan.append(r)
            continue
        imgs[r], proporciones[r] = imagen(f)
    if no_estan:
        salir(ok=False, error="imágenes que no están en la carpeta del caso", imagenes=no_estan)

    sig = estado.get("siguiente")
    d["_estado"] = "Caso cerrado · le toca a Rama" if sig == "humano" else f"En curso · le toca a {PASOS.get(sig, sig or '?')}"
    d["_historial"] = historial(estado)
    d["_slug"] = caso.name
    d["_generado"] = hora(datetime.now(timezone.utc).isoformat())
    d["_img"] = imgs
    d["_w"] = proporciones

    datos = json.dumps(d, ensure_ascii=False).replace("</", "<\\/")
    titulo = d["marca"].replace("&", "&amp;").replace("<", "&lt;")
    html = PLANTILLA.read_text(encoding="utf-8").replace("__TITULO__", titulo).replace("__DATOS__", datos)
    salida = caso / "resumen.html"
    salida.write_text(html, encoding="utf-8")
    salir(ok=True, salida=str(salida), kb=round(len(html.encode()) / 1024), imagenes=len(imgs))


if __name__ == "__main__":
    main()
