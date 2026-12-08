#!/usr/bin/env python3
"""Ficha comercial de cada caso: en qué etapa está la venta, qué toca y cuándo.

La demo lista es la mitad del trabajo. Este script lleva la otra mitad: los toques de
Instagram que da Rama, la propuesta, el sí, los cobros, la entrega y la mensualidad.
Todo queda en casos/<slug>/venta.json y, legible, en casos/<slug>/bitacora.md.

Uso:
  venta.py abrir casos/<slug> [--t1 AAAA-MM-DD] [--replan]
  venta.py abrir-todos
  venta.py anotar casos/<slug> <evento> [--fecha AAAA-MM-DD] [--nota "..."] [--por Claude]
                  [--monto N] [--medio yappy|transferencia|efectivo|paypal|otro]
                  [--instalacion N --mensual N] [--para AAAA-MM-DD] [--hasta AAAA-MM-DD]
  venta.py reporte [archivo]            (sin archivo, lee lo pegado por stdin)
  venta.py borrador casos/<slug> "<cuándo usarlo>" "<texto>"   |   borrador casos/<slug> --limpiar
  venta.py ver casos/<slug>
  venta.py lista

Eventos (lo que hizo Rama o lo que pasó):
  t1 seguí y di me gusta · t2 respondí una historia · respondio contestó · t3 conversamos
  t4 mandé la demo · seguimiento mandé el seguimiento · interes pidió precio o quiere avanzar
  llamada (con --para, queda agendada) · propuesta mandé la propuesta con números
  gano dijo que sí · cobro entró plata (--monto) · arranque empezó la entrega
  entregado web publicada · pausa · retomar · perdio · nota

Nadie envía nada desde acá: solo se anota lo que Rama ya hizo.
"""
import argparse
import sys
from datetime import date, timedelta
from pathlib import Path

from _fabrica import (CASOS, cargar_catalogo, carpeta_caso, casos_cerrados, escribir_json,
                      fecha_corta, fecha_inicial, fechas_en, hoy_panama, leer_json, precio, salir)

EVENTOS = {
    "t1": "seguí y di me gusta",
    "t2": "respondí una historia",
    "respondio": "contestó",
    "t3": "conversamos",
    "t4": "mandé la demo",
    "seguimiento": "mandé el seguimiento",
    "interes": "pidió precio o quiere avanzar",
    "llamada": "llamada",
    "propuesta": "mandé la propuesta con números",
    "gano": "cerrado: dijo que sí",
    "cobro": "cobré",
    "arranque": "arrancó la entrega",
    "entregado": "web publicada y entregada",
    "pausa": "en pausa",
    "retomar": "retomado",
    "perdio": "descartado",
    "nota": "nota",
}
ETAPAS = ["lista", "calentando", "conversando", "ofrecida", "propuesta", "ganada",
          "en-entrega", "entregada", "cuidando", "cerrada", "pausada", "perdida"]
ACCIONES = {
    "t1": "Tiempo 1 · seguir y dar me gusta",
    "t2": "Tiempo 2 · responder una historia",
    "t3": "Tiempo 3 · conversar",
    "t4": "Tiempo 4 · mandar la demo",
    "seguimiento": "Seguimiento de la demo",
    "responder": "Contestarle",
    "propuesta": "Mandar la propuesta con números",
    "seguimiento-propuesta": "Seguimiento de la propuesta",
    "llamada": "Llamada",
    "cierre": "Sin respuesta: pausar y no insistir",
    "cobrar-sena": "Cobrar la primera mitad",
    "arranque": "Arrancar la entrega",
    "entrega": "Fecha de entrega comprometida",
    "cobrar-saldo": "Cobrar la segunda mitad",
    "cobro-mensual": "Cobrar la mensualidad",
    "retomar": "Retomar el contacto",
}
ANTES_DE_OFRECER = ("lista", "calentando", "conversando", "pausada")


