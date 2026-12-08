#!/usr/bin/env python3
"""Publica las propuestas con números en un solo proyecto de Vercel.

Uso:
  publicar_propuestas.py            (publica fabrica/sitio/ en producción)
  publicar_propuestas.py --simular  (muestra qué subiría, sin tocar la red)

Sube todo fabrica/sitio/: una carpeta por propuesta (<slug>-<clave>/index.html, la arma
propuesta.py cuando el catálogo está confirmado), una portada neutra y un robots.txt que pide
no indexar nada. La dirección base queda en fabrica/sitio-url.txt y la usa la Hoja de hoy.

No publica nada si el catálogo no está confirmado por Rama.

Variables de entorno:
  VERCEL_TOKEN          (obligatoria) la misma de publicar.py
  VERCEL_TEAM_ID        (opcional)
  PROPUESTAS_PROYECTO   (opcional) nombre del proyecto en Vercel; por defecto ramalab-propuestas
"""
import hashlib
import os
import sys
import time

from _fabrica import FABRICA, cargar_catalogo, salir

API = os.environ.get("VERCEL_API", "https://api.vercel.com")
ESQUEMA = os.environ.get("VERCEL_ESQUEMA", "https")  # solo cambia en la prueba con un Vercel de mentira
SITIO = FABRICA / "sitio"
PORTADA = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Rama Lab</title>
<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0A0C0B;color:#EFEDE6;font:500 13px/1 system-ui,sans-serif;letter-spacing:.42em;text-transform:uppercase}a{color:inherit;text-decoration:none}i{display:inline-block;width:6px;height:6px;border-radius:50%;background:#46D3BF;margin:0 .5em 0 .1em;vertical-align:middle}</style>
</head><body><a href="https://ramalab.app">Rama<i></i>Lab</a></body></html>
"""
ROBOTS = "User-agent: *\nDisallow: /\n"


def archivos():
    """Deja la portada y el robots, y lista todo lo que hay para subir."""
    SITIO.mkdir(parents=True, exist_ok=True)
    (SITIO / "index.html").write_text(PORTADA, encoding="utf-8")
    (SITIO / "robots.txt").write_text(ROBOTS, encoding="utf-8")
    return {str(f.relative_to(SITIO)).replace(os.sep, "/"): f
            for f in sorted(SITIO.rglob("*")) if f.is_file() and not f.name.startswith(".")}


def main():
    simular = "--simular" in sys.argv[1:]
    cat = cargar_catalogo()
    if not cat.get("confirmado"):
        salir({"ok": False, "publica": False, "error": "el catálogo no está confirmado por Rama: no se publica ninguna propuesta"})
    rutas = archivos()
    propuestas = sorted(r[:-len("/index.html")] for r in rutas if r.endswith("/index.html"))
    if not propuestas:
        salir({"ok": False, "publica": False, "error": "no hay propuestas en fabrica/sitio: corré propuesta.py --todas"})
    if simular:
        salir({"ok": True, "simulado": True, "archivos": sorted(rutas), "propuestas": propuestas})

    token = os.environ.get("VERCEL_TOKEN")
    if not token:
        salir({"ok": False, "publica": False, "error": "falta la variable de entorno VERCEL_TOKEN"})
    try:
        import requests
    except ImportError:
        salir({"ok": False, "publica": False, "error": "falta requests: pip install -r scripts/requirements.txt"})

    proyecto = os.environ.get("PROPUESTAS_PROYECTO", "ramalab-propuestas")
    params = {"teamId": os.environ["VERCEL_TEAM_ID"]} if os.environ.get("VERCEL_TEAM_ID") else {}
    cab = {"Authorization": f"Bearer {token}"}
    avisos = []

    # 1) Subir archivos (igual que publicar.py)
    lista = []
    for rel, ruta in rutas.items():
        datos = ruta.read_bytes()
        sha = hashlib.sha1(datos).hexdigest()
        r = requests.post(f"{API}/v2/files", params=params, data=datos, timeout=300, headers={
            **cab, "Content-Type": "application/octet-stream", "x-vercel-digest": sha, "Content-Length": str(len(datos))})
        if r.status_code >= 300:
            salir({"ok": False, "publica": False, "error": f"Vercel rechazó {rel}: {r.status_code} {r.text[:300]}"})
        lista.append({"file": rel, "sha": sha, "size": len(datos)})

    # 2) Deployment de producción
    cuerpo = {"name": proyecto, "files": lista, "target": "production",
              "projectSettings": {"framework": None, "buildCommand": None, "outputDirectory": None}}
    r = requests.post(f"{API}/v13/deployments", params={**params, "skipAutoDetectionConfirmation": "1"},
                      json=cuerpo, headers=cab, timeout=120)
    if r.status_code >= 300:
        salir({"ok": False, "publica": False, "error": f"Vercel no creó el deployment: {r.status_code} {r.text[:400]}"})
    dep = r.json()
    dep_id = dep["id"]

    # 3) Esperar
    estado = dep.get("readyState")
    for _ in range(60):
        if estado in ("READY", "ERROR", "CANCELED"):
            break
        time.sleep(3)
        dep = requests.get(f"{API}/v13/deployments/{dep_id}", params=params, headers=cab, timeout=60).json()
        estado = dep.get("readyState")
    if estado != "READY":
        salir({"ok": False, "publica": False, "error": f"el deployment quedó en {estado}", "deployment": dep_id})

    # 4) Dirección pública: un dominio propio si lo hay (propuestas.ramalab.app), si no el de vercel.app
    url = None
    rd = requests.get(f"{API}/v9/projects/{proyecto}/domains", params=params, headers=cab, timeout=60)
    if rd.ok:
        dominios = [d["name"] for d in rd.json().get("domains", [])]
        propios = [d for d in dominios if not d.endswith(".vercel.app")]
        url = (propios or sorted(dominios, key=len) or [None])[0]
    if not url:
        alias = dep.get("alias") or []
        url = sorted(alias, key=len)[0] if alias else dep.get("url")
    if not url:
        salir({"ok": False, "publica": False, "error": "Vercel no devolvió ninguna URL", "deployment": dep_id})
    url = f"{ESQUEMA}://{url}"

    # 5) Sacar el login obligatorio de Vercel a este proyecto (igual que publicar.py)
    rp = requests.get(f"{API}/v9/projects/{proyecto}", params=params, headers=cab, timeout=60)
    if rp.ok and (rp.json().get("ssoProtection") or rp.json().get("passwordProtection")):
        requests.patch(f"{API}/v9/projects/{proyecto}", params=params, headers=cab,
                       json={"ssoProtection": None, "passwordProtection": None}, timeout=60)
        rp = requests.get(f"{API}/v9/projects/{proyecto}", params=params, headers=cab, timeout=60)
        if rp.ok and not (rp.json().get("ssoProtection") or rp.json().get("passwordProtection")):
            avisos.append("el proyecto pedía login de Vercel; se lo saqué")
    if rp.ok and (rp.json().get("ssoProtection") or rp.json().get("passwordProtection")):
        avisos.append("el proyecto sigue protegido en Vercel: las propuestas piden login")
    elif not rp.ok:
        avisos.append(f"no pude leer la protección del proyecto: {rp.status_code}")

    # 6) Comprobar que una propuesta se ve sin login
    prueba = f"{url}/{propuestas[0]}/"
    codigo = None
    for _ in range(5):
        try:
            codigo = requests.get(prueba, timeout=30, allow_redirects=True).status_code
        except requests.RequestException:
            codigo = None
        if codigo == 200:
            break
        time.sleep(4)
    publica = codigo == 200
    if codigo is None:
        avisos.append(f"no se pudo verificar: desde este entorno no se llega a {prueba}. Abrila desde otro lado.")
    if publica:
        (FABRICA / "sitio-url.txt").write_text(url + "\n", encoding="utf-8")

    salir({"ok": publica, "publica": publica, "url": url, "estado_http": codigo, "proyecto": proyecto,
           "deployment": dep_id, "propuestas": [f"{url}/{p}/" for p in propuestas], "archivos": sorted(rutas),
           "avisos": avisos})


if __name__ == "__main__":
    main()
