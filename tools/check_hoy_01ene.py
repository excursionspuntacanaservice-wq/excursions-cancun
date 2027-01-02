"""1-ene-2027: la página "catamarán hoy" existe en EN y ES, con el cierre real (2 h antes de cada salida) y sin prometer venta en línea para hoy."""
import re, sys, pathlib, datetime as dt
R = pathlib.Path(__file__).resolve().parent.parent; sys.path.insert(0, str(R / "tools"))
import guides as G
bad = []
for d, c in G.TODAY:
    if dt.datetime.strptime(d, "%I:%M %p") - dt.datetime.strptime(c, "%I:%M %p") != dt.timedelta(hours=2): bad.append(f"{d}: cierre {c}")
for f in (G.SLUG["en"]["today"], "es/" + G.SLUG["es"]["today"]):
    s = (R / f).read_text(encoding="utf-8")
    for x in [a for t in G.TODAY for a in t] + ["$99", "wa.me/" + G.WA_NUM]:
        if x not in s: bad.append(f"{f} sin {x}")
    if f not in (R / "sitemap.xml").read_text(): bad.append(f + " fuera del sitemap")
    if f not in (R / "llms.txt").read_text(encoding="utf-8"): bad.append(f + " fuera de llms.txt")
for l, g, t in (("", "isla-mujeres-catamaran-from-*.html", "Want to go today?"), ("es/", "catamaran-isla-mujeres-desde-*.html", "¿Quieres ir hoy?")):  # 2-ene: cada hotel dice la última salida de hoy
    n = sum(t in f.read_text(encoding="utf-8") for f in (R / l).glob(g))
    if n < 200: bad.append(f"{l or 'en/'}: solo {n} páginas de hotel con «hoy»")
print("MAL: " + "; ".join(bad) if bad else "OK catamarán hoy EN/ES"); sys.exit(1 if bad else 0)