def _d(s):
    return date.fromisoformat(s) if s else None


def _max(*fechas):
    fechas = [f for f in fechas if f]
    return max(fechas) if fechas else None


# ---------------------------------------------------------------- estado derivado

def derivar(v, cat=None):
    """Recalcula etapa, próxima acción y plata a partir del plan y de los hechos."""
    cond = (cat or {}).get("condiciones", {})
    semanas = cond.get("entrega_semanas", 3)
    arranca = cond.get("mensual_arranca_dias", 30)
    plan = v.get("plan", {})
    t1 = _d(plan.get("t1", {}).get("desde"))
    t2 = _d(plan.get("t2", {}).get("desde"))
    tope = _d(plan.get("t4", {}).get("tope"))
    trato = v.get("trato") or {}
    inst, mens = trato.get("instalacion", 0), trato.get("mensual", 0)

    etapa, prox = "lista", (("t1", t1) if t1 else None)
    cobrado, entregado_el, mensuales = 0, None, 0
    for h in v.get("hechos", []):
        ev, f = h["evento"], _d(h["fecha"])
        if ev == "t1":
            etapa, prox = "calentando", ("t2", _max(t2, f + timedelta(days=2)))
        elif ev == "t2":
            etapa, prox = "calentando", ("t4", _max(tope, f + timedelta(days=3)))
        elif ev == "respondio":
            if etapa in ANTES_DE_OFRECER:
                etapa, prox = "conversando", ("t3", f)
            else:
                prox = ("responder", f)
        elif ev == "t3":
            etapa, prox = "conversando", ("t4", f + timedelta(days=1))
        elif ev == "t4":
            etapa, prox = "ofrecida", ("seguimiento", f + timedelta(days=4))
        elif ev == "seguimiento":
            prox = ("cierre", f + timedelta(days=7))
        elif ev == "interes":
            if etapa in ANTES_DE_OFRECER:
                etapa = "conversando"
            prox = ("propuesta", f)
        elif ev == "llamada":
            para = _d(h.get("para"))
            prox = ("llamada", para) if para else ("propuesta", f)
        elif ev == "propuesta":
            etapa, prox = "propuesta", ("seguimiento-propuesta", f + timedelta(days=3))
        elif ev == "gano":
            etapa, prox = "ganada", ("cobrar-sena", f)
        elif ev == "cobro":
            cobrado += h.get("monto", 0) or 0
            if etapa == "ganada":
                etapa, prox = "en-entrega", ("arranque", f)
            elif etapa == "entregada" and cobrado >= inst:
                etapa = "cuidando" if mens else "cerrada"
                prox = ("cobro-mensual", (entregado_el or f) + timedelta(days=arranca)) if mens else None
            elif etapa == "cuidando":
                mensuales += 1
                base = prox[1] if prox and prox[0] == "cobro-mensual" and prox[1] else f
                prox = ("cobro-mensual", base + timedelta(days=30))
        elif ev == "arranque":
            prox = ("entrega", f + timedelta(days=7 * semanas))
        elif ev == "entregado":
            entregado_el = f
            if cobrado >= inst:
                etapa = "cuidando" if mens else "cerrada"
                prox = ("cobro-mensual", f + timedelta(days=arranca)) if mens else None
            else:
                etapa, prox = "entregada", ("cobrar-saldo", f)
        elif ev == "pausa":
            hasta = _d(h.get("hasta"))
            etapa, prox = "pausada", (("retomar", hasta) if hasta else None)
        elif ev == "retomar":
            etapa, prox = "calentando", ("t2", f)
        elif ev == "perdio":
            etapa, prox = "perdida", None
        # "nota" no cambia nada

    if etapa == "ganada":
        por_cobrar = max(0, trato.get("sena", 0) - cobrado)
    elif etapa == "entregada":
        por_cobrar = max(0, inst - cobrado)
    else:
        por_cobrar = 0
    v["etapa"] = etapa
    v["proxima"] = {"accion": prox[0], "fecha": prox[1].isoformat() if prox[1] else None} if prox else None
    v["dinero"] = {"cobrado": cobrado, "por_cobrar": por_cobrar,
                   "falta_al_publicar": max(0, inst - cobrado) if etapa == "en-entrega" else 0,
                   "mrr": mens if etapa == "cuidando" else 0, "mensualidades_cobradas": mensuales}
    return v


