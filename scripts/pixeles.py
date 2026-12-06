#!/usr/bin/env python3
"""Medición y botones de una web (renderizada en móvil).

Uso:
  pixeles.py "<url>" [--nombre "<marca>"] [--salida archivo.json]

Detecta: píxel de Meta, GA4, Google Tag Manager, links con UTM, a dónde
llevan los botones principales, si hay botón de acción en la primera pantalla
(móvil), links de WhatsApp (con o sin texto precargado), redes sociales, y
arma los enlaces a la Biblioteca de anuncios de Meta y al Centro de
transparencia de anuncios de Google. No hace clic en nada.
"""
import argparse
import json
import os
import re
from urllib.parse import parse_qs, quote_plus, urlparse

from _comun import MOVIL, a_url, lanzar_chromium, salir

PALABRAS_ACCION = re.compile(
    r"reserv|book|cotiz|quote|whats|escrib|contact|consult|disponib|availab|check.?in|"
    r"agend|schedule|compr|buy|tour|inscrib|sign.?up|llam|call|ver precio|see price|rates|tarifas|enquir|inquir",
    re.I,
)

DESTINOS = [
    ("whatsapp", r"wa\.me|whatsapp\.com|^whatsapp:"),
    ("booking", r"booking\.com"),
    ("airbnb", r"airbnb\."),
    ("expedia", r"expedia\.|hotels\.com|vrbo\."),
    ("tripadvisor", r"tripadvisor\."),
    ("motor_de_reservas", r"cloudbeds|sirvoy|littlehotelier|siteminder|thebookingbutton|reservhotel|beds24|"
                          r"lodgify|checkfront|fareharbor|rezdy|bokun|peek\.com|smoobu|guesty|hostaway|"
                          r"mews\.com|synxis|simplebooking|bookingengine|direct-book|ownerrez|hostfully"),
    ("instagram", r"instagram\.com"),
    ("facebook", r"facebook\.com|fb\.me|m\.me"),
    ("telefono", r"^tel:"),
    ("correo", r"^mailto:"),
    ("formulario_externo", r"forms\.gle|typeform|jotform|google\.com/forms|tally\.so"),
]

JS_RECOGER = r"""
() => {
  const altoVista = window.innerHeight;
  const out = [];
  for (const el of document.querySelectorAll('a[href], button, [role="button"], input[type="submit"]')) {
    const r = el.getBoundingClientRect();
    const cs = getComputedStyle(el);
    const visible = r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && parseFloat(cs.opacity || '1') > 0.05;
    const texto = (el.innerText || el.value || el.getAttribute('aria-label') || el.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 80);
    const clase = (typeof el.className === 'string' ? el.className : '') + ' ' + (el.id || '');
    out.push({
      etiqueta: el.tagName.toLowerCase(),
      texto,
      href: el.getAttribute('href') ? el.href || el.getAttribute('href') : null,
      parece_boton: el.tagName !== 'A' || /btn|button|boton|cta|book|reserv/i.test(clase),
      visible,
      primera_pantalla: visible && r.top < altoVista && r.bottom > 0 && (r.top + window.scrollY) < altoVista,
      y_px: Math.round(r.top + window.scrollY),
      area: Math.round(r.width * r.height),
    });
  }
  return {
    elementos: out,
    html: document.documentElement.outerHTML,
    titulo: document.title,
    idioma: document.documentElement.lang || null,
  };
}
"""


def tipo_destino(href, dominio_propio):
    if not href:
        return "sin_link"
    h = href.lower()
    for nombre, patron in DESTINOS:
        if re.search(patron, h):
            return nombre
    if h.startswith("#") or h.startswith("javascript:"):
        return "misma_pagina"
    dom = urlparse(h).netloc.replace("www.", "")
    if not dom or (dominio_propio and dom.endswith(dominio_propio)):
        return "interno"
    return "externo:" + dom


