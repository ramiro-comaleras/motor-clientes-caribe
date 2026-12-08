#!/usr/bin/env python3
"""El catálogo de la fábrica: qué se vende, a cuánto y en qué condiciones (fabrica/catalogo.json).

Uso:
  catalogo.py ver
  catalogo.py validar
  catalogo.py confirmar --por "Rama"          (solo cuando Rama dijo «precios ok»)
  catalogo.py precio <sistema|complemento> --instalacion N --mensual N --fuente "Rama, 8-dic-2026"
  catalogo.py conocimiento                     (escribe fabrica/conocimiento-ventas.md)

Los precios los pone Rama. Ningún agente los cambia por su cuenta ni hace descuentos:
si un cliente pide otra cosa, se le pregunta a Rama y él decide.
"""
import argparse
import re

from _fabrica import CATALOGO, FABRICA, cargar_catalogo, escribir_json, hoy_panama, miles, salir


def validar(cat):
    err = []
    num = lambda x: isinstance(x, (int, float)) and not isinstance(x, bool) and x >= 0
    if not isinstance(cat.get("confirmado"), bool):
        err.append("'confirmado' tiene que ser true o false")
    sis = cat.get("sistema") or {}
    if not (num(sis.get("instalacion")) and num(sis.get("mensual"))):
        err.append("el sistema necesita 'instalacion' y 'mensual' en números")
    for idioma in ("es", "en"):
        for k in ("nombre", "incluye", "mensual_incluye"):
            if not (sis.get(k) or {}).get(idioma):
                err.append(f"al sistema le falta '{k}' en {idioma}")
        if len((cat.get("preguntas") or {}).get(idioma) or []) < 3:
            err.append(f"faltan preguntas frecuentes en {idioma}")
    for cid, c in (cat.get("complementos") or {}).items():
        for k in ("instalacion", "mensual"):
            if c.get(k) is not None and not num(c.get(k)):
                err.append(f"complemento {cid}: '{k}' es un número o null (sin precio)")
        for idioma in ("es", "en"):
            if not (c.get("nombre") or {}).get(idioma) or not (c.get("detalle") or {}).get(idioma):
                err.append(f"complemento {cid}: falta nombre o detalle en {idioma}")
        if not c.get("fuente"):
            err.append(f"complemento {cid}: falta 'fuente' (de dónde sale el precio)")
    cond = cat.get("condiciones") or {}
    for k in ("sena_pct", "entrega_semanas", "mensual_arranca_dias", "aviso_dias", "validez_dias"):
        if not num(cond.get(k)):
            err.append(f"condiciones: falta '{k}'")
    campos = {"propuesta": {"url"}, "seguimiento-propuesta": set(), "cobrar-sena": {"sena"},
              "cobrar-saldo": {"saldo", "mensual"}, "cobro-mensual": {"mensual"}}
    for clave, permitidos in campos.items():
        m = (cat.get("mensajes") or {}).get(clave)
        if not m:
            err.append(f"falta el mensaje '{clave}'")
            continue
        for idioma in ("es", "en"):
            usados = set(re.findall(r"\{(\w+)\}", m.get(idioma, "")))
            if not m.get(idioma):
                err.append(f"mensaje '{clave}': falta en {idioma}")
            elif not usados <= permitidos:
                err.append(f"mensaje '{clave}' ({idioma}): campos que no existen: {sorted(usados - permitidos)}")
    marca = cat.get("marca") or {}
    if not marca.get("instagram"):
        err.append("marca: falta el Instagram de Rama")
    if marca.get("whatsapp") and not re.fullmatch(r"\d{8,15}", str(marca["whatsapp"])):
        err.append("marca: el WhatsApp va solo con números, con código de país")
    return err


def tabla(cat):
    filas = [("sistema", cat["sistema"]["nombre"]["es"], cat["sistema"]["instalacion"], cat["sistema"]["mensual"])]
    filas += [(cid, c["nombre"]["es"], c.get("instalacion"), c.get("mensual")) for cid, c in cat["complementos"].items()]
    p = lambda x: "sin precio" if x is None else f"USD {miles(x)}"
    return "\n".join(f"{i:<18} {n:<52} {p(a):>10}  + {p(b):>10}/mes" for i, n, a, b in filas)


