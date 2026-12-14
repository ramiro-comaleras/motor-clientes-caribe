#!/usr/bin/env python3
"""Arma el Tablero de casos: fabrica/tablero.html.

Uso: python3 scripts/tablero.py

Una sola página para el celu con dos vistas:
- Casos: cada marca con el formato fijo que pidió Rama el 13-dic-2026
  (nombre, dónde es, rubro, problemática, solución) y los links a la demo y al resumen.
- Calendario: cada marca aparece sola en los días de sus toques (Tiempo 1, 2 y 4)
  y en los días en que ya se hizo algo; al tocar una marca se ve su ficha y sus mensajes.

No inventa nada: lee casos/<slug>/resumen.json, venta.json, estado.json, url.txt,
resumen-url.txt y, en los casos sin resumen (descartados), ficha.md. Lo que falta sale
como "no aparece". Las fechas del calendario salen del plan de venta.json.
"""
import json
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CASOS = RAIZ / "casos"
PLANTILLA = Path(__file__).resolve().parent / "plantilla-tablero.html"
SALIDA = RAIZ / "fabrica" / "tablero.html"
PANAMA = timezone(timedelta(hours=-5))

# Rubros fijos del tablero. Si resumen.json trae "rubro", manda ese; si no, se deduce de "tipo":
# gana la palabra que aparece primero ("Hotel boutique con centro de buceo" es Hotel).
RUBROS = [
    ("Hotel", ["hotel", "ecolodge", "eco lodge", "lodge", "hostel", "villas", "b&b", "bungalow"]),
    ("Tours", ["turoperador", "tours", "agencia de viajes", "charter"]),
    ("Surf", ["surf"]),
    ("Buceo", ["buceo"]),
    ("Inmobiliaria", ["inmobiliaria"]),
    ("Restaurante", ["restaurante", "café", "bar"]),
    ("Wellness", ["wellness", "spa", "yoga", "retiro"]),
]
ZONAS = [("Bocas del Toro", "Bocas del Toro"), ("Costa Rica", "Caribe tico"), ("Roatán", "Roatán")]
DIA = re.compile(r"^(Lun|Mar|Mi[ée]|Jue|Vie|S[áa]b|Dom)[a-zé]*\.? \d{1,2}[^:]{0,40}:\s*", re.I)
FECHA_NOTA = re.compile(r"^\d{1,2} [a-z]{3}: ", re.I)


