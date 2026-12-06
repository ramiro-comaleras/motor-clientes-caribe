"""Utilidades compartidas de los scripts del motor."""
import json
import os
import shutil
import sys

MOVIL = {
    "viewport": {"width": 390, "height": 844},
    "device_scale_factor": 2,
    "is_mobile": True,
    "has_touch": True,
    "user_agent": ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 "
                   "(KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1"),
}
ESCRITORIO = {
    "viewport": {"width": 1440, "height": 900},
    "device_scale_factor": 1,
    "user_agent": ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
                   "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"),
}


def salir(datos, codigo=None):
    print(json.dumps(datos, ensure_ascii=False, indent=2))
    if codigo is None:
        codigo = 0 if datos.get("ok") else 1
    sys.exit(codigo)


def a_url(objetivo):
    """Acepta una URL o una ruta a un archivo local."""
    if os.path.exists(objetivo):
        return "file://" + os.path.abspath(objetivo)
    if "://" not in objetivo:
        return "https://" + objetivo
    return objetivo


def lanzar_chromium(pw):
    """Lanza Chromium. Usa CHROMIUM_PATH o el Chromium preinstalado si el de Playwright falta."""
    args = ["--no-sandbox"]
    ruta = os.environ.get("CHROMIUM_PATH")
    candidatos = [ruta] if ruta else []
    candidatos += ["/opt/pw-browsers/chromium", shutil.which("chromium") or "", shutil.which("google-chrome") or ""]
    try:
        if not ruta:
            return pw.chromium.launch(args=args)
    except Exception as e:  # el navegador de esta versión de Playwright no está instalado
        primer_error = e
    else:
        primer_error = None
    for c in candidatos:
        if c and os.path.exists(c):
            return pw.chromium.launch(executable_path=c, args=args)
    raise RuntimeError(f"no encontré Chromium: corré 'python3 -m playwright install chromium' ({primer_error})")