# ---------------------------------------------------------------- abrir

def armar_plan(resumen, t1=None, creado=None):
    """Arma el plan de toques con fechas ISO. Con --t1 usa el ritmo estándar; sin él, lee las
    fechas que el comunicador escribió a mano en resumen.json."""
    tiempos = (resumen.get("contacto") or {}).get("tiempos") or []
    pasos_txt = (tiempos[0].get("pasos") if tiempos else None) or []
    avisos = []
    if t1:
        desde, hasta = t1, t1 + timedelta(days=2)
        t2d, t2h, tope = hasta, t1 + timedelta(days=5), t1 + timedelta(days=8)
    else:
        ref = creado or hoy_panama()
        r1 = fechas_en(tiempos[0].get("cuando", ""), ref) if tiempos else []
        if not r1:
            return None, ["no pude leer la fecha del Tiempo 1 en resumen.json: usá --t1 AAAA-MM-DD"]
        desde, hasta = r1[0][0], r1[-1][0]
        if not all(ok for _, ok in r1):
            avisos.append("Tiempo 1: el día de la semana escrito no coincide con la fecha")
        r2 = fechas_en(tiempos[1].get("cuando", ""), hasta) if len(tiempos) > 1 else []
        t2d, t2h = (r2[0][0], r2[-1][0]) if r2 else (hasta, hasta + timedelta(days=3))
        if not r2:
            avisos.append("Tiempo 2 sin fecha escrita: quedó a continuación del Tiempo 1")
        r4 = fechas_en(tiempos[3].get("cuando", ""), t2h) if len(tiempos) > 3 else []
        tope = r4[-1][0] if r4 else t2h + timedelta(days=3)
        if not r4:
            avisos.append("Tiempo 4 sin fecha tope escrita: quedó 3 días después del Tiempo 2")
        if not (desde <= hasta <= t2h <= tope):
            avisos.append("las fechas del plan no quedaron en orden: revisalas a mano")
    pasos, ref, k = [], desde, 0
    for txt in pasos_txt:
        f, ok = (None, True) if t1 else fecha_inicial(txt, ref - timedelta(days=1))
        if t1 and fecha_inicial(txt, desde)[0] is not None:
            f, k = desde + timedelta(days=k), k + 1  # el plan se corrió: un paso por día desde el nuevo Tiempo 1
        if f and not ok:
            avisos.append(f"paso con día de la semana que no coincide: {txt[:40]}")
        if f:
            ref = max(ref, f)
        pasos.append({"fecha": f.isoformat() if f else None, "texto": txt})
    plan = {"t1": {"desde": desde.isoformat(), "hasta": hasta.isoformat(), "pasos": pasos},
            "t2": {"desde": t2d.isoformat(), "hasta": t2h.isoformat()},
            "t4": {"tope": tope.isoformat()}}
    return plan, avisos


