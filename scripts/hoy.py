#!/usr/bin/env python3
"""La Hoja de hoy: qué toques le tocan a Rama hoy, con los mensajes listos para copiar,
el reporte de un toque, lo que viene, el embudo y la plata.

Uso:
  hoy.py [--fecha AAAA-MM-DD]

Lee casos/*/venta.json (lo que pasó), casos/*/resumen.json (los mensajes del comunicador),
casos/*/oferta.json y fabrica/catalogo.json (la propuesta y los mensajes de cobro).
Deja fabrica/hoy.html (un solo archivo, para publicar como artifact privado) y fabrica/hoy.json.
Nadie envía nada: es una hoja para que Rama haga cada toque a mano.
"""
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import venta
from _fabrica import (DIAS_LARGOS, FABRICA, MESES, PANAMA, cargar_catalogo, casos_cerrados, escribir_json,
                      fecha_corta, hoy_panama, leer_json, miles, precio, salir, sin_tildes)

PLANTILLA = Path(__file__).resolve().parent / "plantilla-hoy.html"
PREFIJO_FECHA = re.compile(r"^\s*(lun|mar|mi[ée]|jue|vie|s[áa]b|dom)[a-zé]*\.?\s+\d{1,2}(\s+de\s+[a-z]+)?(\s*\([^)]*\))?\s*:\s*", re.I)
MINUTOS = {"t1": 2, "t2": 3, "t3": 5, "responder": 5, "t4": 4, "seguimiento": 2, "propuesta": 3,
           "seguimiento-propuesta": 2, "llamada": 20, "cierre": 1, "cobrar-sena": 3, "arranque": 5,
           "entrega": 5, "cobrar-saldo": 3, "cobro-mensual": 2, "retomar": 3}
ORDEN = ["cobrar-sena", "cobrar-saldo", "cobro-mensual", "responder", "t3", "propuesta", "llamada", "arranque",
         "entrega", "t4", "seguimiento-propuesta", "seguimiento", "t2", "retomar", "cierre", "t1"]
ETAPA_TXT = {"lista": "Demo lista, sin tocar", "calentando": "Calentando", "conversando": "Conversando",
             "ofrecida": "Demo enviada", "propuesta": "Propuesta enviada", "ganada": "Ganada, falta cobrar",
             "en-entrega": "En entrega", "entregada": "Entregada, falta el saldo", "cuidando": "Cliente con mensualidad",
             "cerrada": "Cerrada", "pausada": "En pausa", "perdida": "Descartada"}
EMBUDO = [("Demos sin tocar", ("lista",)), ("Calentando", ("calentando",)), ("Conversando", ("conversando",)),
          ("Demo enviada", ("ofrecida",)), ("Propuesta enviada", ("propuesta",)),
          ("Ganadas", ("ganada", "en-entrega", "entregada")), ("Con mensualidad", ("cuidando",)),
          ("En pausa", ("pausada",)), ("Descartadas", ("perdida",))]


def cuando(f, hoy):
    d = (f - hoy).days
    return "hoy" if d == 0 else "mañana" if d == 1 else f"en {d} días" if d > 1 else "ayer" if d == -1 else f"hace {-d} días"


def limpio(texto):
    """Saca la fecha con la que empieza un paso: la hoja pone la suya."""
    t = PREFIJO_FECHA.sub("", texto)
    return t[:1].upper() + t[1:] if t else texto


def de_seguimiento(etiqueta):
    return bool(re.search(r"seguimiento|follow", sin_tildes(etiqueta.lower())))


def de_precio(etiqueta):
    return bool(re.search(r"cuanto|how much|precio|price", sin_tildes(etiqueta.lower())))


def mensajes_catalogo(cat, clave, idiomas, **campos):
    m = cat["mensajes"].get(clave)
    if not m:
        return []
    return [[f'{m["cuando"]} ({i.upper()})', m[i].format(**campos)] for i in idiomas if m.get(i)]


