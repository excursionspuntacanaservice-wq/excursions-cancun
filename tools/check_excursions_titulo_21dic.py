"""21-dic: GSC "hard rock cancun excursions" (19 impr., pos 44–53). Toda página de hotel EN cuyo título con
"<hotel> Excursions: Isla Mujeres <hora>, $99" cabe en 65 caracteres debe llevar "Excursions" (hora y $99 siempre)."""
import glob, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad, n = [], 0
for f in glob.glob(os.path.join(ROOT, "isla-mujeres-catamaran-from-*.html")):
    m = re.search(r"<title>([^<]*)</title>", open(f, encoding="utf-8").read())
    t = html.unescape(m.group(1)) if m else ""
    s = re.match(r"^(?P<h>.+?)(?: Excursions)?: Isla Mujeres.*?(?P<t>\d{1,2}:\d{2} [AP]M), \$99$", t)
    if not s:
        continue
    n += 1
    if len(f"{s['h']} Excursions: Isla Mujeres {s['t']}, $99") <= 65 and " Excursions:" not in t:
        bad.append(f"{os.path.basename(f)}: {t}")
if bad or n < 100:
    sys.exit("FALLA (%d páginas):\n" % n + "\n".join(bad[:20]))
print(f"OK: {n} títulos de hotel EN; 'Excursions' en todos los que caben en 65")
