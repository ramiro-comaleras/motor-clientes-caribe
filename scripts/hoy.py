#!/usr/bin/env python3
"""La Hoja de hoy: qué toques le tocan a Rama hoy, con los mensajes listos para copiar,
el reporte de un toque, lo que viene, el embudo y la plata.

Uso:
  hoy.py [--fecha AAAA-MM-DD]

Lee casos/*/venta.json (lo que pasó), casos/*/resumen.json (los mensajes del comunicador),
casos/*/oferta.json y fabrica/catalogo.json (la propuesta y los mensajes de cobro).
Deja fabrica/hoy.html (un solo archivo, para publicar como artifact privado) y fabrica/hoy.json.

El Tiempo 1 (seguir, me gusta, mirar historias) no es tarea de Rama: lo hace la tarea diaria
"Instagram: toques del día" (toques/rutina.md). Acá solo se muestra en qué anda: si está frenado
(toques/freno.json), pausado para esa marca (toques/pausados.json) o le toca hoy. Lo de Rama
empieza en el Tiempo 2. Esta hoja no envía nada.
"""
import json
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

import venta
from _fabrica import (DIAS_LARGOS, FABRICA, MESES, PANAMA, RAIZ, cargar_catalogo, casos_cerrados, escribir_json,
                      fecha_corta, hoy_panama, leer_json, miles, precio, salir, sin_tildes)

PLANTILLA = Path(__file__).resolve().parent / "plantilla-hoy.html"
TOQUES = RAIZ / "toques"  # freno.json y pausados.json los escribe la tarea de toques de Instagram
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
        t["evento"], t["hecho"] = "t1", "Lo hice yo"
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
    base = (FABRICA / "sitio-url.txt").read_text(encoding="utf-8").strip() if (FABRICA / "sitio-url.txt").exists() else None
    freno = leer_json(TOQUES / "freno.json", {}) or {}
    frenado = freno if freno.get("hasta") and hoy.isoformat() <= freno["hasta"] else None
    pausados = leer_json(TOQUES / "pausados.json", {}) or {}
    para_hoy, tiempo1, esperando, casos, sin_ficha = [], [], [], [], []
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
        if f > hoy:
            accion = venta.ACCIONES.get(prox["accion"], prox["accion"])
            if prox["accion"] == "t1":
                accion = "Tiempo 1 · lo hace la tarea de toques" + (" (en pausa)" if caso.name in pausados else "")
            esperando.append({"marca": fila["marca"], "accion": accion,
                              "fecha_txt": fecha_corta(f), "en": cuando(f, hoy), "_f": f.isoformat()})
        elif prox["accion"] == "t1":
            # el Tiempo 1 lo hace la tarea "Instagram: toques del día"; acá se ve en qué anda
            t = tarjeta(caso, v, cat, hoy, base)
            if caso.name in pausados:
                t["estado"] = "En pausa para esta marca: " + pausados[caso.name]
            elif frenado:
                t["estado"] = "Frenado: Instagram limitó la cuenta. Se retoma cuando lo digas."
            elif t["atraso"]:
                t["estado"] = f"Le tocaba el {fecha_corta(f)}: la tarea de toques lo recupera."
            else:
                t["estado"] = "Le toca hoy a la tarea de toques."
            tiempo1.append(t)
        else:
            para_hoy.append(tarjeta(caso, v, cat, hoy, base))

    para_hoy.sort(key=lambda t: (ORDEN.index(t["accion"]) if t["accion"] in ORDEN else 99, -t["atraso"], t["marca"]))
    tiempo1.sort(key=lambda t: (-t["atraso"], t["marca"]))
    esperando.sort(key=lambda x: x["_f"])
    casos.sort(key=lambda x: x["_f"])
    for x in esperando + casos:
        x.pop("_f", None)

    avisos = []
    if frenado:
        avisos.append("Los toques automáticos de Instagram (Tiempo 1) están frenados por un límite o un bloqueo de Instagram "
                      "(el detalle está en toques/freno.json). Se retoman cuando le digas al coordinador que la cuenta ya "
                      "te deja seguir. Lo tuyo, del Tiempo 2 en adelante, sigue igual.")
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
        "hoy": para_hoy, "tiempo1": tiempo1, "frenado": bool(frenado), "esperando": esperando,
        "minutos": sum(MINUTOS.get(t["accion"], 3) for t in para_hoy),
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
           "tiempo1": [{"marca": t["marca"], "estado": t["estado"], "atraso_dias": t["atraso"]} for t in datos["tiempo1"]],
           "frenado": datos["frenado"],
           "minutos": datos["minutos"], "numeros": datos["numeros"], "plata": datos["plata"],
           "manana": [x["marca"] + ": " + x["accion"] for x in datos["esperando"] if x["en"] == "mañana"],
           "avisos": datos["avisos"]})


if __name__ == "__main__":
    main()
