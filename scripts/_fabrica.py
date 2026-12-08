"""Utilidades compartidas de la fábrica (oferta, venta, hoja de hoy).

La fábrica es la segunda mitad del motor: toma los casos cerrados (demo lista) y los lleva
hasta la venta, la entrega y la mensualidad. Ver fabrica/LEEME.md.
"""
import json
import os
import re
import sys
import tempfile
import unicodedata
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CASOS = RAIZ / "casos"
FABRICA = RAIZ / "fabrica"
CATALOGO = FABRICA / "catalogo.json"
PANAMA = timezone(timedelta(hours=-5))

MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]
MESES_CORTOS = "ene feb mar abr may jun jul ago sep oct nov dic".split()
DIAS = ["lun", "mar", "mie", "jue", "vie", "sab", "dom"]
DIAS_LARGOS = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]


def salir(datos, codigo=None):
    print(json.dumps(datos, ensure_ascii=False, indent=2))
    if codigo is None:
        codigo = 0 if datos.get("ok") else 1
    sys.exit(codigo)


def hoy_panama():
    """La fecha de hoy en Bocas del Toro (UTC-5, sin horario de verano)."""
    forzada = os.environ.get("FABRICA_HOY")  # para pruebas: AAAA-MM-DD
    if forzada:
        return date.fromisoformat(forzada)
    return datetime.now(PANAMA).date()


def leer_json(ruta, defecto=None):
    ruta = Path(ruta)
    if not ruta.exists():
        return defecto
    return json.loads(ruta.read_text(encoding="utf-8"))


