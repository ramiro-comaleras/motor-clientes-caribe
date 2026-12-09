#!/usr/bin/env python3
"""Chequeo de una demo contra los errores que ya cometimos. Corre antes del director de arte y antes de publicar.

Uso:  python3 scripts/chequeo.py casos/<slug> [--url https://...]   (sin --url revisa el index.html local)

Abre la demo en CELU (390 px) y en PC (1440 px), en ESPAÑOL y en INGLÉS (4 pasadas), baja toda la
página y mide. Cada chequeo sale de un error real (ver "De dónde sale cada regla" en
.claude/skills/arquitecto/estandar-rama.md, sección 9). `ok` es false si hay algún `error`;
los `avisos` hay que mirarlos y resolverlos o justificarlos en diseno.md.
No reemplaza al director de arte: lo que es de ojo (¿la imagen muestra lo que vende?, ¿se lee el
texto sobre la foto?) no lo puede medir un script.
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _comun import lanzar_chromium, a_url  # noqa: E402

VOSEO = re.compile(r"\b(vos|ten[ée]s|quer[ée]s|pod[ée]s|sabés|hacés|decís|mirá|andá|tocá|elegí|fijate|escribime|escribinos|avisame|"
                   r"contanos|reservá|consultá|conocé|descubrí|viví|vení|pedí|llamanos|buscá|disfrutá|escribí|mandanos)\b", re.I)

MEDIR = r"""
async () => {
  const de = document.documentElement, alto = de.scrollHeight;
  for (let y = 0; y < alto; y += Math.round(innerHeight * .8)) { scrollTo(0, y); await new Promise(r => setTimeout(r, 110)); }
  scrollTo(0, alto); await new Promise(r => setTimeout(r, 1800));
  const vw = de.clientWidth;
  const desborde = Math.max(de.scrollWidth, document.body.scrollWidth) - vw;
  const culpables = [];
  if (desborde > 1) document.querySelectorAll('body *').forEach(e => {
    const r = e.getBoundingClientRect(); const cs = getComputedStyle(e);
    if (r.right > vw + 2 && r.width > 0 && cs.display !== 'none' && cs.position !== 'fixed' && !e.children.length) {
      for (let a = e.parentElement; a && a !== document.body; a = a.parentElement) { if (getComputedStyle(a).overflowX !== 'visible') return; }
      culpables.push((e.textContent || e.tagName).trim().slice(0, 50) + ' (sobra ' + Math.round(r.right - vw) + ' px)');
    }});
  function opac(el){let o=1;for(let n=el;n&&n.nodeType===1;n=n.parentElement){const c=getComputedStyle(n);if(c.display==='none'||c.visibility==='hidden')return -1;o*=parseFloat(c.opacity)}return o}
  const invisibles = [];
  document.querySelectorAll('h1,h2,h3,p,li,img,a,button,figure,article').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > 4 && r.height > 4) { const o = opac(e); if (o >= 0 && o < .05) invisibles.push((e.alt || e.textContent || e.tagName).trim().slice(0, 40)); } });
  const estiradas = [];
  document.querySelectorAll('img').forEach(i => { const r = i.getBoundingClientRect(); if (i.naturalWidth && r.width > 320 && r.width > i.naturalWidth * 1.15) estiradas.push((i.getAttribute('src') || '').split('/').pop().slice(0, 50) + ' ' + i.naturalWidth + ' px mostrada a ' + Math.round(r.width)); });
  const rotas = [...document.querySelectorAll('img')].filter(i => i.complete && !i.naturalWidth && getComputedStyle(i).display !== 'none').map(i => (i.getAttribute('src') || '').slice(0, 70));
  const h1 = document.querySelector('h1'); let marca = null;
  if (h1) { const r = h1.getBoundingClientRect(); const logo = h1.querySelector('img,svg') || (h1.closest('section') || document).querySelector('img[class*=logo],img[alt*=logo i],svg[class*=logo]');
    marca = { texto: h1.textContent.trim().slice(0, 60), px: Math.round(parseFloat(getComputedStyle(h1).fontSize)), ancho_logo: logo ? Math.round(logo.getBoundingClientRect().width) : 0 }; }
  const chicos = innerWidth < 500 ? [...document.querySelectorAll('a.boton,button.boton,.barra a')].filter(b => { const r = b.getBoundingClientRect(); return r.width > 0 && r.height < 40; }).map(b => b.textContent.trim().slice(0, 30)).slice(0, 5) : [];
  scrollTo(0, 0);
  return { desborde_px: Math.max(0, Math.round(desborde)), culpables: culpables.slice(0, 6), invisibles: [...new Set(invisibles)].slice(0, 8), estiradas: [...new Set(estiradas)].slice(0, 8), rotas: rotas.slice(0, 8), marca, botones_bajos: chicos, idioma: de.lang };
}
"""


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(json.dumps({"ok": False, "error": "uso: chequeo.py casos/<slug> [--url https://...]"})); sys.exit(1)
    caso = args[0].rstrip("/")
    index = os.path.join(caso, "index.html")
    if not os.path.isfile(index):
        print(json.dumps({"ok": False, "error": "no existe " + index})); sys.exit(1)
    destino = sys.argv[sys.argv.index("--url") + 1] if "--url" in sys.argv else a_url(index)
    h = open(index, encoding="utf-8").read()
    cuerpo = re.sub(r"<script.*?</script>|<style.*?</style>|<!--.*?-->", " ", h, flags=re.S)
    errores, avisos = [], []

    # --- lo que se lee en el archivo ---
    if "Propuesta para" not in cuerpo:
        errores.append("falta la franja «Propuesta para <marca> · Rama Lab» (regla 5)")
    es = " ".join(re.findall(r'data-lang="es"[^>]*>(.*?)</', cuerpo, re.S) + re.findall(r'data-es="([^"]*)"', cuerpo))
    if not es and re.search(r'<html[^>]*lang="es', h):
        es = re.sub(r"<[^>]+>", " ", cuerpo)
    m = VOSEO.search(re.sub(r"<[^>]+>", " ", es))
    if m:
        errores.append(f"voseo en el texto en español («{m.group(0)}»): Panamá y Costa Rica van de tú o de usted")
    bilingue = bool(es) and ('data-lang="en"' in cuerpo or "data-en=" in cuerpo)
    if not bilingue:
        avisos.append("no es bilingüe EN/ES: si el público mezcla turistas y locales, va con selector")
    fotos = re.findall(r'<img[^>]*\ssrc="([^"]+)"', cuerpo)
    # el logo puede ir dos veces (chico en el encabezado y grande en el hero): no cuenta como repetida
    rep = sorted({f for f in fotos if fotos.count(f) > 1 and "logo" not in f.split("/")[-1].lower()})
    if rep:
        errores.append("fotos repetidas: " + ", ".join(r.split("/")[-1] for r in rep[:6]))
    if "output=embed" not in h and "maps/embed" not in h:
        avisos.append("sin mapa de Google embebido (maps?q=<marca>&output=embed) con la dirección en texto oscuro")
    if "<!-- movimiento:inicio -->" not in h:
        errores.append("sin el movimiento de Rama Lab: python3 scripts/animar.py " + caso)
    if "prefers-reduced-motion" not in h:
        errores.append("la animación no se apaga con prefers-reduced-motion")
    if not os.path.isfile(os.path.join(caso, "admin.html")) or "admin.html" not in h:
        errores.append("sin panel del dueño enlazado: python3 scripts/admin.py " + caso)
    if re.search(r"account suspended|lorem ipsum|cuenta suspendida", cuerpo, re.I):
        errores.append("la demo dice «cuenta suspendida» o trae texto de relleno")
    if re.search(r">\s*(Consultar|Ask)\s*<", cuerpo) and re.search(r"habitaci|suite|room", cuerpo, re.I):
        avisos.append("hay un botón que dice solo «Consultar»: en habitaciones va «Ver precio»")
    if re.search(r"te lo confirmamos por WhatsApp|confirm (it|the price) (on|by) WhatsApp", cuerpo, re.I):
        avisos.append("hay precios sin publicar («te lo confirmamos por WhatsApp»): pedírselos al cliente y anotarlo en diseno.md")
    dis = os.path.join(caso, "diseno.md")
    if not os.path.isfile(dis):
        errores.append("falta diseno.md")
    elif not re.search(r"de dónde sale|fuente", open(dis, encoding="utf-8").read(), re.I):
        avisos.append("diseno.md no dice de dónde sale cada dato y cada foto")

    mm = re.search(r"Propuesta para ([^·<]+)·", cuerpo)
    marca_palabras = [w.lower() for w in re.findall(r"\w{4,}", mm.group(1))][:2] if mm else []

    # --- lo que se ve: celu y PC, español e inglés ---
    pasadas = {}
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        nav = lanzar_chromium(pw)
        for nombre, vista, movil in (("celu", {"width": 390, "height": 844}, True), ("pc", {"width": 1440, "height": 900}, False)):
            for idioma in (("es-PA", "en-US") if bilingue else ("es-PA",)):
                ctx = nav.new_context(viewport=vista, is_mobile=movil, has_touch=movil, locale=idioma, device_scale_factor=1)
                pag = ctx.new_page()
                consola = []
                pag.on("console", lambda msg: consola.append(msg.text[:120]) if msg.type == "error" else None)
                pag.on("pageerror", lambda e: consola.append(str(e)[:120]))
                clave = f"{nombre}-{idioma[:2]}"
                try:
                    pag.goto(destino, wait_until="load", timeout=60000)
                    pag.wait_for_timeout(1200)
                    r = pag.evaluate(MEDIR)
                except Exception as e:  # noqa: BLE001
                    errores.append(f"{clave}: no se pudo abrir ({str(e)[:100]})")
                    ctx.close()
                    continue
                consola = [c for c in consola if "favicon" not in c and "ERR_BLOCKED" not in c]
                r["errores_consola"] = consola[:5]
                pasadas[clave] = r
                if bilingue and r["idioma"][:2] != idioma[:2]:
                    avisos.append(f"{clave}: el navegador está en «{idioma[:2]}» y la demo abrió en «{r['idioma']}»")
                if r["desborde_px"] > 1:
                    errores.append(f"{clave}: la página se desborda {r['desborde_px']} px a lo ancho: " + "; ".join(r["culpables"][:3]))
                if r["invisibles"]:
                    errores.append(f"{clave}: contenido que nunca aparece: " + "; ".join(r["invisibles"][:4]))
                if r["rotas"]:
                    errores.append(f"{clave}: fotos que no cargan: " + "; ".join(r["rotas"][:4]))
                if r["estiradas"]:
                    avisos.append(f"{clave}: fotos más grandes que su tamaño real: " + "; ".join(r["estiradas"][:4]))
                if consola:
                    avisos.append(f"{clave}: errores de consola: " + "; ".join(consola[:2]))
                if r["botones_bajos"]:
                    avisos.append(f"{clave}: botones de menos de 40 px de alto: " + ", ".join(r["botones_bajos"]))
                mk = r["marca"]
                if not mk:
                    errores.append(f"{clave}: no hay h1")
                elif marca_palabras and mk["ancho_logo"] < (150 if movil else 220) and not any(p in mk["texto"].lower() for p in marca_palabras):
                    errores.append(f"{clave}: el h1 del hero no nombra a la marca («{mk['texto'][:40]}») y no hay logo grande: la marca tiene que ser protagonista")
                elif mk["px"] < (34 if movil else 48) and mk["ancho_logo"] < (150 if movil else 220):
                    errores.append(f"{clave}: la marca no es protagonista en el hero (h1 de {mk['px']} px y sin logo grande)")
                ctx.close()
        nav.close()
    print(json.dumps({"ok": not errores, "caso": caso, "revisado": destino, "errores": errores, "avisos": avisos, "pasadas": pasadas}, ensure_ascii=False, indent=2))
    sys.exit(0 if not errores else 1)


if __name__ == "__main__":
    main()
