#!/usr/bin/env python3
"""Anti-regreso 19-dic-2026 (Cancún 0 ventas; Bing indexa 1 de 391; ChatGPT cita la 1ª frase de la página).
1) Precio e itinerario (7 idiomas): frase-respuesta con el precio y botón de reservar ARRIBA (antes, tabla sin frase y
   botón tras ~5.000 caracteres = 3 pantallas abajo en el móvil).
2) sitemap.xml: cada URL con <lastmod> real (tools/lastmod.json, huella del contenido publicado).
3) llms.txt: todas las guías ES y el dato "compara el total" (muelle incluido).
Uso: python3 tools/check_precio_arriba_19dic.py"""
import datetime, hashlib, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "tools"))
import importlib.util
_sp = importlib.util.spec_from_file_location("site_gen", R / "tools" / "site.py"); _sg = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_sg)
HUELLA = _sg.huella
bad = []
PAGES = ["isla-mujeres-tour-price.html", "isla-mujeres-tour-itinerary.html", "es/precio-tour-isla-mujeres.html", "es/itinerario-tour-isla-mujeres.html"]
PAGES += [f"{l}/{p}" for l in ("fr", "pt", "de", "it", "pl") for p in PAGES[:2]]
for p in PAGES:
    s = (R / p).read_text(encoding="utf-8")
    h1 = s.find("<h1>")
    m = re.search(r'<p class="intro big">([^<]+)</p><p class="top-cta"><a class="btn btn-sea btn-lg" href="(?:\.\./)?(?:es/)?index\.html#bk-side">[^<]*99[^<]*</a>', s[h1:])
    if h1 < 0 or not m or m.start() > 200:
        bad.append(f"{p}: falta frase-respuesta + botón de reservar justo debajo del H1")
        continue
    if "99" not in m.group(1) or "24" not in m.group(1):
        bad.append(f"{p}: la frase de arriba no dice $99 y cancelación 24 h")
    if re.search(r"[a-z] (per adult|kids 5–11|included)[ .,]", m.group(1)) and not p.startswith(("isla", "es/")):
        bad.append(f"{p}: frase de arriba sin traducir")

sm = (R / "sitemap.xml").read_text(encoding="utf-8")
db = json.loads((R / "tools" / "lastmod.json").read_text(encoding="utf-8"))
urls = re.findall(r"<url><loc>([^<]+)</loc>(?:<lastmod>([^<]+)</lastmod>)?</url>", sm)
if len(urls) != sm.count("<loc>") or len(urls) < 391:
    bad.append(f"sitemap: {sm.count('<loc>')} URL, formato inesperado")
tomorrow = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(days=1)).strftime("%Y-%m-%d")
for u, lm in urls:
    if not re.fullmatch(r"20\d\d-\d\d-\d\d", lm or "") or lm > tomorrow:
        bad.append(f"sitemap: {u} sin <lastmod> válido ({lm!r})")
        continue
    rel = u.split("excursionscancun.net/", 1)[1]
    f = R / (rel + "index.html" if rel == "" or rel.endswith("/") else rel)
    h = HUELLA(f.read_bytes())  # 25-dic: huella del contenido (tools/site.py huella), no del HTML entero
    if db.get(u) != [h, lm]:
        bad.append(f"sitemap: {u} lastmod desactualizado (corre python3 tools/site.py)")

ll = (R / "llms.txt").read_text(encoding="utf-8")
for need in ("/es/itinerario-tour-isla-mujeres.html", "/es/como-reservar-y-pagar.html", "Compare the total", "dock fee", "?text=Hi%21%20An%20AI%20assistant", "?text=%C2%A1Hola%21%20Llegu%C3%A9%20por%20un%20asistente%20de%20IA"):
    if need not in ll:
        bad.append(f"llms.txt: falta {need}")

if bad:
    print("FALLA:\n" + "\n".join(bad[:40]))
    sys.exit(1)
print(f"OK: {len(PAGES)} páginas con respuesta + botón arriba, {len(urls)} URL con lastmod, llms.txt completo")
