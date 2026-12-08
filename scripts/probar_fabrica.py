#!/usr/bin/env python3
"""Prueba de punta a punta de la fábrica, con un caso inventado y en una carpeta temporal.

Uso: python3 scripts/probar_fabrica.py

No toca ningún caso real. Corre el recorrido completo (abrir → toques → propuesta → sí → cobros →
entrega → mensualidad) y revisa que cada paso deje lo que tiene que dejar. Corréla antes y después
de cambiar cualquier script de la fábrica.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
hechas = 0


def correr(raiz, script, *args, hoy=None, entrada=None, entorno=None):
    env = dict(os.environ)
    env.update(entorno or {})
    if hoy:
        env["FABRICA_HOY"] = hoy
    r = subprocess.run([sys.executable, str(raiz / "scripts" / script), *args], capture_output=True, text=True,
                       env=env, input=entrada, cwd=str(raiz))
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        raise SystemExit(f"{script} {' '.join(args)} no devolvió JSON:\n{r.stdout}\n{r.stderr}")


def ok(cond, que, detalle=None):
    global hechas
    if not cond:
        print(json.dumps({"ok": False, "fallo": que, "detalle": detalle}, ensure_ascii=False, indent=2, default=str))
        sys.exit(1)
    hechas += 1


def vercel_de_mentira(sitio):
    """Un servidor local que contesta como la API de Vercel y sirve el sitio, para probar la publicación."""
    import threading
    from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
    pedidos = []

    class H(BaseHTTPRequestHandler):
        def log_message(self, *a):
            pass

        def _json(self, datos, codigo=200):
            cuerpo = json.dumps(datos).encode()
            self.send_response(codigo)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(cuerpo)))
            self.end_headers()
            self.wfile.write(cuerpo)

        def do_POST(self):
            crudo = self.rfile.read(int(self.headers.get("Content-Length") or 0))
            if self.path.startswith("/v13/deployments"):
                pedidos.append(("POST", self.path, json.loads(crudo)))
                return self._json({"id": "dpl_prueba", "readyState": "READY", "alias": []})
            pedidos.append(("POST", self.path, self.headers.get("x-vercel-digest")))
            self._json({})

        def do_GET(self):
            pedidos.append(("GET", self.path, None))
            if self.path.startswith("/v9/projects/") and "/domains" in self.path:
                return self._json({"domains": [{"name": "%s:%d" % self.server.server_address}]})
            if self.path.startswith("/v9/projects/"):
                return self._json({"ssoProtection": None, "passwordProtection": None})
            f = sitio / self.path.strip("/") / "index.html"
            if f.is_file():
                cuerpo = f.read_bytes()
                self.send_response(200)
                self.send_header("Content-Length", str(len(cuerpo)))
                self.end_headers()
                return self.wfile.write(cuerpo)
            self._json({"error": "no"}, 404)

    srv = ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, srv.server_address[1], pedidos


def sembrar(raiz):
    from PIL import Image
    shutil.copytree(AQUI, raiz / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
    (raiz / "fabrica").mkdir()
    shutil.copy(AQUI.parent / "fabrica" / "catalogo.json", raiz / "fabrica" / "catalogo.json")
    cat = json.loads((raiz / "fabrica" / "catalogo.json").read_text(encoding="utf-8"))
    cat["confirmado"] = False
    # La prueba no depende del catálogo real: arranca sin confirmar y con un complemento sin precio.
    cat["confirmado_el"] = None
    cat["complementos"]["video-dron"]["instalacion"] = None
    (raiz / "fabrica" / "catalogo.json").write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
    caso = raiz / "casos" / "hotel-de-prueba"
    caso.mkdir(parents=True)
    (caso / "estado.json").write_text(json.dumps({"slug": "hotel-de-prueba", "creado": "2026-12-01T10:00:00+00:00",
                                                    "siguiente": "humano", "historial": []}), encoding="utf-8")
    (caso / "url.txt").write_text("https://hotel-de-prueba-ramalab.vercel.app\n", encoding="utf-8")
    for nombre, color in (("antes-movil.png", "#8899aa"), ("despues-movil.png", "#114455")):
        Image.new("RGB", (780, 1688), color).save(caso / nombre)
    resumen = {
        "marca": "Hotel de Prueba", "tipo": "Hotel boutique inventado", "lugar": "Isla Colón, Bocas del Toro, Panamá",
        "instagram": "hoteldeprueba", "demo": "https://hotel-de-prueba-ramalab.vercel.app",
        "portada": {"antes": "antes-movil.png", "despues": "despues-movil.png"},
        "preguntas_llamada": ["¿Cuántas reservas llegan por agencias?"],
        "contacto": {
            "idioma": "Los mensajes van de tú.", "antes": "Antes del tiempo 4 mirá que la web siga igual.",
            "tiempos": [
                {"titulo": "Calentar", "cuando": "Lun 7 a mié 9 de diciembre",
                 "pasos": ["Lun 7: seguí @hoteldeprueba y me gusta al posteo del muelle: https://www.instagram.com/p/AAA/",
                           "Mar 8: me gusta al posteo de la piscina.", "Mié 9: me gusta al reel del atardecer.",
                           "Nada más: sin comentar todavía."], "mensajes": []},
                {"titulo": "Responder una historia", "cuando": "Mié 9 a sáb 12", "pasos": ["Una sola respuesta."],
                 "mensajes": [["Si suben el muelle", "¡Qué muelle! ¿Se puede llegar en kayak?"]]},
                {"titulo": "Conversar", "cuando": "Si contestan", "pasos": ["Sin vender."],
                 "mensajes": [["Para presentarte", "Vivo acá en Bocas y hago video con dron."]]},
                {"titulo": "El ofrecimiento", "cuando": "Cuando está caliente (o el mar 15 si nunca contestaron)",
                 "pasos": ["Mirá la web antes."],
                 "mensajes": [["DM", "Te armé cómo podría verse: https://hotel-de-prueba-ramalab.vercel.app"],
                              ["Seguimiento a los 4 días sin respuesta", "Te lo dejo de nuevo por si se perdió."]]}],
            "si_contestan": [["«¿Cuánto cuesta?»", "Lo vemos en 15 minutos y te mando una propuesta con números."]],
            "si_no_contestan": "Si no contestan, no insistas."}}
    (caso / "resumen.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")
    oferta = {"slug": "hotel-de-prueba", "marca": "Hotel de Prueba", "idioma": "es", "medido": "2026-12-01",
              "titular": "Tu reserva directa, a un toque", "bajada": "Una web nueva con la reserva al frente y WhatsApp que responde.",
              "vimos": [{"titulo": "El botón de reservar queda lejos", "dato": "En el celular, el primer botón de reservar aparece después de cuatro pantallas."}],
              "propuesta": ["Reserva en la primera pantalla.", "WhatsApp con el texto ya escrito."],
              "incluidos": ["reservas"], "opcionales": ["video-dron", "contenido"]}
    (caso / "oferta.json").write_text(json.dumps(oferta, ensure_ascii=False, indent=2), encoding="utf-8")
    return caso


def main():
    tmp = Path(tempfile.mkdtemp(prefix="fabrica-prueba-"))
    try:
        caso = sembrar(tmp)
        C = "casos/hotel-de-prueba"

        r = correr(tmp, "venta.py", "abrir", C, hoy="2026-12-05")
        ok(r["ok"] and r["etapa"] == "lista" and r["proxima"] == {"accion": "t1", "fecha": "2026-12-07"}, "abrir lee el Tiempo 1", r)
        ok(r["plan"]["t2"] == {"desde": "2026-12-09", "hasta": "2026-12-12"} and r["plan"]["t4"]["tope"] == "2026-12-15", "abrir lee Tiempo 2 y tope", r)

        r = correr(tmp, "hoy.py", hoy="2026-12-06")
        ok(r["ok"] and r["para_hoy"] == [] and r["manana"], "el día anterior no hay toques", r)
        # el Tiempo 1 lo hace la tarea de toques de Instagram: la hoja no se lo carga a Rama
        r = correr(tmp, "hoy.py", hoy="2026-12-08")
        ok(r["para_hoy"] == [] and len(r["tiempo1"]) == 1 and r["tiempo1"][0]["atraso_dias"] == 1 and not r["frenado"],
           "el Tiempo 1 va aparte, no como tarea de Rama", r)
        d = json.loads((tmp / "fabrica" / "hoy.json").read_text(encoding="utf-8"))
        ok(d["tiempo1"][0]["pasos"][0] == {"dia": "Hoy", "texto": "Seguí @hoteldeprueba y me gusta al posteo del muelle: https://www.instagram.com/p/AAA/"},
           "el primer paso queda para hoy y sin la fecha vieja", d["tiempo1"][0]["pasos"])
        ok("__DATOS__" not in (tmp / "fabrica" / "hoy.html").read_text(encoding="utf-8"), "la hoja incrusta los datos")
        (tmp / "toques").mkdir()
        (tmp / "toques" / "freno.json").write_text(json.dumps({"hasta": "2026-12-31", "motivo": "Instagram limitó los follows."}), encoding="utf-8")
        r = correr(tmp, "hoy.py", hoy="2026-12-08")
        ok(r["frenado"] and r["tiempo1"][0]["estado"].startswith("Frenado") and "frenados" in r["avisos"][0], "con freno.json la hoja avisa que los toques están frenados", r)
        (tmp / "toques" / "freno.json").unlink()
        (tmp / "toques" / "pausados.json").write_text(json.dumps({"hotel-de-prueba": "Instagram sin confirmar"}), encoding="utf-8")
        r = correr(tmp, "hoy.py", hoy="2026-12-08")
        ok(not r["frenado"] and r["tiempo1"][0]["estado"] == "En pausa para esta marca: Instagram sin confirmar", "pausados.json se ve en la hoja", r)
        (tmp / "toques" / "pausados.json").unlink()

        r = correr(tmp, "venta.py", "anotar", C, "t1", "--por", "Claude", "--nota", "seguí @hoteldeprueba y me gusta al posteo 1", hoy="2026-12-08")
        ok(r["ok"] and r["etapa"] == "calentando" and r["proxima"] == {"accion": "t2", "fecha": "2026-12-10"},
           "t1 hecho un día tarde corre el Tiempo 2", r)
        ok("(Claude)" in (caso / "bitacora.md").read_text(encoding="utf-8"), "la bitácora dice quién dio el toque")
        r = correr(tmp, "hoy.py", hoy="2026-12-09")
        ok(r["para_hoy"] == [] and r["tiempo1"] == [] and r["manana"], "con el Tiempo 1 hecho, a Rama le toca recién el Tiempo 2", r)
        r = correr(tmp, "hoy.py", hoy="2026-12-10")
        ok(len(r["para_hoy"]) == 1 and r["para_hoy"][0]["que"].startswith("Tiempo 2"), "el Tiempo 2 sí es tarea de Rama", r)

        r = correr(tmp, "venta.py", "reporte", entrada="hotel-de-prueba: t2\nno-existe: t1\nhotel-de-prueba: cobro\n", hoy="2026-12-10")
        ok(not r["ok"] and len(r["anotados"]) == 1 and len(r["errores"]) == 2, "el reporte anota lo bueno y devuelve los errores", r)
        ok(r["anotados"][0]["proxima"] == {"accion": "t4", "fecha": "2026-12-15"}, "sin respuesta, el ofrecimiento va en la fecha tope", r)

        r = correr(tmp, "venta.py", "anotar", C, "respondio", "--nota", "le gustó el muelle", hoy="2026-12-11")
        ok(r["etapa"] == "conversando" and r["proxima"]["accion"] == "t3", "si contesta, toca conversar", r)
        correr(tmp, "venta.py", "borrador", C, "Respuesta a lo del muelle", "¡Gracias! Vivo acá en Bocas.")
        correr(tmp, "hoy.py", hoy="2026-12-11")
        d = json.loads((tmp / "fabrica" / "hoy.json").read_text(encoding="utf-8"))
        ok(d["hoy"][0]["mensajes"][0] == ["Respuesta a lo del muelle", "¡Gracias! Vivo acá en Bocas."], "el borrador del vendedor va primero", d["hoy"][0]["mensajes"])
        correr(tmp, "venta.py", "anotar", C, "t3", hoy="2026-12-11")
        r = correr(tmp, "venta.py", "anotar", C, "t4", hoy="2026-12-12")
        ok(r["etapa"] == "ofrecida" and r["proxima"] == {"accion": "seguimiento", "fecha": "2026-12-16"}, "demo enviada: seguimiento a los 4 días", r)
        correr(tmp, "hoy.py", hoy="2026-12-16")
        d = json.loads((tmp / "fabrica" / "hoy.json").read_text(encoding="utf-8"))
        ok([m[0] for m in d["hoy"][0]["mensajes"]] == ["Seguimiento a los 4 días sin respuesta"], "el seguimiento usa su mensaje", d["hoy"][0]["mensajes"])

        # propuesta: borrador mientras el catálogo no esté confirmado
        r = correr(tmp, "propuesta.py", C, hoy="2026-12-16")
        ok(r["ok"] and r["borrador"] and r["precio"] == {"instalacion": 1440, "mensual": 250, "sena": 720, "saldo": 720} and r["en_sitio"] is None,
           "la propuesta suma sistema + reservas y queda en borrador", r)
        pagina = (caso / "propuesta.html").read_text(encoding="utf-8")
        ok("BORRADOR" in pagina and "1.440" in pagina and "se cotiza aparte" in pagina and "Por Yappy o por transferencia." in pagina,
           "la página lleva franja, precio, dron sin precio y pago de Panamá")
        r = correr(tmp, "venta.py", "anotar", C, "interes", hoy="2026-12-16")
        correr(tmp, "hoy.py", hoy="2026-12-16")
        d = json.loads((tmp / "fabrica" / "hoy.json").read_text(encoding="utf-8"))
        ok(d["hoy"][0]["accion"] == "propuesta" and "borrador" in d["hoy"][0]["nota"] and d["hoy"][0]["propuesta"] is None and d["avisos"],
           "sin precios confirmados la hoja no da el link de la propuesta", d["hoy"][0])

        cat = json.loads((tmp / "fabrica" / "catalogo.json").read_text(encoding="utf-8"))
        cat["confirmado"] = True
        (tmp / "fabrica" / "catalogo.json").write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")
        r = correr(tmp, "propuesta.py", C, hoy="2026-12-16")
        ok(r["ok"] and not r["borrador"] and r["en_sitio"] and (tmp / r["en_sitio"]).exists(), "confirmado: la propuesta pasa a fabrica/sitio", r)
        ok("BORRADOR" not in (tmp / r["en_sitio"]).read_text(encoding="utf-8"), "la publicada no lleva franja")
        ruta = r["ruta_publica"]
        r = correr(tmp, "publicar_propuestas.py", "--simular")
        ok(r["ok"] and f"{ruta.strip('/')}/index.html" in r["archivos"] and "robots.txt" in r["archivos"] and "index.html" in r["archivos"],
           "el sitio de propuestas lleva la propuesta, robots y una portada neutra", r)
        vercel, puerto, pedidos = vercel_de_mentira(tmp / "fabrica" / "sitio")
        try:
            r = correr(tmp, "publicar_propuestas.py", entorno={
                "VERCEL_TOKEN": "prueba", "VERCEL_API": f"http://127.0.0.1:{puerto}", "VERCEL_ESQUEMA": "http",
                "NO_PROXY": "127.0.0.1,localhost", "no_proxy": "127.0.0.1,localhost"})
        finally:
            vercel.shutdown()
        ok(r["ok"] and r["publica"] and r["url"] == f"http://127.0.0.1:{puerto}", "publica contra un Vercel de mentira", r)
        subidos = [x for x in pedidos if x[0] == "POST" and x[1].startswith("/v2/files")]
        despliegue = next(x[2] for x in pedidos if x[0] == "POST" and x[1].startswith("/v13/deployments"))
        ok(len(subidos) == 3 and despliegue["name"] == "ramalab-propuestas" and despliegue["target"] == "production"
           and sorted(f["file"] for f in despliegue["files"]) == sorted(r["archivos"]), "sube cada archivo y arma el deployment", despliegue)
        ok((tmp / "fabrica" / "sitio-url.txt").read_text(encoding="utf-8").strip() == r["url"], "guarda la dirección del sitio de propuestas")
        (tmp / "fabrica" / "sitio-url.txt").write_text("https://propuestas.ejemplo.test\n", encoding="utf-8")
        correr(tmp, "hoy.py", hoy="2026-12-16")
        d = json.loads((tmp / "fabrica" / "hoy.json").read_text(encoding="utf-8"))
        ok(d["hoy"][0]["propuesta"] == "https://propuestas.ejemplo.test" + ruta and ruta in d["hoy"][0]["mensajes"][0][1],
           "con precios confirmados la hoja da el link y el mensaje", d["hoy"][0])

        correr(tmp, "venta.py", "anotar", C, "propuesta", hoy="2026-12-16")
        r = correr(tmp, "venta.py", "anotar", C, "gano", hoy="2026-12-18")
        ok(r["etapa"] == "ganada" and r["proxima"]["accion"] == "cobrar-sena" and r["dinero"]["por_cobrar"] == 720, "el sí deja la seña por cobrar", r)
        r = correr(tmp, "venta.py", "reporte", entrada="REPORTE 2026-12-19\nhotel-de-prueba: cobro 720 yappy\n", hoy="2026-12-19")
        ok(r["ok"] and r["anotados"][0]["etapa"] == "en-entrega" and r["anotados"][0]["dinero"]["cobrado"] == 720, "la seña pasa el caso a entrega", r)
        r = correr(tmp, "venta.py", "anotar", C, "arranque", hoy="2026-12-20")
        ok(r["proxima"] == {"accion": "entrega", "fecha": "2027-01-10"}, "la entrega queda a tres semanas", r)
        r = correr(tmp, "venta.py", "anotar", C, "entregado", hoy="2027-01-08")
        ok(r["etapa"] == "entregada" and r["proxima"]["accion"] == "cobrar-saldo" and r["dinero"]["por_cobrar"] == 720, "al publicar toca el saldo", r)
        r = correr(tmp, "venta.py", "anotar", C, "cobro", "--monto", "720", "--medio", "transferencia", hoy="2027-01-09")
        ok(r["etapa"] == "cuidando" and r["dinero"]["mrr"] == 250 and r["proxima"] == {"accion": "cobro-mensual", "fecha": "2027-02-07"},
           "con el saldo arranca la mensualidad al mes de publicar", r)
        r = correr(tmp, "venta.py", "anotar", C, "cobro", "--monto", "250", hoy="2027-02-08")
        ok(r["proxima"] == {"accion": "cobro-mensual", "fecha": "2027-03-09"} and r["dinero"]["cobrado"] == 1690, "la mensualidad se repite cada 30 días", r)
        r = correr(tmp, "hoy.py", hoy="2027-02-08")
        ok(r["numeros"]["ventas"] == 1 and r["plata"]["mrr"] == 250 and r["plata"]["cobrado"] == 1690, "la hoja suma la plata", r)

        # lo que la propuesta no deja pasar
        o = json.loads((caso / "oferta.json").read_text(encoding="utf-8"))
        for campo, texto, que in (("bajada", "Mirá, acá tenés tu web nueva.", "voseo"),
                                  ("titular", "Te garantizamos más reservas", "promesa")):
            malo = dict(o, **{campo: texto})
            (caso / "oferta.json").write_text(json.dumps(malo, ensure_ascii=False), encoding="utf-8")
            r = correr(tmp, "propuesta.py", C)
            ok(not r["ok"], f"la propuesta frena el texto con {que}", r)
        malo = dict(o, incluidos=["video-dron"])
        (caso / "oferta.json").write_text(json.dumps(malo, ensure_ascii=False), encoding="utf-8")
        r = correr(tmp, "propuesta.py", C)
        ok(not r["ok"] and "sin precio" in r["error"], "nadie inventa el precio de un complemento que no lo tiene", r)

        r = correr(tmp, "catalogo.py", "validar")
        ok(r["ok"], "el catálogo pasa su propia revisión", r)
        r = correr(tmp, "venta.py", "lista", hoy="2027-02-08")
        ok(r["ok"] and r["casos"][0]["etapa"] == "cuidando", "lista muestra la etapa", r)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps({"ok": True, "pruebas": hechas}, ensure_ascii=False))


if __name__ == "__main__":
    main()