def leer(ruta):
    try:
        return json.loads(ruta.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def texto(ruta):
    try:
        return ruta.read_text(encoding="utf-8").strip()
    except OSError:
        return ""


def rubro_de(tipo):
    t = (tipo or "").lower()
    mejor = None
    for nombre, palabras in RUBROS:
        for p in palabras:
            m = re.search(r"(?<![a-záéíóúñ])" + re.escape(p), t)
            if m and (mejor is None or m.start() < mejor[0]):
                mejor = (m.start(), nombre)
    return mejor[1] if mejor else "Otro"


def zona_de(lugar):
    for clave, nombre in ZONAS:
        if clave.lower() in (lugar or "").lower():
            return nombre
    partes = [p.strip() for p in (lugar or "").split(",") if p.strip()]
    return partes[-1] if partes else "No aparece"


def ficha_suelta(carpeta):
    """Casos sin resumen.json (descartados): nombre, tipo y lugar salen de ficha.md."""
    lineas = texto(carpeta / "ficha.md").splitlines()
    marca = re.sub(r"^FICHA\s*[—-]\s*", "", lineas[0]) if lineas else carpeta.name
    marca = re.sub(r"\s*\(.*\)\s*$", "", marca).strip() or carpeta.name
    tipo = lugar = ""
    for l in lineas[:6]:
        if l.startswith("Tipo:"):
            campos = dict((c.split(":", 1) + [""])[:2] for c in l.split(" · ") if ":" in c)
            campos = {k.strip(): v.strip() for k, v in campos.items()}
            tipo = campos.get("Tipo", "")
            lugar = ", ".join(x for x in (campos.get("Lugar"), campos.get("País")) if x)
    return marca, tipo, lugar


def dias(desde, hasta):
    d, h = date.fromisoformat(desde), date.fromisoformat(hasta)
    while d <= h:
        yield d.isoformat()
        d += timedelta(days=1)


def armar():
    casos, eventos, avisos = [], [], []
    for carpeta in sorted(p for p in CASOS.iterdir() if p.is_dir()):
        estado = leer(carpeta / "estado.json")
        if estado is None:
            continue
        slug = carpeta.name
        r = leer(carpeta / "resumen.json")
        v = leer(carpeta / "venta.json") or {}
        c = {"slug": slug, "nota": estado.get("nota", "")}
        if r is None:  # no llegó a tener demo
            marca, tipo, lugar = ficha_suelta(carpeta)
            web = next((l[4:].strip() for l in texto(carpeta / "ficha.md").splitlines()[:6] if l.startswith("Web:")), "")
            c.update(web=web or "no aparece", marca=marca, tipo=tipo or "no aparece", lugar=lugar or "no aparece",
                     situacion="fuera", fugas=[], solucion=[])
        else:
            tiempos = (r.get("contacto") or {}).get("tiempos") or []
            c.update(
                marca=r.get("marca") or slug, tipo=r.get("tipo") or "no aparece",
                lugar=r.get("lugar") or "no aparece", instagram=r.get("instagram") or "",
                web=next((d[1] for d in (r.get("buscador") or {}).get("datos") or []
                          if d and d[0].strip().lower() == "web"), "no aparece"),
                frase=r.get("en_una_frase") or "", ofrecer=r.get("ofrecer_primero") or "",
                fugas=(r.get("radiologo") or {}).get("fugas") or [],
                solucion=(r.get("demo_web") or {}).get("como_tapa_las_fugas") or [],
                demo=texto(carpeta / "url.txt") or r.get("demo") or "",
                resumen=texto(carpeta / "resumen-url.txt"),
                etapa=v.get("etapa") or "", proxima=v.get("proxima"),
                mensajes={f"t{i + 1}": t.get("mensajes") or [] for i, t in enumerate(tiempos[:4])},
                situacion="pausado" if v.get("etapa") == "pausada" else
                          "perdido" if v.get("etapa") == "perdida" else "activo",
            )
            if r.get("rubro"):
                c["rubro"] = r["rubro"]
            if not c["fugas"]:
                avisos.append(f"{slug}: resumen.json sin fugas")
            if not c["solucion"]:
                avisos.append(f"{slug}: resumen.json sin como_tapa_las_fugas")
        c.setdefault("rubro", rubro_de(c["tipo"]))
        c["zona"] = zona_de(c["lugar"])
        casos.append(c)

        if c["situacion"] != "activo":
            # en pausa, dadas de baja y descartadas: ni toques ni historial en el calendario, ni botón a la demo
            c["motivo"] = next((h.get("nota", "") for h in reversed(v.get("hechos") or [])
                                if h.get("evento") in ("pausa", "perdio")), "")
            for k in ("demo", "resumen", "mensajes", "proxima"):
                c.pop(k, None)
            continue
        for h in v.get("hechos") or []:
            if h.get("fecha"):
                eventos.append({"f": h["fecha"], "s": slug, "k": "hecho", "e": h.get("evento", "nota"),
                                "t": FECHA_NOTA.sub("", h.get("nota", ""))})
        plan = v.get("plan") or {}
        if not plan:
            avisos.append(f"{slug}: venta.json sin plan (no entra al calendario)")
        for p in (plan.get("t1") or {}).get("pasos") or []:
            if not p.get("fecha"):  # aclaraciones sin día ("Nada más: sin comentar todavía")
                continue
            eventos.append({"f": p["fecha"], "s": slug, "k": "t1", "t": DIA.sub("", p.get("texto", ""))})
        t2 = plan.get("t2") or {}
        if t2.get("desde") and t2.get("hasta"):
            for f in dias(t2["desde"], t2["hasta"]):
                eventos.append({"f": f, "s": slug, "k": "t2", "hasta": t2["hasta"]})
        if (plan.get("t4") or {}).get("tope"):
            eventos.append({"f": plan["t4"]["tope"], "s": slug, "k": "t4"})
    eventos.sort(key=lambda e: (e["f"], e["k"], e["s"]))
    return casos, eventos, avisos


def main():
    casos, eventos, avisos = armar()
    ahora = datetime.now(PANAMA)
    datos = {"casos": casos, "eventos": eventos, "hecho": ahora.strftime("%Y-%m-%dT%H:%M")}
    crudo = json.dumps(datos, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    SALIDA.write_text(PLANTILLA.read_text(encoding="utf-8").replace("__DATOS__", crudo), encoding="utf-8")
    por = {}
    for c in casos:
        por[c["situacion"]] = por.get(c["situacion"], 0) + 1
    print(json.dumps({"ok": True, "archivo": str(SALIDA.relative_to(RAIZ)), "casos": len(casos),
                      "por_situacion": por, "eventos": len(eventos), "avisos": avisos},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    sys.exit(main())
