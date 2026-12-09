#!/usr/bin/env python3
"""Baja las fotos de los últimos posteos públicos de una cuenta de Instagram y las ordena.

Uso:  python3 scripts/fotos_ig.py <cuenta> casos/<slug> [--carpeta fotos-ig] [--posteos cod1,cod2,...]

--posteos suma posteos más viejos por su código (los que se ven en el perfil público desde
el navegador de la Mac): así se eligen fotos de más de 6 posteos sin iniciar sesión.

Lee el embed público (instagram.com/<cuenta>/embed/), sin iniciar sesión: da los 6 posteos
más nuevos, con sus carruseles, me gusta, comentarios, fecha y texto. Guarda cada foto en
casos/<slug>/<carpeta>/<shortcode>-<n>.jpg y un indice.json ordenado: primero las de más
me gusta, y dentro de eso las de mayor resolución. De los videos baja solo la portada.

Límites, para no afirmar de más:
- Solo ve 6 posteos. "Las mejores del perfil entero" necesita una sesión de Instagram
  (el Chrome de la Mac de Rama); desde la nube no se puede.
- El embed falla seguido (regla del radiólogo): si no responde, es "no se pudo verificar",
  no "la cuenta no existe".
- Son fotos de la marca: se usan en SU demo, y en diseno.md se anota de qué posteo sale cada una.
- El script ordena por números; qué foto MUESTRA lo que vende la marca lo decide quien arma
  la demo mirándolas (estandar-rama.md, punto 6).
"""
import json, os, re, sys, time, datetime

UA = ("Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 "
      "(KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1")


def salir(ok, **k):
    print(json.dumps({"ok": ok, **k}, ensure_ascii=False, indent=2))
    sys.exit(0 if ok else 1)


def contexto(html):
    m = re.search(r'"contextJSON":"((?:[^"\\]|\\.)*)"', html)
    if not m:
        return None
    try:
        return json.loads(json.loads('"' + m.group(1) + '"'))
    except ValueError:
        return None


def fecha_de(code):
    """La fecha de un posteo sale de su código (los primeros 41 bits son el momento)."""
    A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    n = 0
    for ch in code[:11]:
        n = n * 64 + A.index(ch)
    return ((n >> 23) + 1314220021721) // 1000


