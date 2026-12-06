#!/usr/bin/env python3
"""Capturas de una web o de un archivo local, en móvil o escritorio.

Uso:
  captura.py <url|archivo> <salida.png> [movil] [completa] [recorrido]

- movil:     iPhone (390x844, x2). Sin esto, escritorio (1440x900).
- completa:  captura de la página entera en vez de la primera pantalla.
- recorrido: además, un fotograma por pantalla de scroll:
             <salida>-recorrido-01.png, -02.png, ...

Devuelve JSON con: scroll_horizontal_px, errores_consola,
invisibles_tras_scroll, imagenes (pixeladas y pequeñas) y los archivos.
"""
import os
import sys

from _comun import ESCRITORIO, MOVIL, a_url, lanzar_chromium, salir

MAX_FOTOGRAMAS = 25

JS_MEDIR = r"""
() => {
  const de = document.documentElement;
  const anchoVista = de.clientWidth || window.innerWidth;
  const scrollH = Math.max(0, Math.max(de.scrollWidth, document.body ? document.body.scrollWidth : 0) - anchoVista);

  function opacidadEfectiva(el) {
    let o = 1;
    for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
      const cs = getComputedStyle(n);
      if (cs.display === 'none') return -1;
      o *= parseFloat(cs.opacity || '1');
    }
    return o;
  }
  function describir(el) {
    let d = el.tagName.toLowerCase();
    if (el.id) d += '#' + el.id;
    const c = (typeof el.className === 'string' ? el.className : '').trim().split(/\s+/).filter(Boolean).slice(0, 2);
    if (c.length) d += '.' + c.join('.');
    return d;
  }

  const invisibles = [];
  const candidatos = document.querySelectorAll('h1,h2,h3,h4,h5,h6,p,li,a,button,img,video,picture,section,figure,blockquote');
  for (const el of candidatos) {
    if (el.closest('[aria-hidden="true"]')) continue;
    const r = el.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) continue;
    const tieneContenido = ['IMG','VIDEO','PICTURE'].includes(el.tagName) || (el.innerText || '').trim().length > 0;
    if (!tieneContenido) continue;
    const cs = getComputedStyle(el);
    const op = opacidadEfectiva(el);
    if (op === -1) continue;
    if (cs.visibility === 'hidden' || op < 0.1) {
      invisibles.push({
        elemento: describir(el),
        texto: (el.innerText || el.getAttribute('alt') || el.getAttribute('src') || '').trim().slice(0, 80),
        opacidad: Math.round(op * 100) / 100,
        visibility: cs.visibility,
        y_px: Math.round(r.top + window.scrollY),
      });
      if (invisibles.length >= 30) break;
    }
  }

  const pixeladas = [], pequenas = [];
  let total = 0;
  for (const img of document.images) {
    const r = img.getBoundingClientRect();
    if (r.width < 40 || r.height < 40 || !img.naturalWidth) continue;
    if (opacidadEfectiva(img) <= 0) continue;
    // Los SVG son vectores: no se pixelan ni quedan chicos.
    if (/\.svg(\?|#|$)/i.test(img.currentSrc || img.src || '')) continue;
    total++;
    const info = {
      src: (img.currentSrc || img.src || '').slice(0, 300),
      natural: img.naturalWidth + 'x' + img.naturalHeight,
      mostrada: Math.round(r.width) + 'x' + Math.round(r.height),
    };
    if (img.naturalWidth < r.width * 0.9 || img.naturalHeight < r.height * 0.9) pixeladas.push(info);
    else if (img.naturalWidth < 800 && r.width >= anchoVista * 0.5) pequenas.push(info);
  }

  return {
    scroll_horizontal_px: Math.round(scrollH),
    alto_pagina_px: Math.round(Math.max(de.scrollHeight, document.body ? document.body.scrollHeight : 0)),
    invisibles_tras_scroll: invisibles,
    imagenes: { total_medidas: total, pixeladas: pixeladas.slice(0, 30), pequenas: pequenas.slice(0, 30) },
  };
}
"""