def abrir(caso, t1=None, replan=False):
    resumen = leer_json(caso / "resumen.json")
    if not resumen:
        return {"ok": False, "caso": caso.name, "error": "falta resumen.json: primero va la skill resumen"}
    ruta = caso / "venta.json"
    v = leer_json(ruta)
    if v and not (replan or t1):
        derivar(v, cargar_catalogo())
        return {"ok": True, "caso": caso.name, "ya_existia": True, "etapa": v["etapa"], "proxima": v["proxima"]}
    estado = leer_json(caso / "estado.json") or {}
    creado = date.fromisoformat(estado["creado"][:10]) if estado.get("creado") else None
    plan, avisos = armar_plan(resumen, t1, creado)
    if plan is None:
        return {"ok": False, "caso": caso.name, "error": avisos[0]}
    if not v:
        v = {"slug": caso.name, "hechos": [], "trato": None, "borradores": []}
    v.update({"marca": resumen.get("marca"), "instagram": (resumen.get("instagram") or "").lstrip("@"),
              "lugar": resumen.get("lugar"), "plan": plan})
    v["plan_revisar"] = avisos
    derivar(v, cargar_catalogo())
    v["actualizado"] = hoy_panama().isoformat()
    escribir_json(ruta, v)
    return {"ok": True, "caso": caso.name, "plan": {k: {a: b for a, b in x.items() if a != "pasos"} for k, x in plan.items()},
            "avisos": avisos, "etapa": v["etapa"], "proxima": v["proxima"]}


# ---------------------------------------------------------------- anotar

def anotar(caso, evento, fecha=None, nota="", monto=None, medio=None, instalacion=None, mensual=None,
           para=None, hasta=None, por="Rama"):
    if evento not in EVENTOS:
        return {"ok": False, "caso": caso.name, "error": f"evento desconocido '{evento}'. Valen: " + ", ".join(EVENTOS)}
    ruta = caso / "venta.json"
    v = leer_json(ruta)
    if not v:
        r = abrir(caso)
        if not r.get("ok"):
            return r
        v = leer_json(ruta)
    cat = cargar_catalogo()
    f = fecha or hoy_panama()
    hecho = {"fecha": f.isoformat(), "evento": evento}
    frase = EVENTOS[evento]
    if evento == "cobro":
        if not monto or monto <= 0:
            return {"ok": False, "caso": caso.name, "error": "cobro necesita --monto (lo que entró, en USD)"}
        hecho["monto"] = monto
        if medio:
            hecho["medio"] = medio
        frase = f"cobré USD {monto:g}" + (f" por {medio}" if medio else "")
    if evento == "gano":
        if instalacion is not None and mensual is not None:
            pct = cat["condiciones"]["sena_pct"]
            sena = round(instalacion * pct / 100)
            trato = {"instalacion": instalacion, "mensual": mensual, "sena": sena, "saldo": instalacion - sena,
                     "origen": "precio dicho por Rama"}
        else:
            oferta = leer_json(caso / "oferta.json")
            if not oferta:
                return {"ok": False, "caso": caso.name,
                        "error": "no hay oferta.json: armá la propuesta (skill ofertador) o pasá --instalacion y --mensual con lo que cerró Rama"}
            p = precio(oferta, cat)
            if not p.get("ok"):
                return {"ok": False, "caso": caso.name, "error": p["error"]}
            trato = {"instalacion": p["instalacion"], "mensual": p["mensual"], "sena": p["sena"], "saldo": p["saldo"],
                     "incluidos": oferta.get("incluidos", []), "origen": "catálogo v%s" % cat.get("version")}
        trato["fecha"] = f.isoformat()
        v["trato"] = trato
        frase = f"cerrado: dijo que sí (USD {trato['instalacion']:g} + {trato['mensual']:g} por mes)"
    if evento == "llamada" and para:
        hecho["para"] = para.isoformat()
        frase = f"llamada agendada para el {fecha_corta(para)}"
    if evento == "pausa" and hasta:
        hecho["hasta"] = hasta.isoformat()
        frase = f"en pausa hasta el {fecha_corta(hasta)}"
    if nota:
        hecho["nota"] = nota
    if por != "Rama":
        hecho["por"] = por
    v.setdefault("hechos", []).append(hecho)
    v["hechos"].sort(key=lambda h: h["fecha"])  # estable: respeta el orden de carga dentro del mismo día
    if evento in ("respondio", "t4", "propuesta", "gano", "perdio", "pausa"):
        v["borradores"] = []  # las respuestas preparadas eran para el momento anterior
    derivar(v, cat)
    v["actualizado"] = hoy_panama().isoformat()
    escribir_json(ruta, v)

    linea = f"- {f.isoformat()} · {frase}" + (f": {nota}" if nota and evento != "nota" else (f" {nota}" if nota else "")) + f" ({por})\n"
    bit = caso / "bitacora.md"
    previo = bit.read_text(encoding="utf-8") if bit.exists() else f"# Bitácora de contacto · {v.get('marca') or caso.name}\n\n"
    bit.write_text(previo + ("" if previo.endswith("\n") else "\n") + linea, encoding="utf-8")
    return {"ok": True, "caso": caso.name, "anotado": linea.strip(), "etapa": v["etapa"], "proxima": v["proxima"],
            "dinero": v["dinero"]}


