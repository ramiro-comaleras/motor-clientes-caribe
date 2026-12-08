#!/usr/bin/env python3
"""Arma la propuesta con números de un caso: casos/<slug>/propuesta.html.

Uso:
  propuesta.py casos/<slug>
  propuesta.py --todas            (rehace las de todos los casos que tienen oferta.json)

Lee casos/<slug>/oferta.json (lo escribe el agente con la skill `ofertador`) y fabrica/catalogo.json.
El precio sale SOLO del catálogo: sistema + complementos incluidos. Nadie escribe un número a mano.

Mientras el catálogo tenga "confirmado": false, la página lleva la franja BORRADOR y no se copia a
fabrica/sitio/ (la carpeta que se publica). Cuando Rama confirma los precios, se vuelve a correr.
"""
import base64
import html
import io
import re
import secrets
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import quote

from _fabrica import (FABRICA, RAIZ, cargar_catalogo, carpeta_caso, casos_cerrados, escribir_json,
                      fecha_larga, hoy_panama, leer_json, miles, precio, salir)

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    salir({"ok": False, "error": "falta Pillow: pip install -r scripts/requirements.txt"})

PLANTILLA = Path(__file__).resolve().parent / "plantilla-propuesta.html"
SITIO = FABRICA / "sitio"
SEMANAS = {"es": {1: "una semana", 2: "dos semanas", 3: "tres semanas", 4: "cuatro semanas"},
           "en": {1: "one week", 2: "two weeks", 3: "three weeks", 4: "four weeks"}}