def main():
    args = sys.argv[1:]
    opciones = {a for a in args if a in ("movil", "completa", "recorrido")}
    posicionales = [a for a in args if a not in opciones]
    if len(posicionales) != 2:
        salir({"ok": False, "error": "uso: captura.py <url|archivo> <salida.png> [movil] [completa] [recorrido]"}, 2)
    objetivo, salida = posicionales
    url = a_url(objetivo)
    movil = "movil" in opciones
    perfil = MOVIL if movil else ESCRITORIO

    carpeta = os.path.dirname(os.path.abspath(salida))
    os.makedirs(carpeta, exist_ok=True)
    base, ext = os.path.splitext(salida)
    ext = ext or ".png"

    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        salir({"ok": False, "error": "falta playwright: pip install -r scripts/requirements.txt"})

    errores_consola = []
    recursos_fallidos = []
    with sync_playwright() as pw:
        try:
            nav = lanzar_chromium(pw)
        except Exception as e:
            salir({"ok": False, "error": str(e)})
        ctx = nav.new_context(**perfil, locale="es-ES")
        page = ctx.new_page()
        page.on("console", lambda m: errores_consola.append(m.text[:300]) if m.type == "error" else None)
        page.on("pageerror", lambda e: errores_consola.append(("pageerror: " + str(e))[:300]))
        page.on("requestfailed", lambda r: recursos_fallidos.append(r.url[:200]))

        try:
            resp = page.goto(url, wait_until="load", timeout=45000)
        except Exception:
            try:
                resp = page.goto(url, wait_until="domcontentloaded", timeout=45000)
            except Exception as e:
                nav.close()
                salir({"ok": False, "url": url, "error": f"no cargó: {e}".splitlines()[0]})
        try:
            page.wait_for_load_state("networkidle", timeout=6000)
        except Exception:
            pass
        page.wait_for_timeout(800)
        estado_http = resp.status if resp else None
        url_final = page.url

        # Primera pantalla (o completa) antes de scrollear.
        archivos = []
        if "completa" not in opciones:
            page.screenshot(path=salida)
            archivos.append(salida)

        # Recorrer la página: dispara lazy-load y animaciones de entrada.
        alto_vista = perfil["viewport"]["height"]
        alto = page.evaluate("() => document.documentElement.scrollHeight")
        posiciones = list(range(0, max(alto, 1), alto_vista))[:MAX_FOTOGRAMAS]
        fotogramas = []
        for i, y in enumerate(posiciones, 1):
            page.evaluate(f"window.scrollTo(0, {y})")
            page.wait_for_timeout(600)
            if "recorrido" in opciones:
                ruta = f"{base}-recorrido-{i:02d}{ext}"
                page.screenshot(path=ruta)
                fotogramas.append(ruta)
        page.wait_for_timeout(500)

        medidas = page.evaluate(JS_MEDIR)

        if "completa" in opciones:
            page.evaluate("window.scrollTo(0, 0)")
            page.wait_for_timeout(400)
            page.screenshot(path=salida, full_page=True)
            archivos.append(salida)
        nav.close()

    salir({
        "ok": True,
        "url": url,
        "url_final": url_final,
        "estado_http": estado_http,
        "dispositivo": "movil" if movil else "escritorio",
        "viewport": perfil["viewport"],
        "scroll_horizontal_px": medidas["scroll_horizontal_px"],
        "alto_pagina_px": medidas["alto_pagina_px"],
        "errores_consola": errores_consola[:30],
        "recursos_fallidos": recursos_fallidos[:20],
        "invisibles_tras_scroll": medidas["invisibles_tras_scroll"],
        "imagenes": medidas["imagenes"],
        "archivos": archivos,
        "recorrido": fotogramas,
        "recorrido_truncado": len(posiciones) >= MAX_FOTOGRAMAS and "recorrido" in opciones,
    })


if __name__ == "__main__":
    main()