def conocimiento(cat):
    """Lo que tiene que saber quien contesta por Rama (el vendedor, o un asistente de WhatsApp Business)."""
    ok = cat.get("confirmado")
    sis, cond, marca = cat["sistema"], cat["condiciones"], cat["marca"]
    L = ["# Rama Lab · lo que sabe el asistente de ventas", "",
         f"Generado por `scripts/catalogo.py conocimiento` el {hoy_panama().isoformat()} a partir de `fabrica/catalogo.json`. No lo edites a mano.", "",
         "## Quién es", "",
         "Rama vive en Bocas del Toro (Panamá) y tiene Rama Lab: video con dron, webs con reserva directa y asistentes de WhatsApp para hoteles, tours e inmobiliarias del Caribe.",
         f"Web: {marca['web']} · Instagram: @{marca['instagram']}", "",
         "## Qué vende", "", f"**{sis['nombre']['es']}**", ""]
    L += [f"- {x}" for x in sis["incluye"]["es"]]
    L += ["", "Cada mes:", ""] + [f"- {x}" for x in sis["mensual_incluye"]["es"]]
    L += ["", "## Precios", ""]
    if ok:
        L += [f"- Sistema: USD {miles(sis['instalacion'])} una sola vez + USD {miles(sis['mensual'])} por mes."]
        for c in cat["complementos"].values():
            if c.get("instalacion") is None:
                L.append(f"- {c['nombre']['es']}: se cotiza aparte (lo ve Rama).")
            else:
                partes = ([f"USD {miles(c['instalacion'])}"] if c["instalacion"] else []) + ([f"USD {miles(c['mensual'])} por mes"] if c["mensual"] else [])
                L.append(f"- {c['nombre']['es']}: {' + '.join(partes)}. {c['detalle']['es']}")
    else:
        L += ["Los precios todavía no están confirmados por Rama. **No digas ningún número.** Respondé: «Depende de lo que necesites; Rama te manda la propuesta con números»."]
    L += ["", "## Condiciones", "",
          f"- Pago: {cond['sena_pct']} % para empezar y el resto cuando la web está publicada.",
          f"- Entrega: {cond['entrega_semanas']} semanas desde que están los datos reales (fotos, precios, horarios).",
          f"- La mensualidad empieza {cond['mensual_arranca_dias']} días después de publicar. Sin permanencia: se avisa con {cond['aviso_dias']} días.",
          "- En Panamá se paga por Yappy o transferencia; desde otro país, por transferencia bancaria internacional. Los datos de pago los manda Rama, nunca el asistente.",
          "", "## Preguntas frecuentes", ""]
    for q, a in cat["preguntas"]["es"]:
        L += [f"**{q}** {a}", ""]
    L += ["## Reglas", "",
          "1. No prometas reservas, ventas ni ingresos. Rama no garantiza resultados.",
          "2. No hagas descuentos ni cambies precios, plazos o condiciones. Si piden algo distinto: «Se lo paso a Rama y te contesta él».",
          "3. No pidas ni recibas datos de pago. No mandes números de cuenta.",
          "4. Si preguntan algo que no está acá, no inventes: «Te lo confirma Rama».",
          "5. Pasale la conversación a Rama cuando: quieren empezar, piden una llamada, piden un precio especial, están molestos o preguntan por algo fuera del catálogo.",
          "6. Hablá en el idioma de la persona. En español, de tú (Panamá, Costa Rica, Colombia); nunca de vos.", ""]
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("ver"); sub.add_parser("validar"); sub.add_parser("conocimiento")
    c = sub.add_parser("confirmar"); c.add_argument("--por", required=True)
    p = sub.add_parser("precio"); p.add_argument("item"); p.add_argument("--instalacion", type=float, required=True)
    p.add_argument("--mensual", type=float, required=True); p.add_argument("--fuente", required=True)
    args = ap.parse_args()
    cat = cargar_catalogo()

    if args.cmd == "ver":
        salir({"ok": True, "confirmado": cat["confirmado"], "confirmado_el": cat.get("confirmado_el"), "tabla": tabla(cat)})
    if args.cmd == "validar":
        err = validar(cat)
        salir({"ok": not err, "errores": err, "confirmado": cat.get("confirmado")})
    err = validar(cat)
    if err:
        salir({"ok": False, "error": "el catálogo no pasa la revisión", "errores": err})
    if args.cmd == "confirmar":
        cat["confirmado"], cat["confirmado_el"] = True, f"{hoy_panama().isoformat()} · {args.por}"
        escribir_json(CATALOGO, cat)
        salir({"ok": True, "confirmado": True, "confirmado_el": cat["confirmado_el"],
               "sigue": "python3 scripts/propuesta.py --todas  y después  python3 scripts/publicar_propuestas.py"})
    if args.cmd == "precio":
        destino = cat["sistema"] if args.item == "sistema" else cat["complementos"].get(args.item)
        if destino is None:
            salir({"ok": False, "error": f"no existe '{args.item}'. Valen: sistema, " + ", ".join(cat["complementos"])})
        entero = lambda x: int(x) if float(x).is_integer() else x
        antes = {"instalacion": destino.get("instalacion"), "mensual": destino.get("mensual")}
        destino["instalacion"], destino["mensual"], destino["fuente"] = entero(args.instalacion), entero(args.mensual), args.fuente
        cat["actualizado"] = hoy_panama().isoformat()
        escribir_json(CATALOGO, cat)
        salir({"ok": True, "item": args.item, "antes": antes, "ahora": {"instalacion": destino["instalacion"], "mensual": destino["mensual"]},
               "sigue": "python3 scripts/propuesta.py --todas"})
    if args.cmd == "conocimiento":
        ruta = FABRICA / "conocimiento-ventas.md"
        ruta.write_text(conocimiento(cat), encoding="utf-8")
        salir({"ok": True, "salida": "fabrica/conocimiento-ventas.md", "con_precios": bool(cat.get("confirmado"))})


if __name__ == "__main__":
    main()
