#!/usr/bin/env python3
"""Publica la demo de un caso en Vercel.

Uso:
  publicar.py casos/<slug>

Sube index.html, los archivos locales del video (src de
<video>/<source> y su poster), las fotos locales de <img> y, si existen,
las funciones de casos/<slug>/api/*.js al proyecto de Vercel <slug>-ramalab, en
producción. Guarda la URL pública en casos/<slug>/url.txt.

Variables de entorno:
  VERCEL_TOKEN    (obligatoria) token de vercel.com/account/tokens
  VERCEL_TEAM_ID  (opcional) si el proyecto va en un equipo y no en la cuenta personal

Devuelve JSON con "publica": true cuando la URL responde 200 sin pedir login.
"""
import hashlib
import os
import re
import sys
import time
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

from _comun import salir

API = "https://api.vercel.com"
SUFIJO = "-ramalab"


class ArchivosHero(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hero, self.otros = set(), set()
        self._en_video = 0

    def handle_starttag(self, tag, attrs):
        at = dict(attrs)
        if tag == "video":
            self._en_video += 1
            for k in ("src", "poster"):
                if at.get(k):
                    self.hero.add(at[k])
        elif tag == "source" and self._en_video and at.get("src"):
            self.hero.add(at["src"])
        elif tag in ("img", "source") and at.get("src"):
            self.otros.add(at["src"])

    def handle_endtag(self, tag):
        if tag == "video" and self._en_video:
            self._en_video -= 1


def es_local(ref):
    u = urlparse(ref)
    return not u.scheme and not u.netloc and not ref.startswith(("#", "data:", "//"))


def main():
    if len(sys.argv) != 2:
        salir({"ok": False, "publica": False, "error": "uso: publicar.py casos/<slug>"}, 2)
    caso = sys.argv[1].rstrip("/")
    slug = os.path.basename(caso)
    index = os.path.join(caso, "index.html")
    if not os.path.isfile(index):
        salir({"ok": False, "publica": False, "error": f"no existe {index}"})

    token = os.environ.get("VERCEL_TOKEN")
    if not token:
        salir({"ok": False, "publica": False, "error": "falta la variable de entorno VERCEL_TOKEN"})
    try:
        import requests
    except ImportError:
        salir({"ok": False, "publica": False, "error": "falta requests: pip install -r scripts/requirements.txt"})

    proyecto = re.sub(r"[^a-z0-9-]", "-", (slug + SUFIJO).lower())[:100]
    params = {"teamId": os.environ["VERCEL_TEAM_ID"]} if os.environ.get("VERCEL_TEAM_ID") else {}
    cab = {"Authorization": f"Bearer {token}"}

    with open(index, encoding="utf-8") as f:
        html = f.read()
    lector = ArchivosHero()
    lector.feed(html)

    avisos, faltan = [], []
    rutas = {"index.html": index}
    # el panel de admin de la demo (scripts/admin.py), si el caso lo tiene
    if os.path.isfile(os.path.join(caso, "admin.html")):
        rutas["admin.html"] = os.path.join(caso, "admin.html")
    # funciones de Vercel de la demo (casos/<slug>/api/*.js), p. ej. el cerebro de un agente de prueba
    carpeta_api = os.path.join(caso, "api")
    if os.path.isdir(carpeta_api):
        for nombre in sorted(os.listdir(carpeta_api)):
            if nombre.endswith(".js"):
                rutas["api/" + nombre] = os.path.join(carpeta_api, nombre)
    # también las fotos locales de <img>/<source> (las URLs de Google Sites vencen, hay que servirlas desde la demo)
    for ref in sorted(lector.hero | lector.otros):
        if not es_local(ref):
            continue
        rel = os.path.normpath(unquote(ref.split("?")[0].split("#")[0])).lstrip("/")
        if rel.startswith(".."):
            avisos.append(f"referencia fuera del caso, no se sube: {ref}")
            continue
        ruta = os.path.join(caso, rel)
        if os.path.isfile(ruta):
            rutas[rel] = ruta
        else:
            faltan.append(ref)
    if faltan:
        salir({"ok": False, "publica": False, "error": "faltan archivos del hero", "faltan": faltan})

    # 1) Subir archivos
    lista = []
    for rel, ruta in rutas.items():
        with open(ruta, "rb") as f:
            datos = f.read()
        sha = hashlib.sha1(datos).hexdigest()
        r = requests.post(f"{API}/v2/files", params=params, data=datos, timeout=300, headers={
            **cab, "Content-Type": "application/octet-stream",
            "x-vercel-digest": sha, "Content-Length": str(len(datos))})
        if r.status_code >= 300:
            salir({"ok": False, "publica": False, "error": f"Vercel rechazó {rel}: {r.status_code} {r.text[:300]}"})
        lista.append({"file": rel.replace(os.sep, "/"), "sha": sha, "size": len(datos)})

    # 2) Crear el deployment de producción
    cuerpo = {"name": proyecto, "files": lista, "target": "production",
              "projectSettings": {"framework": None, "buildCommand": None, "outputDirectory": None}}
    r = requests.post(f"{API}/v13/deployments", params={**params, "skipAutoDetectionConfirmation": "1"},
                      json=cuerpo, headers=cab, timeout=120)
    if r.status_code >= 300:
        salir({"ok": False, "publica": False, "error": f"Vercel no creó el deployment: {r.status_code} {r.text[:400]}"})
    dep = r.json()
    dep_id = dep["id"]

    # 3) Esperar a que esté listo
    estado = dep.get("readyState")
    for _ in range(60):
        if estado in ("READY", "ERROR", "CANCELED"):
            break
        time.sleep(3)
        dep = requests.get(f"{API}/v13/deployments/{dep_id}", params=params, headers=cab, timeout=60).json()
        estado = dep.get("readyState")
    if estado != "READY":
        salir({"ok": False, "publica": False, "error": f"el deployment quedó en {estado}", "deployment": dep_id})

    # 4) Elegir la URL pública (dominio de producción del proyecto)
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
    url = "https://" + url

    # 5) Sacar la protección de Vercel a este proyecto de demo. Los proyectos nuevos vienen con
    #    ssoProtection "all_except_custom_domains", que pide login también en <proyecto>.vercel.app,
    #    así que no alcanza con mirar si la URL da 401: se saca siempre por API y se confirma.
    proteccion = None
    rp = requests.get(f"{API}/v9/projects/{proyecto}", params=params, headers=cab, timeout=60)
    if rp.ok and (rp.json().get("ssoProtection") or rp.json().get("passwordProtection")):
        requests.patch(f"{API}/v9/projects/{proyecto}", params=params, headers=cab,
                       json={"ssoProtection": None, "passwordProtection": None}, timeout=60)
        rp = requests.get(f"{API}/v9/projects/{proyecto}", params=params, headers=cab, timeout=60)
        if rp.ok and not (rp.json().get("ssoProtection") or rp.json().get("passwordProtection")):
            avisos.append("la demo tenía protección de Vercel (pedía login); se la saqué a este proyecto")
    if rp.ok:
        proteccion = rp.json().get("ssoProtection") or rp.json().get("passwordProtection")
    else:
        avisos.append(f"no pude leer la protección del proyecto: {rp.status_code}")
    if proteccion:
        avisos.append(f"la demo sigue protegida en Vercel: {proteccion}")

    # 6) Comprobar que se ve sin login
    def responde():
        try:
            return requests.get(url, timeout=30, allow_redirects=True).status_code
        except requests.RequestException:
            return None
    codigo = None
    for _ in range(5):
        codigo = responde()
        if codigo == 200:
            break
        time.sleep(4)
    publica = codigo == 200
    if codigo is None:
        avisos.append(f"no se pudo verificar: desde este entorno no se llega a {url} (red o proxy). "
                      "Abrila desde otro lado antes de pasar el caso.")

    if publica:
        with open(os.path.join(caso, "url.txt"), "w", encoding="utf-8") as f:
            f.write(url + "\n")

    salir({
        "ok": publica,
        "publica": publica,
        "url": url,
        "estado_http": codigo,
        "proyecto": proyecto,
        "deployment": dep_id,
        "archivos": [x["file"] for x in lista],
        "url_txt": os.path.join(caso, "url.txt") if publica else None,
        "avisos": avisos,
    })


if __name__ == "__main__":
    main()
