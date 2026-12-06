#!/usr/bin/env python3
"""Busca a quien decide en una marca con Hunter.

Uso:
  decisor.py "<dominio o url>" [--nombre "Nombre Apellido"] [--salida archivo.json]

- Sin --nombre: Domain Search (personas públicas del dominio), ordenadas
  poniendo primero dueños, dirección, gerencia y marketing.
- Con --nombre: además, Email Finder para esa persona.
Solo datos profesionales públicos. Variable de entorno: HUNTER_API_KEY.
Cada búsqueda gasta créditos de Hunter: usalo solo con la marca elegida.
"""
import argparse
import json
import os
from urllib.parse import urlparse

from _comun import salir

API = "https://api.hunter.io/v2"
CLAVES_DECISOR = ("owner", "founder", "co-founder", "ceo", "director", "general manager", "gerente",
                  "dueñ", "propietari", "fundador", "manager", "marketing", "socio", "partner", "president")


def limpiar_dominio(x):
    x = x.strip()
    if "://" not in x:
        x = "https://" + x
    return urlparse(x).netloc.lower().removeprefix("www.")


def puntaje(p):
    cargo = (p.get("cargo") or "").lower()
    s = 0
    if p.get("seniority") == "executive":
        s += 3
    elif p.get("seniority") == "senior":
        s += 2
    if p.get("departamento") in ("executive", "management"):
        s += 2
    if p.get("departamento") == "marketing":
        s += 1
    if any(k in cargo for k in CLAVES_DECISOR):
        s += 2
    return s


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("dominio")
    p.add_argument("--nombre", default=None, help="nombre completo de la persona (activa Email Finder)")
    p.add_argument("--salida", default=None)
    a = p.parse_args()

    clave = os.environ.get("HUNTER_API_KEY")
    if not clave:
        salir({"ok": False, "error": "falta la variable de entorno HUNTER_API_KEY"})
    try:
        import requests
    except ImportError:
        salir({"ok": False, "error": "falta requests: pip install -r scripts/requirements.txt"})

    dominio = limpiar_dominio(a.dominio)
    if not dominio or "." not in dominio:
        salir({"ok": False, "error": f"dominio inválido: {a.dominio}"})

    r = requests.get(f"{API}/domain-search", params={"domain": dominio, "limit": 10, "api_key": clave}, timeout=60)
    datos = r.json() if r.content else {}
    if r.status_code >= 300:
        errores = "; ".join(e.get("details", "") for e in datos.get("errors", [])) or r.text[:300]
        salir({"ok": False, "error": f"Hunter {r.status_code}: {errores}"})
    d = datos.get("data", {})

    personas = []
    for e in d.get("emails", []):
        nombre = " ".join(x for x in (e.get("first_name"), e.get("last_name")) if x) or None
        per = {
            "nombre": nombre,
            "cargo": e.get("position"),
            "seniority": e.get("seniority"),
            "departamento": e.get("department"),
            "correo": e.get("value"),
            "tipo_correo": e.get("type"),
            "confianza": e.get("confidence"),
            "verificacion": (e.get("verification") or {}).get("status"),
            "linkedin": e.get("linkedin"),
            "twitter": e.get("twitter"),
            "fuentes": [s.get("uri") for s in (e.get("sources") or [])][:3],
        }
        per["puntaje_decisor"] = puntaje(per)
        personas.append(per)
    personas.sort(key=lambda x: (-x["puntaje_decisor"], -(x["confianza"] or 0)))

    buscado = None
    if a.nombre:
        r2 = requests.get(f"{API}/email-finder",
                          params={"domain": dominio, "full_name": a.nombre, "api_key": clave}, timeout=60)
        if r2.ok:
            f = r2.json().get("data", {})
            buscado = {"nombre": a.nombre, "correo": f.get("email"), "confianza": f.get("score"),
                       "cargo": f.get("position"), "linkedin": f.get("linkedin_url"),
                       "verificacion": (f.get("verification") or {}).get("status"),
                       "fuentes": [s.get("uri") for s in (f.get("sources") or [])][:3]}
        else:
            buscado = {"nombre": a.nombre, "error": f"Hunter {r2.status_code}: {r2.text[:200]}"}

    salida = {
        "ok": True,
        "dominio": dominio,
        "organizacion": d.get("organization"),
        "patron_correo": d.get("pattern"),
        "correos_genericos": [x["correo"] for x in personas if x["tipo_correo"] == "generic"],
        "probable_decisor": next((x for x in personas if x["nombre"] and x["puntaje_decisor"] > 0), None),
        "personas": personas,
        "persona_buscada": buscado,
        "nota": "Datos públicos de Hunter: citá la fuente en la ficha. Si no hay personas, 'no aparece'.",
    }
    if a.salida:
        os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
        with open(a.salida, "w", encoding="utf-8") as f:
            json.dump(salida, f, ensure_ascii=False, indent=2)
    salir(salida)


if __name__ == "__main__":
    main()