def whatsapp_info(href):
    u = urlparse(href)
    q = parse_qs(u.query)
    texto = (q.get("text") or [""])[0].strip()
    numero = (q.get("phone") or [""])[0] or u.path.strip("/").split("/")[0]
    return {"href": href[:300], "numero": re.sub(r"\D", "", numero) or None,
            "con_texto": bool(texto), "texto": texto[:200] or None}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url")
    p.add_argument("--nombre", default=None, help="nombre de la marca (para la Biblioteca de anuncios)")
    p.add_argument("--salida", default=None, help="archivo JSON donde guardar el resultado")
    a = p.parse_args()

    url = a_url(a.url)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        salir({"ok": False, "error": "falta playwright: pip install -r scripts/requirements.txt"})

    peticiones = []
    with sync_playwright() as pw:
        try:
            nav = lanzar_chromium(pw)
        except Exception as e:
            salir({"ok": False, "error": str(e)})
        ctx = nav.new_context(**MOVIL, locale="es-ES")
        page = ctx.new_page()
        page.on("request", lambda r: peticiones.append(r.url))
        try:
            resp = page.goto(url, wait_until="load", timeout=45000)
        except Exception:
            try:
                resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
            except Exception as e:
                nav.close()
                salir({"ok": False, "url": url, "error": f"no cargó: {e}".splitlines()[0]})
        try:
            page.wait_for_load_state("networkidle", timeout=8000)
        except Exception:
            pass
        page.wait_for_timeout(1500)
        datos = page.evaluate(JS_RECOGER)
        url_final = page.url
        estado_http = resp.status if resp else None
        nav.close()

    html = datos["html"]
    todo = html + "\n" + "\n".join(peticiones)
    dominio = urlparse(url_final).netloc.replace("www.", "")

    # Medición
    meta_ids = sorted(set(re.findall(r"fbq\(\s*['\"]init['\"]\s*,\s*['\"](\d{6,20})", html))
                      | set(re.findall(r"facebook\.com/tr/?\?[^\"' ]*?\bid=(\d{6,20})", todo)))
    meta = bool(meta_ids) or bool(re.search(r"connect\.facebook\.net/[^\"' ]*/fbevents\.js|fbq\(", todo))
    ga4_ids = sorted(set(re.findall(r"\b(G-[A-Z0-9]{6,12})\b", todo)))
    ga4 = bool(ga4_ids) or "google-analytics.com/g/collect" in todo
    gtm_ids = sorted(set(re.findall(r"\b(GTM-[A-Z0-9]{4,10})\b", todo)))
    ua_ids = sorted(set(re.findall(r"\b(UA-\d{4,10}-\d{1,3})\b", todo)))

    # Links y botones
    elementos = datos["elementos"]
    links = [e for e in elementos if e.get("href")]
    utm = sorted({e["href"][:300] for e in links if "utm_" in e["href"].lower()})

    whatsapp, vistos_wa = [], set()
    for e in links:
        if re.search(r"wa\.me|whatsapp\.com|^whatsapp:", e["href"], re.I) and e["href"] not in vistos_wa:
            vistos_wa.add(e["href"])
            info = whatsapp_info(e["href"])
            info["texto_boton"] = e["texto"]
            whatsapp.append(info)

    def es_accion(e):
        destino = tipo_destino(e.get("href"), dominio)
        return e["visible"] and (
            PALABRAS_ACCION.search(e["texto"] or "")
            or destino in ("whatsapp", "booking", "airbnb", "expedia", "motor_de_reservas", "telefono")
        )

    principales, vistos = [], set()
    for e in sorted(elementos, key=lambda x: (not x["primera_pantalla"], x["y_px"])):
        if not es_accion(e):
            continue
        clave = (e["texto"].lower(), e.get("href"))
        if clave in vistos:
            continue
        vistos.add(clave)
        principales.append({
            "texto": e["texto"],
            "href": (e.get("href") or "")[:300] or None,
            "destino": tipo_destino(e.get("href"), dominio),
            "primera_pantalla": e["primera_pantalla"],
            "y_px": e["y_px"],
        })
    principales = principales[:15]
    en_primera = [b for b in principales if b["primera_pantalla"]]

    redes = {}
    for e in links:
        t = tipo_destino(e["href"], dominio)
        if t in ("instagram", "facebook") and t not in redes:
            redes[t] = e["href"][:300]
    for t, pat in (("tiktok", r"tiktok\.com/@[\w.]+"), ("youtube", r"youtube\.com/(?:@|channel/|c/)[\w.-]+")):
        m = re.search(r"https?://(?:www\.)?" + pat, html)
        if m:
            redes[t] = m.group(0)

    consulta_meta = a.nombre or dominio
    enlaces = {
        "biblioteca_anuncios_meta": (
            "https://www.facebook.com/ads/library/?active_status=all&ad_type=all&country=ALL"
            f"&media_type=all&q={quote_plus(consulta_meta)}&search_type=keyword_unordered"
        ),
        "transparencia_anuncios_google": f"https://adstransparency.google.com/?region=anywhere&domain={dominio}",
    }

    resultado = {
        "ok": True,
        "url": url,
        "url_final": url_final,
        "estado_http": estado_http,
        "nombre": a.nombre,
        "titulo": datos["titulo"],
        "idioma_html": datos["idioma"],
        "medicion": {
            "pixel_meta": meta, "pixel_meta_ids": meta_ids,
            "ga4": ga4, "ga4_ids": ga4_ids,
            "gtm": bool(gtm_ids), "gtm_ids": gtm_ids,
            "universal_analytics_ids": ua_ids,
        },
        "links_con_utm": utm[:30],
        "botones_principales": principales,
        "primera_pantalla": {
            "dispositivo": "movil",
            "hay_boton_de_accion": bool(en_primera),
            "botones": [b["texto"] for b in en_primera][:5],
        },
        "whatsapp": {
            "hay": bool(whatsapp),
            "alguno_con_texto": any(w["con_texto"] for w in whatsapp),
            "links": whatsapp[:10],
        },
        "redes": redes,
        "enlaces": enlaces,
        "nota": "Medición vista desde el navegador sin aceptar cookies: si la web carga los píxeles solo tras el consentimiento, puede dar falso 'no'.",
    }

    if a.salida:
        os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
        with open(a.salida, "w", encoding="utf-8") as f:
            json.dump(resultado, f, ensure_ascii=False, indent=2)
        resultado["salida"] = a.salida
    salir(resultado)


if __name__ == "__main__":
    main()
