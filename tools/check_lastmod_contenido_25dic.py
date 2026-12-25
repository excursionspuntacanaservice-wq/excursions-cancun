#!/usr/bin/env python3
"""Anti-regreso 25-dic-2026: <lastmod> del sitemap = fecha del último cambio de CONTENIDO, no de plantilla.
Bing Webmaster 25-dic: 1,9K URL descubiertas, 9 indexadas; las guías llevan "Discovered but not crawled" desde el 29-nov.
El sitemap decía que las 1.857 URL habían cambiado el mismo día (24-dic) porque la huella era del HTML entero y cualquier
cambio de pie, script o versión de CSS movía todas las fechas. Bing usa <lastmod> para elegir qué rastrear y deja de
fiarse cuando no es verdad. Uso: python3 tools/check_lastmod_contenido_25dic.py"""
import importlib.util, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(R / "tools"))
sp = importlib.util.spec_from_file_location("site_gen", R / "tools" / "site.py")
sg = importlib.util.module_from_spec(sp); sp.loader.exec_module(sg)
bad = []
raw = (R / "isla-mujeres-tour-price.html").read_bytes()
s = raw.decode("utf-8")
h = sg.huella(raw)
# 1) la plantilla no mueve la fecha: pie, scripts, versión de css y cabecera fuera de <main>
tpl = s.replace("</footer>", "<p>cambio de pie</p></footer>").replace("</body>", "<script>var x=1</script></body>")
tpl = re.sub(r"\.css\?v=[^\"]*", ".css?v=otra", tpl)
if tpl == s:
    bad.append("la prueba no pudo simular un cambio de plantilla")
if sg.huella(tpl.encode("utf-8")) != h:
    bad.append("un cambio de plantilla (pie/script/css) cambia la huella: lastmod se movería en todo el sitio")
# 2) el contenido sí la mueve: texto de <main>, título y descripción
for what, mod in (("texto de <main>", s.replace("</main>", "<p>dato nuevo</p></main>")),
                  ("título", re.sub(r"<title>", "<title>Nuevo ", s, count=1)),
                  ("descripción", s.replace('<meta name="description" content="', '<meta name="description" content="Nuevo ', 1))):
    if sg.huella(mod.encode("utf-8")) == h:
        bad.append(f"un cambio de {what} no cambia la huella")
# 3) el registro está migrado a la huella de contenido
db = json.loads((R / "tools" / "lastmod.json").read_text(encoding="utf-8"))
old = [u for u, v in db.items() if not v[0].startswith("t:")]
if old:
    bad.append(f"{len(old)} URL con huella vieja del HTML entero en tools/lastmod.json (corre python3 tools/site.py)")
print("\n".join(bad) or f"OK lastmod por contenido: {len(db)} URL; la plantilla no mueve la fecha, el contenido sí")
sys.exit(1 if bad else 0)