T = {
    "es": {
        "title": "Propuesta para {marca} · Rama Lab",
        "para": "Propuesta para {marca}",
        "vale": "Vale hasta el {fecha}",
        "abrir_demo": "Abrir la demo",
        "ver_inversion": "Ver la inversión",
        "hoy": "Tu web hoy",
        "prop": "La propuesta",
        "vimos": "Lo que encontré",
        "vimos_sub": "Entré a tu web, a tu Instagram y a Google como lo haría un cliente desde el celular, el {medido}.",
        "vimos_sub_sin_web": "Miré tu Instagram y cómo apareces en Google, como lo haría un cliente desde el celular, el {medido}.",
        "cambia": "Lo que cambia con la propuesta",
        "cambia_sub": "Ya está armado: es la demo que puedes abrir arriba.",
        "ancha": "La demo, como se ve en una computadora. Tócala para abrirla.",
        "incluye": "Qué incluye",
        "una_vez": "Para ponerlo en marcha",
        "cada_mes": "Cada mes",
        "inversion": "Inversión",
        "num_una_vez": "una sola vez, para ponerlo en marcha",
        "num_mes": "por mes, desde un mes después de publicar",
        "mitades": "La mitad para empezar (USD {sena}) y la otra mitad (USD {saldo}) cuando la web está publicada.",
        "permanencia": "La mensualidad empieza un mes después de publicar. Sin permanencia: si quieres cancelar, me avisas con {aviso} días.",
        "ya_incluye": "Este precio ya incluye: {lista}.",
        "moneda": "Precios en dólares estadounidenses.",
        "extras": "Para sumar cuando quieras",
        "aparte": "se cotiza aparte",
        "mes": "mes",
        "pasos": "Cómo seguimos",
        "p1": ("Me escribes «vamos».", "Por WhatsApp o por Instagram, como te quede más cómodo."),
        "p2": "Pagas la primera mitad: USD {sena}.",
        "p2_pa": "Por Yappy o por transferencia.",
        "p2_ext": "Por transferencia bancaria internacional.",
        "p3": ("Hacemos una llamada de 20 minutos.", "Para cargar tus datos reales: fotos, precios y horarios."),
        "p4": ("En {semanas} está publicada.", "En tu dominio, en español e inglés, y con la medición funcionando."),
        "p5": ("Pagas la segunda mitad.", "La mensualidad empieza un mes después."),
        "quien": "Quién lo hace",
        "quien_txt": "Soy Rama. Vivo en Bocas del Toro y tengo Rama Lab: video con dron, webs con reserva directa y asistentes de WhatsApp para hoteles y tours del Caribe.",
        "ver": "Ver {dominio}",
        "preguntas": "Preguntas",
        "cierre": "¿Empezamos?",
        "cierre_sub": "Escríbeme y coordinamos cuándo empezar.",
        "wa": "Escribirme por WhatsApp",
        "ig": "Escribirme por Instagram",
        "wa_texto": "Hola Rama, vi la propuesta para {marca}. Quiero empezar.",
        "empezar": "Empezar",
        "pie": "Propuesta preparada por Rama Lab para {marca}. Los datos de esta página salen de tu web, tu Instagram y Google, que son públicos, y se revisaron el {medido}.",
        "pie_sin_web": "Propuesta preparada por Rama Lab para {marca}. Los datos de esta página salen de tu Instagram y de Google, que son públicos, y se revisaron el {medido}.",
    },
    "en": {
        "title": "Proposal for {marca} · Rama Lab",
        "para": "A proposal for {marca}",
        "vale": "Valid until {fecha}",
        "abrir_demo": "Open the demo",
        "ver_inversion": "See the investment",
        "hoy": "Your site today",
        "prop": "The proposal",
        "vimos": "What I found",
        "vimos_sub": "I went through your website, your Instagram and Google the way a guest would on a phone, on {medido}.",
        "vimos_sub_sin_web": "I looked at your Instagram and how you show up on Google, the way a guest would on a phone, on {medido}.",
        "cambia": "What changes with the proposal",
        "cambia_sub": "It's already built: it's the demo you can open above.",
        "ancha": "The demo, as it looks on a computer. Tap it to open.",
        "incluye": "What's included",
        "una_vez": "To get it running",
        "cada_mes": "Every month",
        "inversion": "Investment",
        "num_una_vez": "one-time, to get it running",
        "num_mes": "per month, starting one month after launch",
        "mitades": "Half to start (USD {sena}) and the other half (USD {saldo}) when the site is live.",
        "permanencia": "The monthly fee starts one month after launch. No minimum term: if you want to stop, you give me {aviso} days' notice.",
        "ya_incluye": "This price already includes: {lista}.",
        "moneda": "Prices in US dollars.",
        "extras": "To add whenever you like",
        "aparte": "quoted separately",
        "mes": "month",
        "pasos": "How we move forward",
        "p1": ("You message me “let's go”.", "On WhatsApp or Instagram, whichever is easier for you."),
        "p2": "You pay the first half: USD {sena}.",
        "p2_pa": "By Yappy or bank transfer.",
        "p2_ext": "By international bank transfer.",
        "p3": ("We have a 20-minute call.", "To load your real details: photos, prices and schedules."),
        "p4": ("In {semanas} it's live.", "On your domain, in English and Spanish, with tracking running."),
        "p5": ("You pay the second half.", "The monthly fee starts one month later."),
        "quien": "Who's behind it",
        "quien_txt": "I'm Rama. I live in Bocas del Toro and run Rama Lab: drone video, direct-booking websites and WhatsApp assistants for hotels and tours across the Caribbean.",
        "ver": "See {dominio}",
        "preguntas": "Questions",
        "cierre": "Shall we start?",
        "cierre_sub": "Message me and we'll set the start date.",
        "wa": "Message me on WhatsApp",
        "ig": "Message me on Instagram",
        "wa_texto": "Hi Rama, I saw the proposal for {marca}. I'd like to get started.",
        "empezar": "Get started",
        "pie": "Proposal prepared by Rama Lab for {marca}. The details on this page come from your website, your Instagram and Google, which are public, and were checked on {medido}.",
        "pie_sin_web": "Proposal prepared by Rama Lab for {marca}. The details on this page come from your Instagram and Google, which are public, and were checked on {medido}.",
    },
}

# solo formas que no existen en el tuteo ("mira", "sabes" o "haces" son de tú y no se marcan)
VOSEO = re.compile(r"\b(vos|ten[ée]s|quer[ée]s|pod[ée]s|sabés|hacés|decís|mirá|andá|tocá|elegí|fijate|escribime|avisame|"
                   r"contame|pasame|mandame|decime|llamame|acordate)\b", re.I)
PROMESA = re.compile(r"garantiz|aseguramos|asegurad|duplic|triplic|guarantee|double your|triple your|\d+\s?% (m[áa]s|more)", re.I)
ACUSA = re.compile(r"\b(mal[ao]?|rot[ao]s?|fe[ao]s?|viej[ao]s?|desastre|p[ée]sim[ao]|horrible|broken|ugly|bad|terrible|outdated|"
                   r"antes y despu[ée]s|before and after)\b", re.I)


