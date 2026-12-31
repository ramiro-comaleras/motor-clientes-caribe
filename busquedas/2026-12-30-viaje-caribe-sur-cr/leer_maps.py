import sys, json, re, time, urllib.parse
sys.path.insert(0, "/home/user/motor-clientes-caribe/scripts")
from _comun import ESCRITORIO, lanzar_chromium
from playwright.sync_api import sync_playwright

def lista(page, q, maxn=30):
    page.goto("https://www.google.com/maps/search/" + urllib.parse.quote(q) + "/?hl=es", timeout=60000)
    page.wait_for_timeout(5000)
    try:
        b = page.locator('button:has-text("Aceptar todo"), button:has-text("Rechazar todo")').first
        if b.count(): b.click(); page.wait_for_timeout(3000)
    except Exception: pass
    prev = -1
    for _ in range(12):
        links = page.locator('a.hfpxzc')
        n = links.count()
        if n >= maxn or n == prev: break
        prev = n
        try:
            page.locator('div[role="feed"]').evaluate("e=>e.scrollBy(0,5000)")
        except Exception: break
        page.wait_for_timeout(2500)
    out = []
    for a in page.locator('a.hfpxzc').all()[:maxn]:
        out.append({"nombre": a.get_attribute("aria-label"), "maps": a.get_attribute("href")})
    return out

def ficha(page, x):
    try:
        page.goto(x["maps"], timeout=60000)
        page.wait_for_selector("h1", timeout=20000)
        page.wait_for_timeout(2500)
        def attr(sel, at):
            l = page.locator(sel).first
            return l.get_attribute(at) if l.count() else None
        x["web"] = attr('a[data-item-id="authority"]', "href")
        tel = attr('button[data-item-id^="phone"]', "data-item-id")
        x["telefono"] = tel.split(":")[-1] if tel else None
        x["direccion"] = attr('button[data-item-id="address"]', "aria-label")
        cat = page.locator('button.DkEaL').first
        x["tipo"] = cat.inner_text() if cat.count() else None
        r = page.locator('div.F7nice').first
        t = r.inner_text() if r.count() else ""
        m = re.search(r"(\d[,.]\d)", t); x["nota"] = float(m.group(1).replace(",", ".")) if m else None
        m = re.search(r"\(([\d.,\s]+)\)", t); x["resenas"] = int(re.sub(r"\D", "", m.group(1))) if m else None
        body = page.locator('div[role="main"]').first.inner_text()[:3000]
        x["cerrado"] = ("Cerrado permanentemente" in body) or ("Cerrado temporalmente" in body)
    except Exception as e:
        x["error"] = str(e)[:150]
    return x

if __name__ == "__main__":
    salida = sys.argv[1]; qs = sys.argv[2:]
    res = {}
    with sync_playwright() as pw:
        br = lanzar_chromium(pw)
        ctx = br.new_context(locale="es-ES", **ESCRITORIO)
        page = ctx.new_page()
        for q in qs:
            try:
                l = lista(page, q)
            except Exception as e:
                res[q] = {"error": str(e)[:200]}; continue
            res[q] = [ficha(page, x) for x in l]
            print(q, len(res[q]), file=sys.stderr)
            json.dump(res, open(salida, "w"), ensure_ascii=False, indent=1)
        br.close()
