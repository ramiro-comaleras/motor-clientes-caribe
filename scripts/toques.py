#!/usr/bin/env python3
"""Calendario de toques de Instagram de todos los casos.

Lee el "Tiempo 1" de cada casos/<slug>/contacto.md (y el arranque del Tiempo 2)
y dice qué toca cada día. Lo usa la tarea programada diaria de follows y me gusta.

Uso:
  python3 scripts/toques.py hoy [--fecha AAAA-MM-DD]       # lo que toca ese día (por defecto hoy en Panamá)
  python3 scripts/toques.py calendario                     # todos los toques de todos los casos

Lo hecho se anota con scripts/venta.py (dueño de bitacora.md y venta.json), con --por Claude.
Freno: toques/freno.json ({"hasta": "AAAA-MM-DD", "motivo": "..."}) apaga los toques hasta esa fecha
(se pone solo cuando Instagram muestra un bloqueo).

Pausas: toques/pausados.json ({"<slug>": "motivo"}) saca un caso del calendario
hasta que Rama confirme (por ejemplo, Instagram sin confirmar).
Plan corrido: toques/plan.json ({"<slug>": {"seguir": "AAAA-MM-DD", "me_gusta": "AAAA-MM-DD",
"posteos": [n, n], "historia_rama": "AAAA-MM-DD"}}) reemplaza las fechas del Tiempo 1 de contacto.md
(Rama lo pidió el 8 dic para Bocas: seguir un día, me gusta al siguiente, historia el tercero).
Cuentas: toques/cuentas.json ({"<slug>": "usuario"}) pisa el @ de contacto.md
cuando se confirmó otra cuenta.

Formato que espera de contacto.md (lo escribe el comunicador):
  CONTACTO — <Marca> · @<usuario> · ...
  1. ... · https://www.instagram.com/p/<código>/      (lista numerada de posteos)
  ## Tiempo 1 · Lunes 7 a miércoles 9 de diciembre · Calentar
  - Lunes 7: seguir @x y me gusta al posteo 3 (...).
  - Sábado 26 (24 y 25 no): me gusta al posteo 1 ...
  - Lunes 4 de enero: me gusta a un posteo nuevo si subieron algo; si no, al posteo 1. Mirar sus historias.
  ## Tiempo 2 · Miércoles 9 a sábado 12 · Responder una historia
"""
import datetime as dt
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CASOS = RAIZ / "casos"
TOQUES = RAIZ / "toques"
PANAMA = dt.timezone(dt.timedelta(hours=-5))  # Panamá no tiene horario de verano

MESES = {m: i + 1 for i, m in enumerate(
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split())}
DIAS = r"(?:lunes|martes|miércoles|miercoles|jueves|viernes|sábado|sabado|domingo)"