def tarjeta(caso, v, cat, hoy, base_propuestas):
    resumen = leer_json(caso / "resumen.json") or {}
    oferta = leer_json(caso / "oferta.json")
    con = resumen.get("contacto") or {}
    tiempos = con.get("tiempos") or [{}, {}, {}, {}]
    while len(tiempos) < 4:
        tiempos.append({})
    acc, f = v["proxima"]["accion"], date.fromisoformat(v["proxima"]["fecha"])
    idiomas = [oferta["idioma"]] if oferta and oferta.get("idioma") in ("es", "en") else ["es", "en"]
    p = precio(oferta, cat) if oferta else {"ok": False}
    trato = v.get("trato") or {}
    confirmado = bool(cat.get("confirmado"))
    url_prop = None
    if oferta and oferta.get("clave") and confirmado and base_propuestas:
        url_prop = f'{base_propuestas.rstrip("/")}/{caso.name}-{oferta["clave"]}/'
    pagina = (caso / "resumen-url.txt").read_text(encoding="utf-8").strip() if (caso / "resumen-url.txt").exists() else None
    t = {"slug": caso.name, "marca": v.get("marca") or caso.name, "lugar": v.get("lugar"), "ig": v.get("instagram"),
         "accion": acc, "titulo": venta.ACCIONES.get(acc, acc), "atraso": max(0, (hoy - f).days), "evento": None,
         "hecho": "Hecho", "nota": None, "pasos": [], "mensajes": [], "demo": resumen.get("demo"), "pagina": pagina,
         "propuesta": url_prop}
    borradores = [[b["cuando"], b["texto"]] for b in v.get("borradores", [])]

    if acc == "t1":
        pasos = v["plan"]["t1"].get("pasos", [])
        primero = next((date.fromisoformat(x["fecha"]) for x in pasos if x.get("fecha")), None)
        for x in pasos:
            dia = None
            if x.get("fecha") and primero:
                dia = fecha_corta(hoy + (date.fromisoformat(x["fecha"]) - primero))
                dia = "Hoy" if date.fromisoformat(x["fecha"]) == primero else dia
            t["pasos"].append({"dia": dia, "texto": limpio(x["texto"])})
        t["evento"], t["hecho"] = "t1", "Listo: seguí y di me gusta"
    elif acc == "t2":
        t["pasos"] = [{"dia": None, "texto": x} for x in tiempos[1].get("pasos", [])]
        t["mensajes"] = tiempos[1].get("mensajes", [])
        t["evento"], t["hecho"] = "t2", "Listo: respondí una historia"
    elif acc == "t3":
        t["pasos"] = [{"dia": None, "texto": x} for x in tiempos[2].get("pasos", [])]
        t["mensajes"] = borradores + tiempos[2].get("mensajes", [])
        t["evento"], t["hecho"] = "t3", "Listo: conversamos"
    elif acc == "t4":
        t["nota"] = con.get("antes")
        t["pasos"] = [{"dia": None, "texto": x} for x in tiempos[3].get("pasos", [])]
        t["mensajes"] = [m for m in tiempos[3].get("mensajes", []) if not de_seguimiento(m[0])]
        t["evento"], t["hecho"] = "t4", "Listo: mandé la demo"
    elif acc == "seguimiento":
        t["mensajes"] = [m for m in tiempos[3].get("mensajes", []) if de_seguimiento(m[0])]
        if not t["mensajes"]:
            t["nota"] = con.get("si_no_contestan") or "Un mensaje corto con el link de la demo y «si no es el momento, me dices y no insisto»."
        t["evento"], t["hecho"] = "seguimiento", "Listo: mandé el seguimiento"
    elif acc == "responder":
        t["nota"] = "Te contestó después de ver la demo. Elegí la respuesta que va, o contame qué dijo y te preparo una."
        t["mensajes"] = borradores + (con.get("si_contestan") or [])
    elif acc == "propuesta":
        if url_prop and p.get("ok"):
            t["nota"] = f'La propuesta dice USD {miles(p["instalacion"])} + {miles(p["mensual"])} por mes. El precio va en la página, no en el chat.'
            t["mensajes"] = borradores + mensajes_catalogo(cat, "propuesta", idiomas, url=url_prop)
        else:
            falta = ("todavía no está publicada" if oferta and confirmado else
                     "está en borrador hasta que confirmes los precios" if oferta else "todavía no está armada")
            t["nota"] = f"La propuesta con números {falta}. Mientras tanto, la respuesta de siempre:"
            t["mensajes"] = borradores + [m for m in (con.get("si_contestan") or []) if de_precio(m[0])]
        t["evento"], t["hecho"] = "propuesta", "Listo: mandé la propuesta"
    elif acc == "seguimiento-propuesta":
        t["mensajes"] = mensajes_catalogo(cat, "seguimiento-propuesta", idiomas)
        t["evento"], t["hecho"] = "seguimiento", "Listo: mandé el seguimiento"
    elif acc == "llamada":
        t["nota"] = "Preguntas para la llamada:"
        t["pasos"] = [{"dia": None, "texto": x} for x in resumen.get("preguntas_llamada", [])]
        t["evento"], t["hecho"] = "llamada", "Listo: hicimos la llamada"
    elif acc == "cierre":
        t["nota"] = con.get("si_no_contestan") or "No contestó al seguimiento. Dejala en pausa y no insistas."
        t["evento"], t["hecho"] = "pausa", "Dejarla en pausa"
    elif acc == "cobrar-sena":
        sena = trato.get("sena", 0)
        t["nota"] = "Los datos para pagar (Yappy o transferencia) los mandás vos desde tu celu. Marcá el cobro cuando entre la plata."
        t["mensajes"] = mensajes_catalogo(cat, "cobrar-sena", idiomas, sena=miles(sena))
        t["evento"], t["hecho"] = f"cobro {sena:g}", f"Entró la primera mitad: USD {sena:g}"
    elif acc == "arranque":
        pedido = caso / "entrega" / "pedido.md"
        t["nota"] = "Entró la seña: arranca la entrega. Mandale el pedido de materiales y agendá la llamada de 20 minutos."
        if pedido.exists():
            t["mensajes"] = [["Pedido de materiales", pedido.read_text(encoding="utf-8").strip()]]
        else:
            t["nota"] += " Falta el pedido: pedile al coordinador que corra la skill entregador."
        t["evento"], t["hecho"] = "arranque", "Listo: pedí los materiales"
    elif acc == "entrega":
        t["nota"] = "Es la fecha de entrega que le prometiste. Si la web ya está publicada en su dominio, marcala."
        t["evento"], t["hecho"] = "entregado", "La web está publicada"
    elif acc == "cobrar-saldo":
        saldo = max(0, trato.get("instalacion", 0) - v["dinero"]["cobrado"])
        t["mensajes"] = mensajes_catalogo(cat, "cobrar-saldo", idiomas, saldo=miles(saldo), mensual=miles(trato.get("mensual", 0)))
        t["evento"], t["hecho"] = f"cobro {saldo:g}", f"Entró la segunda mitad: USD {saldo:g}"
    elif acc == "cobro-mensual":
        mens = trato.get("mensual", 0)
        t["mensajes"] = mensajes_catalogo(cat, "cobro-mensual", idiomas, mensual=miles(mens))
        t["evento"], t["hecho"] = f"cobro {mens:g}", f"Entró la mensualidad: USD {mens:g}"
    elif acc == "retomar":
        t["nota"] = "Pasó el tiempo de la pausa. Si hay algo nuevo para mostrarle (una toma, un caso), es el momento."
        t["evento"], t["hecho"] = "retomar", "Listo: retomé el contacto"
    return t


