#!/usr/bin/env python3
"""Estado de los casos del Motor de clientes Caribe.

Uso:
  estado.py tomar   casos/<slug> <paso>
  estado.py pasar   casos/<slug> <de> <a> [--nota "..."]
  estado.py ver     casos/<slug>
  estado.py lista   [casos]
  estado.py reabrir casos/<slug> <paso> [--nota "..."]

Pasos válidos: buscador, radiologo, arquitecto, comunicador, humano.
"siguiente": "humano" = caso cerrado.

Reglas:
- "tomar" falla si el caso está cerrado o si el paso no es el que toca.
  Si el caso no existe, solo el buscador puede tomarlo (lo crea).
- "pasar" falla si el paso que entrega no es el que toca.
  arquitecto -> arquitecto cuenta una ronda de revisión (director-de-arte).
- "reabrir" pone el caso en el paso pedido (rondas a 0 si vuelve al arquitecto).
Salida: siempre JSON con "ok". Código de salida 1 si "ok" es false.
"""
import argparse
import json
import os
import sys
import tempfile
from datetime import datetime, timezone

PASOS = ["buscador", "radiologo", "arquitecto", "comunicador", "humano"]
MAX_RONDAS = 2


def ahora():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def salir(datos, codigo=None):
    print(json.dumps(datos, ensure_ascii=False, indent=2))
    if codigo is None:
        codigo = 0 if datos.get("ok") else 1
    sys.exit(codigo)


def error(msg, **extra):
    salir({"ok": False, "error": msg, **extra})


def ruta_estado(caso):
    return os.path.join(caso, "estado.json")


