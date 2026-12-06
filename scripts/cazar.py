#!/usr/bin/env python3
"""Busca negocios en Google Maps con SerpAPI, en cualquier país.

Uso:
  cazar.py "<tipo>" "<lugar>" [--pagina N] [--sin-instagram] [--salida archivo.json]

Ejemplo: cazar.py "hoteles boutique" "Bocas del Toro, Panamá"

Cada llamada gasta UN crédito de SerpAPI (20 resultados por página).
Variable de entorno: SERPAPI_KEY (obligatoria).

Devuelve por negocio: nombre, web, nota, reseñas, teléfono, dirección, tipo,
y el Instagram si aparece (en la ficha de Maps o en la portada de su web).
"""
import argparse
import json
import os
import re
from concurrent.futures import ThreadPoolExecutor

from _comun import salir

RE_IG = re.compile(r"https?://(?:www\.)?instagram\.com/([A-Za-z0-9_.]{2,30})/?", re.I)
NO_CUENTAS = {"p", "reel", "reels", "explore", "accounts", "stories", "tv", "about", "developer", "legal"}


def instagram_en(texto):
    for m in RE_IG.finditer(texto or ""):
        cuenta = m.group(1).rstrip(".")
        if cuenta.lower() not in NO_CUENTAS:
            return "https://www.instagram.com/" + cuenta
    return None


def buscar_ig_en_web(requests, web):
    """Devuelve (instagram o None, se_pudo_abrir)."""
    try:
        r = requests.get(web, timeout=10, headers={"User-Agent": "Mozilla/5.0 (compatible; motor-ramalab)"})
        return instagram_en(r.text[:600000]), True
    except Exception:
        return None, False


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("tipo")
    p.add_argument("lugar")
    p.add_argument("--pagina", type=int, default=1, help="1 = resultados 1-20, 2 = 21-40, ...")
    p.add_argument("--sin-instagram", action="store_true", help="no abrir las webs para buscar el Instagram")
    p.add_argument("--salida", default=None)
    a = p.parse_args()

    clave = os.environ.get("SERPAPI_KEY")
    if not clave:
        salir({"ok": False, "error": "falta la variable de entorno SERPAPI_KEY"})
    try:
        import requests
    except ImportError:
        salir({"ok": False, "error": "falta requests: pip install -r scripts/requirements.txt"})

    consulta = f"{a.tipo} en {a.lugar}"
    params = {"engine": "google_maps", "type": "search", "q": consulta, "hl": "es",
              "start": (max(a.pagina, 1) - 1) * 20, "api_key": clave}
    try:
        r = requests.get("https://serpapi.com/search.json", params=params, timeout=60)
        datos = r.json()
    except Exception as e:
        salir({"ok": False, "error": f"SerpAPI no respondió: {e}"})
    if r.status_code >= 300 or datos.get("error"):
        salir({"ok": False, "error": f"SerpAPI: {datos.get('error') or r.status_code}"})

    crudos = datos.get("local_results") or ([datos["place_results"]] if datos.get("place_results") else [])
    resultados = []
    for x in crudos:
        web = x.get("website")
        ig = instagram_en(web) or instagram_en(json.dumps(x.get("links") or {}))
        resultados.append({
            "nombre": x.get("title"),
            "web": None if ig and web and "instagram.com" in web else web,
            "nota": x.get("rating"),
            "resenas": x.get("reviews"),
            "telefono": x.get("phone"),
            "direccion": x.get("address"),
            "tipo": x.get("type") or ", ".join(x.get("types") or []) or None,
            "precio": x.get("price"),
            "instagram": ig,
            "instagram_fuente": "google_maps" if ig else None,
            "maps": (f"https://www.google.com/maps/place/?q=place_id:{x['place_id']}" if x.get("place_id") else None),
            "place_id": x.get("place_id"),
        })

    if not a.sin_instagram:
        pendientes = [res for res in resultados if not res["instagram"] and res["web"]]
        with ThreadPoolExecutor(max_workers=8) as ex:
            for res, (ig, abrio) in zip(pendientes, ex.map(lambda r_: buscar_ig_en_web(requests, r_["web"]), pendientes)):
                if ig:
                    res["instagram"], res["instagram_fuente"] = ig, "web"
                elif not abrio:
                    res["instagram_fuente"] = "no se pudo verificar (la web no abrió desde este entorno)"
        sin_abrir = sum(1 for res in pendientes if not res["instagram"] and res["instagram_fuente"])
    else:
        sin_abrir = 0

    salida = {
        "ok": True,
        "consulta": consulta,
        "pagina": a.pagina,
        "creditos_usados": 1,
        "total": len(resultados),
        "resultados": resultados,
        "webs_sin_abrir": sin_abrir,
        "nota": "Instagram vacío = no aparece en Maps ni en la portada de la web (no quiere decir que no tenga). "
                "Si instagram_fuente dice 'no se pudo verificar', la web no abrió: buscalo a mano.",
    }
    if a.salida:
        os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
        with open(a.salida, "w", encoding="utf-8") as f:
            json.dump(salida, f, ensure_ascii=False, indent=2)
    salir(salida)


if __name__ == "__main__":
    main()