# ---------------------------------------------------------------- reporte pegado por Rama

def reporte(texto):
    """Aplica un bloque como el que arma la Hoja de hoy:

        REPORTE 2026-12-08
        divers-paradise-bocas: t1
        coral-bay-bungalows: respondio | le gustó, pregunta por el dron
        ayanuka: cobro 395 yappy
    """
    f = hoy_panama()
    hechos, errores = [], []
    for cruda in texto.splitlines():
        linea = cruda.strip().lstrip("-•* ").strip()
        if not linea or linea.startswith("#"):
            continue
        if linea.upper().startswith("REPORTE"):
            resto = linea[7:].strip()
            if resto:
                try:
                    f = date.fromisoformat(resto[:10])
                except ValueError:
                    errores.append({"linea": cruda, "error": "no entendí la fecha del reporte: usá AAAA-MM-DD"})
            continue
        cuerpo, _, nota = linea.partition("|")
        partes = cuerpo.replace(":", " ").split()
        if len(partes) < 2:
            errores.append({"linea": cruda, "error": "esperaba '<caso>: <evento> | nota'"})
            continue
        slug, evento = partes[0], partes[1].lower()
        caso = CASOS / slug
        if not (caso / "resumen.json").exists():
            errores.append({"linea": cruda, "error": f"no existe el caso '{slug}'"})
            continue
        monto = medio = None
        if evento == "cobro":  # "<caso>: cobro 395 yappy"
            try:
                monto = float(partes[2].replace(",", "."))
            except (IndexError, ValueError):
                errores.append({"linea": cruda, "error": "un cobro lleva el monto: '%s: cobro 395 yappy'" % slug})
                continue
            medio = partes[3].lower() if len(partes) > 3 else None
        r = anotar(caso, evento, fecha=f, nota=nota.strip(), monto=monto, medio=medio)
        (hechos if r.get("ok") else errores).append(r if r.get("ok") else {"linea": cruda, "error": r.get("error")})
    return {"ok": not errores and bool(hechos), "fecha": f.isoformat(), "anotados": hechos, "errores": errores}


# ---------------------------------------------------------------- lista

def todas():
    cat = cargar_catalogo()
    filas = []
    for caso in casos_cerrados():
        v = leer_json(caso / "venta.json")
        if not v:
            continue
        derivar(v, cat)
        filas.append(v)
    return filas