def leer(caso):
    ruta = ruta_estado(caso)
    if not os.path.exists(ruta):
        return None
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def guardar(caso, est):
    os.makedirs(caso, exist_ok=True)
    est["actualizado"] = ahora()
    fd, tmp = tempfile.mkstemp(dir=caso, prefix=".estado-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(est, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, ruta_estado(caso))


def slug_de(caso):
    return os.path.basename(os.path.normpath(caso))


def validar_paso(paso):
    if paso not in PASOS:
        error(f"paso inválido: {paso}", pasos_validos=PASOS)


def horas_desde(iso):
    try:
        t = datetime.fromisoformat(iso)
    except (TypeError, ValueError):
        return None
    return round((datetime.now(timezone.utc) - t).total_seconds() / 3600, 1)


def nuevo(caso):
    t = ahora()
    return {
        "slug": slug_de(caso),
        "creado": t,
        "actualizado": t,
        "siguiente": "buscador",
        "en_curso": None,
        "rondas": 0,
        "nota": "",
        "historial": [],
    }


def anotar(est, accion, **campos):
    est["historial"].append({"fecha": ahora(), "accion": accion, **campos})


def cmd_tomar(a):
    validar_paso(a.paso)
    est = leer(a.caso)
    if est is None:
        if a.paso != "buscador":
            error("el caso no existe; solo el buscador puede abrirlo", caso=a.caso)
        est = nuevo(a.caso)
        anotar(est, "crear", paso="buscador")
    if est["siguiente"] == "humano":
        error("caso cerrado (siguiente: humano); solo el coordinador lo reabre", caso=a.caso)
    if a.paso == "humano":
        error("humano no toma casos")
    if est["siguiente"] != a.paso:
        error(f"no le toca a {a.paso}: le toca a {est['siguiente']}",
              caso=a.caso, siguiente=est["siguiente"])
    retomado = est.get("en_curso") == a.paso
    est["en_curso"] = a.paso
    anotar(est, "retomar" if retomado else "tomar", paso=a.paso)
    guardar(a.caso, est)
    salir({"ok": True, "caso": a.caso, "paso": a.paso, "retomado": retomado,
           "rondas": est["rondas"], "nota": est.get("nota", "")})


def cmd_pasar(a):
    validar_paso(a.de)
    validar_paso(a.a)
    est = leer(a.caso)
    if est is None:
        if a.de != "buscador":
            error("el caso no existe", caso=a.caso)
        est = nuevo(a.caso)
        anotar(est, "crear", paso="buscador")
    if est["siguiente"] == "humano":
        error("caso cerrado (siguiente: humano)", caso=a.caso)
    if est["siguiente"] != a.de:
        error(f"no le toca a {a.de}: le toca a {est['siguiente']}",
              caso=a.caso, siguiente=est["siguiente"])
    if a.de == "humano":
        error("humano no pasa casos; usá reabrir")
    aviso = None
    if a.de == "arquitecto" and a.a == "arquitecto":
        est["rondas"] = est.get("rondas", 0) + 1
        if est["rondas"] > MAX_RONDAS:
            aviso = f"van {est['rondas']} rondas de revisión (máximo {MAX_RONDAS})"
    est["siguiente"] = a.a
    est["en_curso"] = None
    est["nota"] = a.nota or ""
    anotar(est, "pasar", de=a.de, a=a.a, nota=est["nota"], rondas=est["rondas"])
    guardar(a.caso, est)
    salida = {"ok": True, "caso": a.caso, "de": a.de, "siguiente": a.a,
              "rondas": est["rondas"], "nota": est["nota"]}
    if aviso:
        salida["aviso"] = aviso
    salir(salida)


def cmd_ver(a):
    est = leer(a.caso)
    if est is None:
        error("el caso no existe", caso=a.caso)
    est = dict(est)
    est["horas_sin_cambios"] = horas_desde(est.get("actualizado"))
    est["cerrado"] = est.get("siguiente") == "humano"
    salir({"ok": True, "caso": a.caso, **est})


def cmd_lista(a):
    base = a.carpeta
    if not os.path.isdir(base):
        error("no existe la carpeta", carpeta=base)
    filas = []
    for nombre in sorted(os.listdir(base)):
        caso = os.path.join(base, nombre)
        if not os.path.isfile(ruta_estado(caso)):
            continue
        try:
            est = leer(caso)
        except (OSError, json.JSONDecodeError) as e:
            filas.append({"caso": nombre, "error": str(e)})
            continue
        horas = horas_desde(est.get("actualizado"))
        sig = est.get("siguiente")
        filas.append({
            "caso": nombre,
            "le_toca_a": sig,
            "en_curso": est.get("en_curso"),
            "horas_sin_cambios": horas,
            "rondas": est.get("rondas", 0),
            "parado": sig != "humano" and horas is not None and horas > 2,
            "nota": est.get("nota", ""),
        })
    # Primero los parados, después por horas sin cambios (más viejo primero).
    filas.sort(key=lambda f: (not f.get("parado", False), -(f.get("horas_sin_cambios") or 0)))
    tabla = ["caso | le toca a | horas sin cambios | rondas"]
    for f in filas:
        if "error" in f:
            tabla.append(f"{f['caso']} | error: {f['error']}")
        else:
            marca = " (parado)" if f["parado"] else ""
            tabla.append(f"{f['caso']} | {f['le_toca_a']} | {f['horas_sin_cambios']}{marca} | {f['rondas']}")
    salir({"ok": True, "casos": filas, "tabla": "\n".join(tabla)})


def cmd_reabrir(a):
    validar_paso(a.paso)
    if a.paso == "humano":
        error("reabrir necesita un paso de trabajo, no humano")
    est = leer(a.caso)
    if est is None:
        error("el caso no existe", caso=a.caso)
    anterior = est.get("siguiente")
    est["siguiente"] = a.paso
    est["en_curso"] = None
    if a.paso == "arquitecto":
        est["rondas"] = 0
    est["nota"] = a.nota or ""
    anotar(est, "reabrir", de=anterior, a=a.paso, nota=est["nota"])
    guardar(a.caso, est)
    salir({"ok": True, "caso": a.caso, "antes": anterior, "siguiente": a.paso,
           "rondas": est["rondas"], "nota": est["nota"]})


class Parser(argparse.ArgumentParser):
    def error(self, message):
        salir({"ok": False, "error": message, "uso": self.format_usage().strip()}, 2)


def main():
    p = Parser(description="Estado de los casos")
    sub = p.add_subparsers(dest="cmd", required=True, parser_class=Parser)

    s = sub.add_parser("tomar"); s.add_argument("caso"); s.add_argument("paso")
    s.set_defaults(f=cmd_tomar)
    s = sub.add_parser("pasar"); s.add_argument("caso"); s.add_argument("de"); s.add_argument("a")
    s.add_argument("--nota", default=""); s.set_defaults(f=cmd_pasar)
    s = sub.add_parser("ver"); s.add_argument("caso"); s.set_defaults(f=cmd_ver)
    s = sub.add_parser("lista"); s.add_argument("carpeta", nargs="?", default="casos")
    s.set_defaults(f=cmd_lista)
    s = sub.add_parser("reabrir"); s.add_argument("caso"); s.add_argument("paso")
    s.add_argument("--nota", default=""); s.set_defaults(f=cmd_reabrir)

    a = p.parse_args()
    try:
        a.f(a)
    except (OSError, json.JSONDecodeError) as e:
        error(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
