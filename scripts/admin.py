#!/usr/bin/env python3
"""Arma el panel de admin de una demo: casos/<slug>/admin.html.

Uso:  python3 scripts/admin.py casos/<slug>            (arma admin.html y enlaza el panel en el pie de index.html)
      python3 scripts/admin.py casos/<slug> --iniciar   (escribe un admin.json de arranque leyendo los colores de index.html)

Lee casos/<slug>/admin.json y scripts/plantilla-admin.html. Todos los números del
panel son de MUESTRA: se generan en el navegador con una semilla fija (el slug) y la
página lo dice en una barra fija, en un sello por tarjeta y en el pie. No se escribe
ningún dato real ni inventado como real. publicar.py sube admin.html junto al index.
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
MARCA_INI, MARCA_FIN = "<!-- admin:inicio -->", "<!-- admin:fin -->"

FUENTES = [
    {"nombre": {"es": "Instagram", "en": "Instagram"}, "peso": 38},
    {"nombre": {"es": "Búsqueda en Google", "en": "Google search"}, "peso": 27},
    {"nombre": {"es": "Google Maps", "en": "Google Maps"}, "peso": 16},
    {"nombre": {"es": "Entraron directo", "en": "Direct"}, "peso": 13},
    {"nombre": {"es": "Otros sitios", "en": "Other sites"}, "peso": 6},
]
PAISES = [
    {"nombre": {"es": "Estados Unidos", "en": "United States"}, "peso": 34},
    {"nombre": {"es": "Panamá", "en": "Panama"}, "peso": 24},
    {"nombre": {"es": "Canadá", "en": "Canada"}, "peso": 11},
    {"nombre": {"es": "Alemania", "en": "Germany"}, "peso": 8},
    {"nombre": {"es": "Costa Rica", "en": "Costa Rica"}, "peso": 7},
    {"nombre": {"es": "Otros países", "en": "Other countries"}, "peso": 16},
]


def salir(ok, **k):
    print(json.dumps({"ok": ok, **k}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)


def var(css, nombres, defecto):
    for n in nombres:
        m = re.search(r"--%s:\s*([^;]+);" % re.escape(n), css)
        if m:
            return m.group(1).strip()
    return defecto


def iniciar(caso, index):
    slug = os.path.basename(os.path.abspath(caso))
    h = open(index, encoding="utf-8").read()
    fu = re.search(r'href="(https://fonts\.googleapis\.com/css2[^"]+)"', h)
    marca = re.search(r"Propuesta para ([^·<]+)·", h)
    cfg = {
        "slug": slug,
        "marca": (marca.group(1).strip() if marca else slug),
        "acento": var(h, ["rojo", "teja", "sol", "acento"], "#1f6f78"),
        "oscuro": var(h, ["mar", "selva", "noche"], "#0f2a33"),
        "fondo": var(h, ["cal", "crema"], "#f7f3ec"),
        "display": var(h, ["display"], "Georgia,serif"),
        "texto": var(h, ["texto"], "system-ui,sans-serif"),
        "fuentes_css": fu.group(1).replace("&amp;", "&") if fu else "",
        "idioma_inicial": "",
        "accion": {"es": "Reservar", "en": "Book"},
        "items_titulo": {"es": "Lo más visto", "en": "Most viewed"},
        "items": [{"es": "COMPLETAR con lo que vende la demo", "en": "FILL IN"}],
        "base_visitas": 60,
        "pct_ingles": 55,
    }
    destino = os.path.join(caso, "admin.json")
    if os.path.exists(destino):
        salir(False, error="ya existe admin.json; editá ese")
    json.dump(cfg, open(destino, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    salir(True, escrito=destino, falta="completar accion, items_titulo e items con lo que la demo muestra de verdad")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        salir(False, error="uso: admin.py casos/<slug> [--iniciar]")
    caso = args[0].rstrip("/")
    index = os.path.join(caso, "index.html")
    if not os.path.exists(index):
        salir(False, error="no existe " + index)
    if "--iniciar" in sys.argv:
        iniciar(caso, index)
    ruta = os.path.join(caso, "admin.json")
    if not os.path.exists(ruta):
        salir(False, error="falta admin.json; corré con --iniciar y completalo")
    c = json.load(open(ruta, encoding="utf-8"))
    falta = [k for k in ("slug", "marca", "acento", "oscuro", "accion", "items", "items_titulo") if not c.get(k)]
    if falta:
        salir(False, error="faltan campos en admin.json", campos=falta)
    if any("COMPLETAR" in json.dumps(i, ensure_ascii=False) for i in c["items"]):
        salir(False, error="admin.json todavía tiene items sin completar")
    if len(c["items"]) < 3:
        salir(False, error="poné al menos 3 items (lo que la demo muestra: habitaciones, tours, propiedades, clases)")
    c.setdefault("fuentes", FUENTES)
    c.setdefault("paises", PAISES)
    js = {k: c[k] for k in ("slug", "accion", "items", "items_titulo", "fuentes", "paises") }
    for k in ("idioma_inicial", "clave_idioma", "base_visitas", "pct_ingles"):
        if c.get(k):
            js[k] = c[k]
    p = open(os.path.join(AQUI, "plantilla-admin.html"), encoding="utf-8").read()
    esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")
    for clave, valor in {
        "__MARCA__": esc(c["marca"]), "__ACENTO__": c["acento"], "__OSCURO__": c["oscuro"],
        "__FONDO__": c.get("fondo", "#f7f3ec"), "__DISPLAY__": c.get("display", "Georgia,serif"),
        "__TEXTO__": c.get("texto", "system-ui,sans-serif"),
        "__FUENTES__": esc(c.get("fuentes_css", "")),
        "__ACCION_ES__": esc(c["accion"]["es"]), "__ACCION_EN__": esc(c["accion"]["en"]),
        "__CONFIG__": json.dumps(js, ensure_ascii=False).replace("</", "<\\/"),
    }.items():
        p = p.replace(clave, valor)
    if not c.get("fuentes_css"):
        p = re.sub(r'<link href="" rel="stylesheet">\n', "", p)
    open(os.path.join(caso, "admin.html"), "w", encoding="utf-8").write(p)

    # enlace en el pie del index (entre marcas, se puede volver a correr)
    h = open(index, encoding="utf-8").read()
    bil = "data-es=" in h and "data-en=" in h
    if 'data-lang="es"' in h:
        txt = '<span data-lang="en">Owner dashboard (sample)</span><span data-lang="es">Panel del dueño (muestra)</span>'
    else:
      txt = ('<span data-es="Panel del dueño (muestra)" data-en="Owner dashboard (sample)">Owner dashboard (sample)</span>'
             if bil else c.get("enlace", "Owner dashboard (sample)" if '<html lang="en"' in h else "Panel del dueño (muestra)"))
    bloque = (MARCA_INI + '<a class="enlace-admin" href="admin.html" rel="nofollow" '
              'style="display:inline-flex;align-items:center;min-height:44px;color:inherit;opacity:.8;text-decoration:underline;text-underline-offset:3px">'
              + txt + "</a>" + MARCA_FIN)
    if MARCA_INI in h:
        h = re.sub(re.escape(MARCA_INI) + ".*?" + re.escape(MARCA_FIN), lambda _: bloque, h, flags=re.S)
        donde = "actualizado"
    else:
        m = list(re.finditer(r"</div>\s*</footer>|</footer>", h))
        if not m:
            salir(False, error="index.html no tiene <footer>: poné a mano el enlace a admin.html", escrito=os.path.join(caso, "admin.html"))
        i = m[-1].start()
        h = h[:i] + "  " + bloque + "\n  " + h[i:]
        donde = "agregado al pie"
    open(index, "w", encoding="utf-8").write(h)
    salir(True, escrito=os.path.join(caso, "admin.html"), enlace_en_index=donde, datos="de muestra, marcados en la página")


if __name__ == "__main__":
    main()