def lista():
    hoy = hoy_panama()
    filas = []
    for v in todas():
        p = v.get("proxima") or {}
        fecha = p.get("fecha")
        dias = (date.fromisoformat(fecha) - hoy).days if fecha else None
        filas.append({"caso": v["slug"], "marca": v.get("marca"), "etapa": v["etapa"],
                      "proxima": ACCIONES.get(p.get("accion"), p.get("accion")), "fecha": fecha, "en_dias": dias,
                      "cobrado": v["dinero"]["cobrado"], "mrr": v["dinero"]["mrr"]})
    filas.sort(key=lambda x: (x["fecha"] is None, x["fecha"] or ""))
    tabla = "\n".join(
        f"{x['caso']:<28} {x['etapa']:<12} {(x['proxima'] or '—'):<38} "
        f"{(fecha_corta(x['fecha']) if x['fecha'] else '—'):<11} "
        f"{('hoy' if x['en_dias'] == 0 else ('hace %d d' % -x['en_dias'] if (x['en_dias'] or 0) < 0 else ('en %d d' % x['en_dias'] if x['en_dias'] else '')))}"
        for x in filas)
    return {"ok": True, "hoy": hoy.isoformat(), "casos": filas, "tabla": tabla}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("abrir"); a.add_argument("caso"); a.add_argument("--t1"); a.add_argument("--replan", action="store_true")
    sub.add_parser("abrir-todos")
    n = sub.add_parser("anotar"); n.add_argument("caso"); n.add_argument("evento")
    n.add_argument("--por", default="Rama", help="quién lo hizo: Rama (por defecto) o Claude (tarea de toques de Instagram)")
    for flag in ("--fecha", "--nota", "--medio", "--para", "--hasta"):
        n.add_argument(flag)
    for flag in ("--monto", "--instalacion", "--mensual"):
        n.add_argument(flag, type=float)
    r = sub.add_parser("reporte"); r.add_argument("archivo", nargs="?")
    b = sub.add_parser("borrador"); b.add_argument("caso"); b.add_argument("cuando", nargs="?"); b.add_argument("texto", nargs="?")
    b.add_argument("--limpiar", action="store_true")
    v = sub.add_parser("ver"); v.add_argument("caso")
    sub.add_parser("lista")
    args = ap.parse_args()

    def fecha(s, nombre):
        if not s:
            return None
        try:
            return date.fromisoformat(s)
        except ValueError:
            salir({"ok": False, "error": f"{nombre} tiene que ser AAAA-MM-DD"})

    if args.cmd == "abrir":
        salir(abrir(carpeta_caso(args.caso), fecha(args.t1, "--t1"), args.replan))
    if args.cmd == "abrir-todos":
        res = [abrir(c) for c in casos_cerrados()]
        salir({"ok": all(x.get("ok") for x in res), "abiertos": [x["caso"] for x in res if x.get("ok") and not x.get("ya_existia")],
               "ya_estaban": [x["caso"] for x in res if x.get("ya_existia")],
               "con_avisos": {x["caso"]: x["avisos"] for x in res if x.get("avisos")},
               "errores": {x["caso"]: x["error"] for x in res if not x.get("ok")}})
    if args.cmd == "anotar":
        salir(anotar(carpeta_caso(args.caso), args.evento.lower(), fecha(args.fecha, "--fecha"), args.nota or "",
                     args.monto, args.medio, args.instalacion, args.mensual, fecha(args.para, "--para"),
                     fecha(args.hasta, "--hasta"), args.por))
    if args.cmd == "reporte":
        texto = Path(args.archivo).read_text(encoding="utf-8") if args.archivo else sys.stdin.read()
        salir(reporte(texto))
    if args.cmd == "borrador":
        caso = carpeta_caso(args.caso)
        v = leer_json(caso / "venta.json")
        if not v:
            salir({"ok": False, "error": "falta venta.json: corré venta.py abrir"})
        if args.limpiar:
            v["borradores"] = []
        elif args.cuando and args.texto:
            v.setdefault("borradores", []).append({"cuando": args.cuando, "texto": args.texto})
        else:
            salir({"ok": False, "error": 'uso: borrador casos/<slug> "<cuándo usarlo>" "<texto>"'})
        escribir_json(caso / "venta.json", v)
        salir({"ok": True, "caso": caso.name, "borradores": v["borradores"]})
    if args.cmd == "ver":
        caso = carpeta_caso(args.caso)
        v = leer_json(caso / "venta.json")
        if not v:
            salir({"ok": False, "error": "falta venta.json: corré venta.py abrir"})
        derivar(v, cargar_catalogo())
        salir({"ok": True, **v})
    if args.cmd == "lista":
        salir(lista())


if __name__ == "__main__":
    main()