def escribir_json(ruta, datos):
    """Escribe en un temporal y renombra, para no dejar un JSON a medias."""
    ruta = Path(ruta)
    ruta.parent.mkdir(parents=True, exist_ok=True)
    texto = json.dumps(datos, ensure_ascii=False, indent=2) + "\n"
    fd, tmp = tempfile.mkstemp(dir=str(ruta.parent), prefix=".tmp-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(texto)
    os.chmod(tmp, 0o644)
    os.replace(tmp, ruta)


def sin_tildes(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def fecha_corta(d, con_dia=True):
    """lun 7 dic"""
    if isinstance(d, str):
        d = date.fromisoformat(d)
    base = f"{d.day} {MESES_CORTOS[d.month - 1]}"
    return f"{DIAS[d.weekday()].replace('mie', 'mié').replace('sab', 'sáb')} {base}" if con_dia else base


def fecha_larga(d, idioma="es"):
    if isinstance(d, str):
        d = date.fromisoformat(d)
    if idioma == "en":
        return f"{d.day} {d.strftime('%B')} {d.year}"
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}"


# ---------------------------------------------------------------- casos

def carpeta_caso(arg):
    """Acepta 'casos/<slug>', '<slug>' o una ruta absoluta."""
    p = Path(str(arg).rstrip("/"))
    if not p.is_absolute():
        p = (RAIZ / p) if p.parts and p.parts[0] == "casos" else (CASOS / p.name)
    return p


def casos_cerrados():
    """Casos con la demo lista: estado.json en 'humano' y resumen.json escrito."""
    lista = []
    if not CASOS.exists():
        return lista
    for c in sorted(CASOS.iterdir()):
        est = leer_json(c / "estado.json")
        if est and est.get("siguiente") == "humano" and (c / "resumen.json").exists():
            lista.append(c)
    return lista


# ---------------------------------------------------------------- catálogo y precios

def cargar_catalogo():
    cat = leer_json(CATALOGO)
    if not cat:
        raise SystemExit(json.dumps({"ok": False, "error": f"falta {CATALOGO}"}, ensure_ascii=False))
    return cat


def precio(oferta, cat):
    """El precio sale SOLO del catálogo: sistema + complementos incluidos.

    Devuelve instalacion, mensual, sena, saldo y las líneas que lo componen.
    Si un complemento incluido no tiene precio cargado, devuelve error: nadie inventa un número.
    """
    sis = cat["sistema"]
    lineas = [{"id": "sistema", "instalacion": sis["instalacion"], "mensual": sis["mensual"]}]
    sin_precio = []
    for cid in oferta.get("incluidos", []):
        comp = cat["complementos"].get(cid)
        if comp is None:
            return {"ok": False, "error": f"el complemento '{cid}' no está en el catálogo"}
        if comp.get("instalacion") is None or comp.get("mensual") is None:
            sin_precio.append(cid)
            continue
        lineas.append({"id": cid, "instalacion": comp["instalacion"], "mensual": comp["mensual"]})
    if sin_precio:
        return {"ok": False, "error": "complementos incluidos sin precio en el catálogo: " + ", ".join(sin_precio)
                + ". Pasalos a 'opcionales' (salen como 'se cotiza aparte') o pedile el precio a Rama."}
    for cid in oferta.get("opcionales", []):
        if cid not in cat["complementos"]:
            return {"ok": False, "error": f"el complemento opcional '{cid}' no está en el catálogo"}
    inst = sum(x["instalacion"] for x in lineas)
    mens = sum(x["mensual"] for x in lineas)
    pct = cat["condiciones"]["sena_pct"]
    sena = round(inst * pct / 100)
    return {"ok": True, "instalacion": inst, "mensual": mens, "sena": sena, "saldo": inst - sena,
            "lineas": lineas, "moneda": cat.get("moneda", "USD")}


def miles(n, idioma="es"):
    s = f"{int(n):,}"
    return s.replace(",", ".") if idioma == "es" else s


# ---------------------------------------------------------------- fechas escritas a mano

_DOW = r"(lun(?:es)?|mar(?:tes)?|mie(?:rcoles)?|jue(?:ves)?|vie(?:rnes)?|sab(?:ado)?|dom(?:ingo)?)\.?"
_MES = "(" + "|".join(MESES) + ")"
_RE_FECHA = re.compile(r"\b(?:" + _DOW + r"\s+)?(\d{1,2})(?:\s+de\s+" + _MES + r")?\b")
_RE_INICIAL = re.compile(r"^\s*" + _DOW + r"\s+(\d{1,2})(?:\s+de\s+" + _MES + r")?\b")


def _resolver(dia, mes, ref):
    """La primera fecha con ese día (y ese mes, si viene) desde tres días antes de ref."""
    piso = ref - timedelta(days=3)
    if mes:
        m = MESES.index(mes) + 1
        for anio in (ref.year, ref.year + 1):
            try:
                d = date(anio, m, dia)
            except ValueError:
                return None
            if d >= piso - timedelta(days=60):
                return d
        return None
    anio, m = piso.year, piso.month
    for _ in range(3):
        try:
            d = date(anio, m, dia)
            if d >= piso:
                return d
        except ValueError:
            pass
        m += 1
        if m > 12:
            m, anio = 1, anio + 1
    return None


def _con_dia(dia, mes, dow, ref):
    """Resuelve una fecha y dice si el día de la semana escrito coincide."""
    d = _resolver(dia, mes, ref)
    if d is None:
        return None, False
    if not dow:
        return d, True
    dow = dow[:3]
    if DIAS[d.weekday()] == dow:
        return d, True
    if not mes:  # "lun 4" escrito a fin de diciembre es de enero: probá los meses que siguen
        sig = d
        for _ in range(2):
            sig = _resolver(dia, None, sig + timedelta(days=4))
            if sig is None:
                break
            if DIAS[sig.weekday()] == dow:
                return sig, True
    return d, False


def fechas_en(texto, contexto):
    """Fechas del tipo 'lun 7', 'mié 9 de diciembre' o '4 de enero' dentro de un texto.

    contexto (date) ubica las que vienen sin mes: se toma la primera igual o posterior.
    Devuelve [(date, coincide_el_dia_de_la_semana)] en el orden del texto.
    """
    plano = sin_tildes(texto.lower())
    hallados = []
    for m in _RE_FECHA.finditer(plano):
        dow, dia, mes = m.group(1), int(m.group(2)), m.group(3)
        if not dow and not mes:
            continue  # un número suelto no es una fecha
        hallados.append([dow, dia, mes])
    resultado, ref = [], contexto
    for i, (dow, dia, mes) in enumerate(hallados):
        if not mes:  # "lun 7 a mié 9 de diciembre": el 7 toma el mes del 9
            for j in range(i + 1, len(hallados)):
                if hallados[j][2]:
                    if hallados[j][1] >= dia:
                        mes = hallados[j][2]
                    break
        d, ok = _con_dia(dia, mes, dow, ref)
        if d is None:
            continue
        resultado.append((d, ok))
        ref = max(ref, d)
    return resultado


def fecha_inicial(texto, contexto):
    """La fecha con la que empieza un paso ('Mar 15: seguí…'). None si no empieza con una fecha."""
    m = _RE_INICIAL.match(sin_tildes(texto.lower()))
    if not m:
        return None, True
    return _con_dia(int(m.group(2)), m.group(3), m.group(1), contexto)