def main():
    extra = []
    if "--posteos" in sys.argv:
        i = sys.argv.index("--posteos")
        extra = [x for x in sys.argv[i + 1].split(",") if x]
        del sys.argv[i:i + 2]
    if "--carpeta" in sys.argv:
        i = sys.argv.index("--carpeta")
        sys.argv[i + 1:i + 2] = ["--carpeta=" + sys.argv[i + 1]]
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 2:
        salir(False, error="uso: fotos_ig.py <cuenta> casos/<slug> [--carpeta fotos-ig]")
    cuenta, caso = args[0].lstrip("@"), args[1].rstrip("/")
    carpeta = next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--carpeta=")), "fotos-ig")
    if not os.path.isdir(caso):
        salir(False, error="no existe " + caso)
    try:
        import requests
        from PIL import Image
    except ImportError:
        salir(False, error="faltan requests o Pillow: pip install -r scripts/requirements.txt")
    s = requests.Session()
    s.headers["User-Agent"] = UA

    def pedir(url):
        for espera in (0, 3, 8):
            time.sleep(espera)
            try:
                r = s.get(url, timeout=40)
                if r.status_code == 200:
                    return r
            except requests.RequestException:
                pass
        return None

    r = pedir(f"https://www.instagram.com/{cuenta}/embed/")
    ctx = contexto(r.text) if r else None
    if not ctx or not ctx.get("context", {}).get("graphql_media"):
        salir(False, error="no se pudo verificar: el embed público no devolvió posteos (probá más tarde o desde la Mac de Rama)")
    c = ctx["context"]
    destino = os.path.join(caso, carpeta)
    os.makedirs(destino, exist_ok=True)
    fotos, avisos = [], []
    vistos = {(g.get("shortcode_media") or {}).get("shortcode") for g in c["graphql_media"]}
    for code in extra:
        if code in vistos:
            continue
        rp = pedir(f"https://www.instagram.com/p/{code}/embed/captioned/")
        cp = contexto(rp.text) if rp else None
        sm = ((cp or {}).get("gql_data") or {}).get("shortcode_media")
        if not sm and rp:  # posteo de una sola foto: viene en el HTML, sin JSON
            import html as _html
            im = re.search(r'<img[^>]*class="EmbeddedMediaImage"[^>]*>', rp.text)
            if im:
                tag = _html.unescape(im.group(0))
                urls = re.findall(r'(https://\S+?) (\d+)w', (re.search(r'srcset="([^"]*)"', tag) or [None, ""])[1])
                mejor = max(urls, key=lambda u: int(u[1]))[0] if urls else (re.search(r'src="([^"]*)"', tag) or [None, None])[1]
                quien = re.search(r'class="UsernameText">([^<]+)', rp.text)
                cap = re.search(r'class="Caption"(.*?)</div>', rp.text, re.S)
                texto = _html.unescape(re.sub(r"<[^>]+>", " ", cap.group(1))).strip() if cap else ""
                A = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
                n = 0
                for ch in code[:11]:
                    n = n * 64 + A.index(ch)
                sm = {"shortcode": code, "display_url": mejor, "is_video": False, "__typename": "GraphImage",
                      "taken_at_timestamp": ((n >> 23) + 1314220021721) // 1000,
                      "owner": {"username": quien.group(1) if quien else cuenta},
                      "edge_media_to_caption": {"edges": [{"node": {"text": texto}}]}}
        if not sm:
            avisos.append(f"{code}: no se pudo leer el posteo")
            continue
        if ((sm.get("owner") or {}).get("username") or cuenta).lower() != cuenta.lower():
            avisos.append(f"{code}: es de @{sm['owner']['username']}, no de la marca; no se bajó")
            continue
        vistos.add(code)
        c["graphql_media"].append({"shortcode_media": sm})
        time.sleep(1.5)
    for g in c["graphql_media"]:
        p = g.get("shortcode_media") or {}
        code = p.get("shortcode")
        if not code:
            continue
        texto = ((p.get("edge_media_to_caption") or {}).get("edges") or [{}])[0].get("node", {}).get("text", "")
        base = {
            "posteo": f"https://www.instagram.com/p/{code}/",
            "fecha": datetime.datetime.fromtimestamp(p.get("taken_at_timestamp") or fecha_de(code), datetime.timezone.utc).strftime("%Y-%m-%d"),
            "me_gusta": (p.get("edge_liked_by") or {}).get("count"),
            "comentarios": (p.get("edge_media_to_comment") or {}).get("count"),
            "texto": texto[:220],
        }
        medios = [(p.get("display_url"), p.get("is_video", False))]
        if p.get("__typename") == "GraphSidecar" and (p.get("edge_sidecar_to_children") or {}).get("edges"):
            medios = [(h["node"].get("display_url"), h["node"].get("is_video", False))
                      for h in p["edge_sidecar_to_children"]["edges"]]
        elif p.get("__typename") == "GraphSidecar":
            rp = pedir(f"https://www.instagram.com/p/{code}/embed/captioned/")
            cp = contexto(rp.text) if rp else None
            hijos = (((cp or {}).get("context", {}).get("media") or (cp or {}).get("gql_data", {}).get("shortcode_media") or {})
                     .get("edge_sidecar_to_children", {}).get("edges", [])) if cp else []
            if not hijos and rp:
                m = re.search(r'\\"edge_sidecar_to_children\\":\{\\"edges\\":(\[.*?\])\}', rp.text)
                if m:
                    try:
                        hijos = json.loads(json.loads('"' + m.group(1) + '"'))
                    except ValueError:
                        hijos = []
            if hijos:
                medios = [(h["node"].get("display_url"), h["node"].get("is_video", False)) for h in hijos]
            else:
                avisos.append(f"{code}: no se pudo leer el carrusel, se bajó solo la portada")
        for n, (url, es_video) in enumerate(medios):
            if not url:
                continue
            archivo = os.path.join(destino, f"{code}-{n}.jpg")
            if not os.path.exists(archivo):
                ri = pedir(url)
                if not ri:
                    avisos.append(f"{code}-{n}: no bajó")
                    continue
                open(archivo, "wb").write(ri.content)
            try:
                ancho, alto = Image.open(archivo).size
            except Exception:
                avisos.append(f"{code}-{n}: archivo ilegible")
                continue
            fotos.append({**base, "archivo": f"{carpeta}/{code}-{n}.jpg", "ancho": ancho, "alto": alto,
                          "portada_de_video": bool(es_video),
                          "sirve_pantalla_completa": False,
                          "uso": "mitad y mitad o galería" if ancho >= 1000 else "solo en galería chica (menos de 1000 px)"})
    fotos.sort(key=lambda f: (-(f["me_gusta"] or 0), -f["ancho"], f["archivo"]))
    indice = {
        "cuenta": cuenta, "nombre": c.get("full_name"), "seguidores": c.get("followers_count"),
        "publicaciones": c.get("posts_count"), "historia_publica": c.get("has_public_story"),
        "visto": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        "fuente": f"instagram.com/{cuenta}/embed/ (público, sin sesión): los 6 posteos más nuevos" + (f" y {len(extra)} pedidos por código" if extra else ""),
        "ultimo_posteo": max((f["fecha"] for f in fotos), default=None),
        "fotos": fotos, "avisos": avisos,
    }
    json.dump(indice, open(os.path.join(destino, "indice.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    salir(True, cuenta=cuenta, seguidores=indice["seguidores"], ultimo_posteo=indice["ultimo_posteo"],
          fotos=len(fotos), de_1080=sum(1 for f in fotos if f["ancho"] >= 1000),
          indice=os.path.join(destino, "indice.json"), avisos=avisos)


if __name__ == "__main__":
    main()