def armar(hoy):
    cat = cargar_catalogo()
    tope = (cat.get("ritmo") or {}).get("max_t1_por_dia", 2)
    base = (FABRICA / "sitio-url.txt").read_text(encoding="utf-8").strip() if (FABRICA / "sitio-url.txt").exists() else None
    para_hoy, chicos, cola, esperando, casos, sin_ficha = [], [], [], [], [], []
    cuenta = {e: 0 for e in venta.ETAPAS}
    plata = {"cobrado": 0, "por_cobrar": 0, "mrr": 0}
    abiertas, hay_ofertas = 0, False
    for caso in casos_cerrados():
        v = leer_json(caso / "venta.json")
        if not v:
            sin_ficha.append(caso.name)
            continue
        venta.derivar(v, cat)
        cuenta[v["etapa"]] += 1
        for k in plata:
            plata[k] += v["dinero"][k]
        oferta = leer_json(caso / "oferta.json")
        p = precio(oferta, cat) if oferta else {"ok": False}
        hay_ofertas = hay_ofertas or bool(oferta)
        if v["etapa"] == "propuesta" and p.get("ok"):
            abiertas += p["instalacion"]
        prox = v.get("proxima")
        f = date.fromisoformat(prox["fecha"]) if prox and prox.get("fecha") else None
        resumen = leer_json(caso / "resumen.json") or {}
        fila = {"slug": caso.name, "marca": v.get("marca") or caso.name, "ig": v.get("instagram"),
                "etapa": v["etapa"], "etapa_txt": ETAPA_TXT.get(v["etapa"], v["etapa"]),
                "proxima": venta.ACCIONES.get(prox["accion"], prox["accion"]).split(" · ")[0] if prox else "",
                "fecha_txt": fecha_corta(f) if f else "", "_f": f.isoformat() if f else "9999",
                "demo": resumen.get("demo"),
                "pagina": (caso / "resumen-url.txt").read_text(encoding="utf-8").strip() if (caso / "resumen-url.txt").exists() else None,
                "propuesta": None,
                "precio": (f'USD {miles(p["instalacion"])} + {miles(p["mensual"])}/mes' + ("" if cat.get("confirmado") else " (borrador)")) if p.get("ok") else None}
        if oferta and oferta.get("clave") and cat.get("confirmado") and base:
            fila["propuesta"] = f'{base.rstrip("/")}/{caso.name}-{oferta["clave"]}/'
        casos.append(fila)
        if not f:
            continue
        if f <= hoy:
            para_hoy.append(tarjeta(caso, v, cat, hoy, base))
        else:
            esperando.append({"marca": fila["marca"], "accion": venta.ACCIONES.get(prox["accion"], prox["accion"]),
                              "fecha_txt": fecha_corta(f), "en": cuando(f, hoy), "_f": f.isoformat()})
        # los me gusta de los días 2 y 3 del Tiempo 1, corridos según el día en que Rama lo empezó de verdad
        hechos = v.get("hechos", [])
        t1 = next((date.fromisoformat(h["fecha"]) for h in hechos if h["evento"] == "t1"), None)
        if t1 and v["etapa"] == "calentando" and not any(h["evento"] == "t2" for h in hechos):
            pasos = [x for x in v["plan"]["t1"].get("pasos", []) if x.get("fecha")]
            if pasos:
                corrimiento = t1 - date.fromisoformat(pasos[0]["fecha"])
                for x in pasos[1:]:
                    if date.fromisoformat(x["fecha"]) + corrimiento == hoy:
                        chicos.append({"marca": fila["marca"], "texto": limpio(x["texto"])})

    para_hoy.sort(key=lambda t: (ORDEN.index(t["accion"]) if t["accion"] in ORDEN else 99, -t["atraso"], t["marca"]))
    nuevos = [t for t in para_hoy if t["accion"] == "t1"]
    nuevos.sort(key=lambda t: -t["atraso"])
    for t in nuevos[tope:]:
        para_hoy.remove(t)
        cola.append({"marca": t["marca"], "slug": t["slug"]})
    esperando.sort(key=lambda x: x["_f"])
    casos.sort(key=lambda x: x["_f"])
    for x in esperando + casos:
        x.pop("_f", None)

    avisos = []
    if hay_ofertas and not cat.get("confirmado"):
        avisos.append("Los precios del catálogo están sin confirmar: las propuestas con números siguen en borrador y no se mandan. Decile «precios ok» al coordinador (o qué cambiar).")
    elif cat.get("confirmado") and hay_ofertas and not base:
        avisos.append("Las propuestas están listas pero todavía no se publicaron: falta correr scripts/publicar_propuestas.py en el proyecto del motor.")
    if sin_ficha:
        avisos.append("Casos cerrados sin ficha de venta (corré venta.py abrir-todos): " + ", ".join(sin_ficha))
    tocadas = sum(n for e, n in cuenta.items() if e not in ("lista",))
    charlas = cuenta["conversando"] + cuenta["ofrecida"] + cuenta["propuesta"]
    ventas = cuenta["ganada"] + cuenta["en-entrega"] + cuenta["entregada"] + cuenta["cuidando"] + cuenta["cerrada"]
    datos = {
        "fecha": hoy.isoformat(),
        "fecha_txt": f"{DIAS_LARGOS[hoy.weekday()]} {hoy.day} de {MESES[hoy.month - 1]}",
        "generado": datetime.now(PANAMA).strftime("%d/%m %H:%M") + " de Panamá",
        "hoy": para_hoy, "chicos": chicos, "cola": cola, "tope": tope, "esperando": esperando,
        "minutos": sum(MINUTOS.get(t["accion"], 3) for t in para_hoy) + len(chicos),
        "numeros": {"demos": len(casos), "tocadas": tocadas, "charlas": charlas, "ventas": ventas},
        "embudo": [[nombre, sum(cuenta[e] for e in etapas)] for nombre, etapas in EMBUDO],
        "plata": {**plata, "abiertas": abiertas if cat.get("confirmado") else None},
        "casos": casos, "avisos": avisos, "confirmado": bool(cat.get("confirmado")),
    }
    return datos


