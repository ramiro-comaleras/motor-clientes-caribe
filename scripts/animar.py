#!/usr/bin/env python3
"""Le pone a una demo el movimiento de Rama Lab («webs bien animadas», pedido de Rama, 8-dic-2026).

Uso:  python3 scripts/animar.py casos/<slug> [--acento "#a3232b"]

Inserta scripts/plantilla-movimiento.html antes de </body>, entre <!-- movimiento:inicio --> y
<!-- movimiento:fin --> (se puede volver a correr: reemplaza el bloque). No toca el resto.
Qué agrega, encima de los .revela que ya tenga la demo:
  · entrada del hero por partes · revelado escalonado de todo lo que no tenía .revela
  · fotos que entran con un zoom corto · texto que flota sobre las imágenes a pantalla completa
  · barra de avance arriba · cifras que cuentan · botones y tarjetas que responden al mouse
Solo anima transform y opacity, se apaga con prefers-reduced-motion y, sin JS, todo se ve.
Después de correrlo: captura.py en móvil y en escritorio; "invisibles_tras_scroll" tiene que dar [].
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
INI, FIN = "<!-- movimiento:inicio -->", "<!-- movimiento:fin -->"


def salir(ok, **k):
    print(json.dumps({"ok": ok, **k}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        salir(False, error="uso: animar.py casos/<slug> [--acento #hex]")
    index = os.path.join(args[0].rstrip("/"), "index.html")
    if not os.path.exists(index):
        salir(False, error="no existe " + index)
    h = open(index, encoding="utf-8").read()
    acento = sys.argv[sys.argv.index("--acento") + 1] if "--acento" in sys.argv else None
    if not acento:
        for n in ("rojo", "teja", "sol", "acento", "oro", "turquesa"):
            m = re.search(r"--%s:\s*(#[0-9a-fA-F]{3,8})" % n, h)
            if m:
                acento = m.group(1)
                break
    acento = acento or "#c9a24a"
    bloque = INI + "\n" + open(os.path.join(AQUI, "plantilla-movimiento.html"), encoding="utf-8").read().replace("__ACENTO__", acento).strip() + "\n" + FIN
    if INI in h:
        h = re.sub(re.escape(INI) + ".*?" + re.escape(FIN), lambda _: bloque, h, flags=re.S)
        donde = "actualizado"
    elif "</body>" in h:
        i = h.rindex("</body>")
        h = h[:i] + bloque + "\n" + h[i:]
        donde = "agregado"
    else:
        salir(False, error="index.html no tiene </body>")
    open(index, "w", encoding="utf-8").write(h)
    salir(True, index=index, movimiento=donde, acento=acento,
          sigue="captura.py en movil y escritorio con recorrido: invisibles_tras_scroll debe dar []")


if __name__ == "__main__":
    main()
