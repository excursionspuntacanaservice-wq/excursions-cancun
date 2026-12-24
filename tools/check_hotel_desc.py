"""9-dic: cada página de hotel (7 idiomas) lleva en su meta description la hora real de recogida de ESE hotel
para la salida de 8:30 AM (data/hotels-web.json, datos del operador). Evita volver al snippet genérico (0 clics en GSC)."""
import glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build as B  # noqa: E402
import hotel_pages as HP  # noqa: E402  19-dic: también los hoteles nuevos
by = {n.lower(): t for n, z, t in json.load(open(os.path.join(ROOT, "data", "hotels-web.json"), encoding="utf-8"))}
bad, n = [], 0
for disp_src, disp in list(B.TOP) + HP.new_pages(B.TOP):
    tm = by.get(disp_src.lower())
    if not tm:
        continue
    s = B.slug(disp)
    for f in glob.glob(os.path.join(ROOT, "**", f"*-{s}.html"), recursive=True):
        html = open(f, encoding="utf-8").read()
        if 'name="robots" content="noindex' in html and "hreflang" not in html:
            continue
        m = re.search(r'<meta name="description" content="([^"]*)"', html)
        n += 1
        if not m or tm[0] not in m.group(1) or "8:30 AM" not in m.group(1):
            bad.append(os.path.relpath(f, ROOT))
if bad or n < 43 * 7:
    print(f"FALLA: {len(bad)} de {n} páginas de hotel sin hora de recogida en la descripción:", *bad[:10], sep="\n  ")
    sys.exit(1)
print(f"OK: {n} páginas de hotel con hora de recogida en la descripción")