def main():
    hoy = hoy_panama()
    if "--fecha" in sys.argv:
        try:
            hoy = date.fromisoformat(sys.argv[sys.argv.index("--fecha") + 1])
        except (IndexError, ValueError):
            salir({"ok": False, "error": "uso: hoy.py [--fecha AAAA-MM-DD]"}, 2)
    datos = armar(hoy)
    incrustado = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")
    pagina = PLANTILLA.read_text(encoding="utf-8").replace("__DATOS__", incrustado)
    (FABRICA / "hoy.html").write_text(pagina, encoding="utf-8")
    escribir_json(FABRICA / "hoy.json", datos)
    salir({"ok": True, "fecha": datos["fecha"], "salida": "fabrica/hoy.html",
           "para_hoy": [{"marca": t["marca"], "que": t["titulo"], "atraso_dias": t["atraso"]} for t in datos["hoy"]],
           "me_gusta_de_hoy": len(datos["chicos"]), "en_fila": [c["marca"] for c in datos["cola"]],
           "minutos": datos["minutos"], "numeros": datos["numeros"], "plata": datos["plata"],
           "manana": [x["marca"] + ": " + x["accion"] for x in datos["esperando"] if x["en"] == "mañana"],
           "avisos": datos["avisos"]})


if __name__ == "__main__":
    main()
