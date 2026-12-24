"""24-dic: GSC 28 d, la consulta n.º 1 del sitio es "excursion isla mujeres" (26 impr., 100 % Francia, pos 69) y Google
la manda a /fr/isla-mujeres-tour-itinerary.html, cuyo título no decía "Excursion". Esta prueba falla si el título o la
descripción de esa página pierden "Excursion", "Isla Mujeres", "Cancún" o el precio, o si el título pasa de 65 caracteres."""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(ROOT, "fr", "isla-mujeres-tour-itinerary.html"), encoding="utf-8").read()
t = html.unescape(re.search(r"<title>([^<]*)", s).group(1))
d = html.unescape(re.search(r'name="description" content="([^"]*)', s).group(1))
err = []
for name, v in (("titre", t), ("description", d)):
    for w in ("Excursion", "Isla Mujeres", "Cancún", "99 $"):
        if w not in v:
            err.append(f"{name} sans « {w} » : {v}")
if len(t) > 65:
    err.append(f"titre {len(t)} > 65 : {t}")
if err:
    print("\n".join(err)); sys.exit(1)
print("OK itinéraire FR:", t)