def e(s):
    """Escapa para HTML. En los textos (no en las direcciones) el apóstrofo sale tipográfico: it’s."""
    s = str(s)
    if not re.match(r"(https?:|mailto:|#)", s):
        s = re.sub(r"(?<=\w)'(?=\w|\s|$|[.,;:!?”])", "’", s)
    return html.escape(s, quote=True)


def imagen(ruta: Path, ancho=560):
    """Captura achicada a JPEG y recortada a la primera pantalla de un celular."""
    im = Image.open(ruta).convert("RGB")
    w, h = im.size
    alto = round(w * 760 / 390)
    if h > alto:
        im = im.crop((0, 0, w, alto))
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=74, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def imagen_ancha(ruta: Path, ancho=1400):
    """La primera pantalla de la demo en escritorio, a 16:10."""
    im = Image.open(ruta).convert("RGB")
    w, h = im.size
    alto = round(w * 10 / 16)
    if h > alto:
        im = im.crop((0, 0, w, alto))
    if im.width > ancho:
        im = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=72, optimize=True, progressive=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def plata(inst, mens, t, idioma):
    partes = []
    if inst:
        partes.append(f"USD {miles(inst, idioma)}")
    if mens:
        partes.append((f"{miles(mens, idioma)}/{t['mes']}" if inst else f"USD {miles(mens, idioma)}/{t['mes']}"))
    return " + ".join(partes)


def revisar(o, cat):
    """Errores que frenan y avisos que el ofertador tiene que mirar."""
    err, avisos = [], []
    idioma = o.get("idioma")
    if idioma not in ("es", "en"):
        err.append("idioma tiene que ser 'es' o 'en'")
    for k in ("marca", "titular", "bajada", "medido"):
        if not o.get(k):
            err.append(f"falta '{k}'")
    vimos, prop = o.get("vimos") or [], o.get("propuesta") or []
    if not 1 <= len(vimos) <= 3:
        err.append("'vimos' lleva de 1 a 3 hallazgos (solo fugas comprobadas)")
    if not 2 <= len(prop) <= 5:
        err.append("'propuesta' lleva de 2 a 5 líneas")
    for v in vimos:
        if not (isinstance(v, dict) and v.get("titulo") and v.get("dato")):
            err.append("cada hallazgo de 'vimos' lleva 'titulo' y 'dato'")
            break
    if o.get("medido"):
        try:
            date.fromisoformat(o["medido"])
        except ValueError:
            err.append("'medido' es la fecha de la radiografía, AAAA-MM-DD")
    if o.get("demo") and not str(o["demo"]).startswith("https://"):
        err.append("'demo' tiene que ser la URL https de la demo publicada")
    if err:
        return err, avisos
    textos = [o["titular"], o["bajada"]] + prop + [x for v in vimos for x in (v["titulo"], v["dato"])]
    junto = " \n ".join(textos)
    if len(o["titular"].split()) > 9:
        avisos.append("el titular tiene más de 9 palabras: acortalo")
    if len(o["bajada"].split()) > 42:
        avisos.append("la bajada tiene más de 42 palabras: acortala")
    for v in vimos:
        if len(v["dato"].split()) > 48:
            avisos.append(f"hallazgo largo (más de 48 palabras): {v['titulo']}")
    if idioma == "es" and VOSEO.search(junto):
        err.append("hay voseo en el texto para el cliente («%s»): la propuesta va de tú" % VOSEO.search(junto).group(0))
    if PROMESA.search(junto):
        err.append("el texto promete un resultado («%s»): Rama no garantiza reservas ni proyecta ingresos" % PROMESA.search(junto).group(0))
    if ACUSA.search(junto):
        avisos.append("suena a acusación («%s»): contá el hecho medido, «la web de hoy» y «la propuesta»" % ACUSA.search(junto).group(0))
    if re.search(r"\bIA\b|\bAI\b|funnel|embudo", o["titular"] + " " + o["bajada"]):
        avisos.append("el titular y la bajada hablan del resultado, no de la herramienta (sin «IA» ni «embudo»)")
    return err, avisos