def salir(ok, **datos):
    print(json.dumps({"ok": ok, **datos}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)


def leer_json(ruta):
    try:
        return json.loads(ruta.read_text())
    except FileNotFoundError:
        return {}


def base(carpeta):
    """(año, mes) en que se creó el caso: el Tiempo 1 nunca es anterior."""
    est = leer_json(carpeta / "estado.json")
    creado = est.get("creado") or est.get("actualizado")
    if creado:
        return int(creado[:4]), int(creado[5:7])
    h = dt.date.today()
    return h.year, h.month


def mes_del_encabezado(encabezado):
    """Primer mes nombrado en el encabezado del Tiempo: es el mes del primer día."""
    for palabra in re.findall(r"de (\w+)", encabezado.lower()):
        if palabra in MESES:
            return MESES[palabra]
    return None


def fecha_inicio(encabezado, anio):
    """'## Tiempo 2 · Viernes 11 a lunes 14' -> fecha del primer día (mes del Tiempo 1 si falta)."""
    m = re.search(DIAS + r"\s+(\d{1,2})(?:\s+de\s+(\w+))?", encabezado, re.I)
    if not m:
        return None
    return int(m.group(1)), (MESES.get((m.group(2) or "").lower()))


def posteos(texto):
    """Lista numerada de posteos: n -> {'link', 'descripcion'} (solo antes del Tiempo 1)."""
    previo = texto.split("## Tiempo 1")[0]
    res = {}
    for linea in previo.splitlines():
        m = re.match(r"^(\d)\.\s+(.*)$", linea.strip())
        if not m:
            continue
        n, resto = int(m.group(1)), m.group(2)
        link = re.search(r"https://www\.instagram\.com/(?:p|reel)/[\w-]+/?", resto)
        desc = re.sub(r"\s*·\s*https://\S+", "", resto).strip()
        res[n] = {"link": link.group(0) if link else None, "descripcion": desc}
    return res


def leer_caso(carpeta, pausados, cuentas):
    ruta = carpeta / "contacto.md"
    if not ruta.exists():
        return None
    texto = ruta.read_text()
    slug = carpeta.name
    primera = texto.splitlines()[0] if texto else ""
    marca = re.sub(r"^CONTACTO\s*—\s*", "", primera.split("·")[0]).strip()
    m = re.search(r"@([\w.]+)", primera)
    usuario = cuentas.get(slug) or (m.group(1) if m else None)
    demo = (carpeta / "url.txt").read_text().strip() if (carpeta / "url.txt").exists() else None
    caso = {"slug": slug, "marca": marca, "usuario": usuario, "demo": demo,
            "pausado": pausados.get(slug), "toques": [], "tiempo2": None, "avisos": []}

    t1 = re.search(r"^## Tiempo 1[^\n]*\n(.*?)(?=^## )", texto, re.S | re.M)
    if not t1:
        caso["avisos"].append("contacto.md sin sección '## Tiempo 1'")
        return caso
    encabezado = re.search(r"^## Tiempo 1[^\n]*", texto, re.M).group(0)
    anio, mes_creado = base(carpeta)
    mes = mes_del_encabezado(encabezado)
    if not mes:
        caso["avisos"].append("no se pudo leer el mes del Tiempo 1")
        return caso
    if mes < mes_creado:
        anio += 1
    lista = posteos(texto)
    ultimo_dia = 0
    ultima_fecha = None
    for linea in t1.group(1).splitlines():
        m = re.match(r"^-\s*" + DIAS + r"\s+(\d{1,2})(?:\s+de\s+(\w+))?[^:]*:\s*(.*)$", linea.strip(), re.I)
        if not m:
            continue
        dia, mes_txt, accion = int(m.group(1)), (m.group(2) or "").lower(), m.group(3)
        if mes_txt in MESES:
            nuevo_mes = MESES[mes_txt]
            if nuevo_mes < mes:
                anio += 1
            mes = nuevo_mes
        elif dia < ultimo_dia:
            mes += 1
            if mes > 12:
                mes, anio = 1, anio + 1
        ultimo_dia = dia
        fecha = dt.date(anio, mes, dia)
        ultima_fecha = fecha
        baja = accion.lower()
        toque = {"fecha": fecha.isoformat(), "texto": accion, "seguir": "seguir" in baja,
                 "me_gusta": None, "nuevo_si_hay": "posteo nuevo" in baja or "más nuevo" in baja,
                 "historias": "historias" in baja}
        p = re.search(r"posteo (\d)", baja)
        if p:
            n = int(p.group(1))
            toque["me_gusta"] = {"posteo": n, **lista.get(n, {"link": None, "descripcion": "no aparece en la lista"})}
        caso["toques"].append(toque)

    corrido = leer_json(TOQUES / "plan.json").get(slug)
    if corrido:
        caso["toques"] = [{"fecha": corrido["seguir"], "texto": f"seguir @{usuario}", "seguir": True,
                           "me_gusta": None, "nuevo_si_hay": False, "historias": False}]
        for n in corrido.get("posteos", []):
            caso["toques"].append({"fecha": corrido["me_gusta"], "texto": f"me gusta al posteo {n}", "seguir": False,
                                   "me_gusta": {"posteo": n, **lista.get(n, {"link": None, "descripcion": "no aparece en la lista"})},
                                   "nuevo_si_hay": False, "historias": True})
        caso["tiempo2"] = corrido.get("historia_rama")
        caso["corrido"] = True
        return caso

    t2 = re.search(r"^## Tiempo 2[^\n]*", texto, re.M)
    if t2 and ultima_fecha:
        ini = fecha_inicio(t2.group(0), anio)
        if ini:
            dia, mes2 = ini
            mes2 = mes2 or (ultima_fecha.month if dia >= ultima_fecha.day - 7 else ultima_fecha.month % 12 + 1)
            anio2 = ultima_fecha.year + (1 if mes2 < ultima_fecha.month else 0)
            caso["tiempo2"] = dt.date(anio2, mes2, dia).isoformat()
    return caso


def todos():
    pausados = leer_json(TOQUES / "pausados.json")
    cuentas = leer_json(TOQUES / "cuentas.json")
    casos = []
    for carpeta in sorted(CASOS.iterdir()):
        if carpeta.is_dir():
            c = leer_caso(carpeta, pausados, cuentas)
            if c:
                casos.append(c)
    return casos


def hoy_panama():
    return dt.datetime.now(PANAMA).date()


def main():
    args = sys.argv[1:]
    if not args:
        salir(False, error=__doc__)
    cmd = args[0]
    if cmd == "calendario":
        salir(True, casos=todos())
    if cmd == "hoy":
        fecha = hoy_panama()
        if "--fecha" in args:
            fecha = dt.date.fromisoformat(args[args.index("--fecha") + 1])
        f = fecha.isoformat()
        hacer, pausados, historia = [], [], []
        for c in todos():
            for t in c["toques"]:
                if t["fecha"] == f:
                    item = {"slug": c["slug"], "marca": c["marca"], "usuario": c["usuario"], **t}
                    (pausados if c["pausado"] else hacer).append(
                        item if not c["pausado"] else {**item, "motivo": c["pausado"]})
            if c["tiempo2"] == f and not c["pausado"]:
                historia.append({"slug": c["slug"], "marca": c["marca"], "usuario": c["usuario"]})
        freno = leer_json(TOQUES / "freno.json")
        frenado = bool(freno.get("hasta")) and f <= freno["hasta"]
        salir(True, fecha=f, frenado=freno if frenado else None, toques=[] if frenado else hacer,
              frenados=hacer if frenado else [], pausados=pausados, responder_historia_rama=historia)
    salir(False, error="comando desconocido. " + __doc__)


if __name__ == "__main__":
    main()