def armar(caso: Path, cat=None):
    cat = cat or cargar_catalogo()
    ruta_oferta = caso / "oferta.json"
    o = leer_json(ruta_oferta)
    if not o:
        return {"ok": False, "caso": caso.name, "error": f"falta {ruta_oferta}: escribila con la skill ofertador"}
    resumen = leer_json(caso / "resumen.json") or {}
    o.setdefault("marca", resumen.get("marca"))
    if not o.get("demo") and (caso / "url.txt").exists():
        o["demo"] = (caso / "url.txt").read_text(encoding="utf-8").strip()
    if not o.get("demo"):
        return {"ok": False, "caso": caso.name, "error": "no hay demo publicada (url.txt): sin demo no hay propuesta"}
    err, avisos = revisar(o, cat)
    if err:
        return {"ok": False, "caso": caso.name, "error": "oferta.json no pasa la revisión", "detalle": err}
    p = precio(o, cat)
    if not p.get("ok"):
        return {"ok": False, "caso": caso.name, "error": p["error"]}

    idioma, t, cond, marca = o["idioma"], T[o["idioma"]], cat["condiciones"], cat["marca"]
    m = lambda n: miles(n, idioma)
    hoy = date.fromisoformat(o["fecha"]) if o.get("fecha") else hoy_panama()
    o.setdefault("fecha", hoy.isoformat())
    if not o.get("clave"):
        o["clave"] = secrets.token_hex(3)
    vale = hoy + timedelta(days=cond.get("validez_dias", 30))
    medido = fecha_larga(o["medido"], idioma)
    lugar = (o.get("lugar") or resumen.get("lugar") or "").lower()
    en_panama = "panam" in lugar
    confirmado = bool(cat.get("confirmado"))
    sw = "_sin_web" if o.get("sin_web") else ""  # la marca no tiene web: no se dice «entré a tu web»

    # capturas
    port = o.get("portada") or {}
    if not port and resumen.get("portada"):
        port = {"hoy": resumen["portada"].get("antes"), "propuesta": resumen["portada"].get("despues")}
    tel, faltan = [], []
    ancha = ""
    rel_ancha = port.get("ancha") or next((n for n in ("despues-escritorio.png", "despues-escritorio-recorrido-01.png")
                                           if (caso / n).exists()), None)
    if rel_ancha:
        if not (caso / rel_ancha).exists():
            return {"ok": False, "caso": caso.name, "error": "capturas que no están en la carpeta del caso", "imagenes": [rel_ancha]}
        ancha = (f'<div class="w ancho"><a class="ancha" href="{e(o["demo"])}" target="_blank" rel="noopener">'
                 f'<img src="{imagen_ancha(caso / rel_ancha)}" alt="{e(t["prop"])}" decoding="async"></a>'
                 f'<p class="mono">{e(t["ancha"])}</p></div>')
    for clave, clase, epi in (("hoy", "hoy", port.get("hoy_epigrafe") or t["hoy"]),
                              ("propuesta", "prop", port.get("propuesta_epigrafe") or t["prop"])):
        rel = port.get(clave)
        if not rel:
            continue
        f = caso / rel
        if not f.exists():
            faltan.append(rel)
            continue
        tel.append(f'<figure class="{clase}"><div class="p"><img src="{imagen(f)}" alt="{e(epi)}" decoding="async"></div>'
                   f'<figcaption class="mono">{e(epi)}</figcaption></figure>')
    if faltan:
        return {"ok": False, "caso": caso.name, "error": "capturas que no están en la carpeta del caso", "imagenes": faltan}
    telefonos = ""
    if tel:
        estilo = "" if len(tel) == 2 else ' style="grid-template-columns:minmax(0,260px)"'
        telefonos = f'<div class="tel"{estilo}>{"".join(tel)}</div>'

    vimos = "".join(
        f'<div class="fila"><h3>{e(v["titulo"])}</h3><p>{e(v["dato"])}</p>'
        + (f'<span class="mono">{e(v["fuente"])}</span>' if v.get("fuente") else "") + "</div>"
        for v in o["vimos"])
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    sis = cat["sistema"]
    incluye = list(sis["incluye"][idioma])
    mensual = list(sis["mensual_incluye"][idioma])
    nombres_inc = []
    for cid in o.get("incluidos", []):
        c = cat["complementos"][cid]
        incluye.append(f'{c["nombre"][idioma]}: {c["detalle"][idioma][0].lower()}{c["detalle"][idioma][1:]}')
        nombres_inc.append(c["nombre"][idioma][0].lower() + c["nombre"][idioma][1:])

    condiciones = [t["mitades"].format(sena=m(p["sena"]), saldo=m(p["saldo"])),
                   t["permanencia"].format(aviso=cond.get("aviso_dias", 30))]
    if nombres_inc:
        condiciones.append(t["ya_incluye"].format(lista=", ".join(nombres_inc)))
    condiciones.append(t["moneda"])

    extras = ""
    if o.get("opcionales"):
        filas = ""
        for cid in o["opcionales"]:
            c = cat["complementos"][cid]
            sin = c.get("instalacion") is None or c.get("mensual") is None
            valor = t["aparte"] if sin else plata(c["instalacion"], c["mensual"], t, idioma)
            filas += f'<tr><td>{e(c["nombre"][idioma])}<span>{e(c["detalle"][idioma])}</span></td><td>{e(valor)}</td></tr>'
        extras = f'<div class="extra"><h3>{e(t["extras"])}</h3><table>{filas}</table></div>'

    semanas = SEMANAS[idioma].get(cond.get("entrega_semanas", 3), f'{cond.get("entrega_semanas")} semanas')
    pasos_txt = [t["p1"], (t["p2"].format(sena=m(p["sena"])), t["p2_pa"] if en_panama else t["p2_ext"]), t["p3"],
                 (t["p4"][0].format(semanas=semanas), t["p4"][1]), t["p5"]]
    pasos = "".join(f"<li><div><b>{e(a)}</b><span>{e(b)}</span></div></li>" for a, b in pasos_txt)

    pr = cat.get("prueba") or {}
    quien = f'<p>{e(t["quien_txt"])}</p>'
    if pr.get(idioma):
        dominio = re.sub(r"^https?://(www\.)?", "", pr["url"]).rstrip("/")
        quien += (f'<p>{e(pr[idioma])} <a href="{e(pr["url"])}" target="_blank" rel="noopener">'
                  f'{e(t["ver"].format(dominio=dominio))}</a></p>')
    ig = f'https://www.instagram.com/{marca["instagram"]}/'
    quien += f'<p><a href="{e(ig)}" target="_blank" rel="noopener">Instagram: @{e(marca["instagram"])}</a></p>'

    preguntas = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in cat["preguntas"][idioma])

    botones = ""
    if marca.get("whatsapp"):
        wa = f'https://wa.me/{marca["whatsapp"]}?text={quote(t["wa_texto"].format(marca=o["marca"]))}'
        botones += f'<a class="btn p" href="{e(wa)}" target="_blank" rel="noopener">{e(t["wa"])}</a>'
    botones += (f'<a class="btn {"s" if botones else "p"}" href="https://ig.me/m/{e(marca["instagram"])}" '
                f'target="_blank" rel="noopener">{e(t["ig"])}</a>')

    pie = (f'<p>{e(t["pie" + sw].format(marca=o["marca"], medido=medido))}</p>'
           f'<p><a href="{e(marca["web"])}" target="_blank" rel="noopener">{e(re.sub(r"^https?://", "", marca["web"]))}</a></p>')
    borrador = "" if confirmado else ('<div class="borrador">BORRADOR · Precios sin confirmar por Rama. No enviar al cliente.</div>')

    campos = {
        "__LANG__": idioma,
        "__TITLE__": e(t["title"].format(marca=o["marca"])),
        "__DESC__": e(o["bajada"]),
        "__BORRADOR__": borrador,
        "__WEB__": e(marca["web"]),
        "__FECHA__": f'{e(fecha_larga(hoy, idioma))}<br>{e(t["vale"].format(fecha=fecha_larga(vale, idioma)))}',
        "__PARA__": e(t["para"].format(marca=o["marca"])),
        "__TITULAR__": e(o["titular"]),
        "__BAJADA__": e(o["bajada"]),
        "__DEMO__": e(o["demo"]),
        "__T_ABRIR_DEMO__": e(t["abrir_demo"]),
        "__T_VER_INVERSION__": e(t["ver_inversion"]),
        "__TELEFONOS__": telefonos,
        "__T_VIMOS__": e(t["vimos"]),
        "__T_VIMOS_SUB__": e(t["vimos_sub" + sw].format(medido=medido)),
        "__VIMOS__": vimos,
        "__T_CAMBIA__": e(t["cambia"]),
        "__T_CAMBIA_SUB__": e(t["cambia_sub"]),
        "__DEMO_ANCHA__": ancha,
        "__PROPUESTA__": li(o["propuesta"]),
        "__T_INCLUYE__": e(t["incluye"]),
        "__T_UNA_VEZ__": e(t["una_vez"]),
        "__T_CADA_MES__": e(t["cada_mes"]),
        "__INCLUYE__": li(incluye),
        "__MENSUAL__": li(mensual),
        "__T_INVERSION__": e(t["inversion"]),
        "__MONEDA__": e(p["moneda"]),
        "__INSTALACION__": e(m(p["instalacion"])),
        "__MENSUALIDAD__": e(m(p["mensual"])),
        "__T_NUM_UNA_VEZ__": e(t["num_una_vez"]),
        "__T_NUM_MES__": e(t["num_mes"]),
        "__CONDICIONES__": "".join(f"<p>{e(c)}</p>" for c in condiciones),
        "__EXTRAS__": extras,
        "__T_PASOS__": e(t["pasos"]),
        "__PASOS__": pasos,
        "__T_QUIEN__": e(t["quien"]),
        "__QUIEN__": quien,
        "__T_PREGUNTAS__": e(t["preguntas"]),
        "__PREGUNTAS__": preguntas,
        "__T_CIERRE__": e(t["cierre"]),
        "__T_CIERRE_SUB__": e(t["cierre_sub"]),
        "__BOTONES_CIERRE__": botones,
        "__PIE__": pie,
        "__BARRA__": e(plata(p["instalacion"], p["mensual"], t, idioma)),
        "__T_EMPEZAR__": e(t["empezar"]),
    }
    pagina = PLANTILLA.read_text(encoding="utf-8")
    for k, v in campos.items():
        pagina = pagina.replace(k, v)
    sobran = sorted(set(re.findall(r"__[A-Z_0-9]+__", pagina)))
    if sobran:
        return {"ok": False, "caso": caso.name, "error": "quedaron campos sin llenar en la plantilla", "campos": sobran}

    salida = caso / "propuesta.html"
    salida.write_text(pagina, encoding="utf-8")
    escribir_json(ruta_oferta, o)
    carpeta = f'{caso.name}-{o["clave"]}'
    publicada = None
    propias = re.compile(r"^%s-[0-9a-f]{6}$" % re.escape(caso.name))  # solo las carpetas de ESTE caso
    for vieja in SITIO.iterdir() if SITIO.exists() else []:
        if vieja.is_dir() and propias.match(vieja.name) and (vieja.name != carpeta or not confirmado):
            for f in vieja.iterdir():
                f.unlink()
            vieja.rmdir()
    if confirmado:
        destino = SITIO / carpeta
        destino.mkdir(parents=True, exist_ok=True)
        (destino / "index.html").write_text(pagina, encoding="utf-8")
        publicada = str((destino / "index.html").relative_to(RAIZ))
    return {"ok": True, "caso": caso.name, "salida": str(salida.relative_to(RAIZ)), "borrador": not confirmado,
            "idioma": idioma, "kb": round(len(pagina.encode()) / 1024),
            "precio": {k: p[k] for k in ("instalacion", "mensual", "sena", "saldo")},
            "ruta_publica": f"/{carpeta}/" if confirmado else None, "en_sitio": publicada, "avisos": avisos}


def main():
    if len(sys.argv) != 2:
        salir({"ok": False, "error": "uso: propuesta.py casos/<slug>  |  propuesta.py --todas"}, 2)
    if sys.argv[1] == "--todas":
        cat = cargar_catalogo()
        res = [armar(c, cat) for c in casos_cerrados() if (c / "oferta.json").exists()]
        salir({"ok": bool(res) and all(r.get("ok") for r in res), "borrador": not cat.get("confirmado"),
               "hechas": [r["caso"] for r in res if r.get("ok")],
               "con_avisos": {r["caso"]: r["avisos"] for r in res if r.get("avisos")},
               "errores": {r["caso"]: r.get("detalle") or r.get("error") for r in res if not r.get("ok")}})
    salir(armar(carpeta_caso(sys.argv[1])))


if __name__ == "__main__":
    main()
