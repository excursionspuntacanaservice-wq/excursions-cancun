#!/usr/bin/env python3
"""Anti-regreso 21-dic: ChatGPT cita en Cancún a quien dice en título y descripción "hotel pickup + dock fee included, $99"
(pruebas 20-dic: 0 de 4 para nosotros). La portada de los 7 idiomas lleva precio + recogida + muelle en <title> y en la meta
descripción, y solo puede decirlo si el cuerpo de la página también dice que el muelle va incluido."""
import html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W = {"": ("Hotel Pickup", "Dock Fee", "dock fee included"), "es/": ("recogida", "muelle", "muelle incluido"),
     "fr/": ("prise en charge", "taxe de quai", "taxe de quai incluse"), "de/": ("Hotelabholung", "Hafengebühr", "Hafengebühr inklusive"),
     "pt/": ("busca no hotel", "taxa de cais", "taxa de cais incluída"), "it/": ("pick-up in hotel", "tassa di molo", "tassa di molo inclusa"),
     "pl/": ("odbiorem z hotelu", "opłatą portową", "opłata portowa w cenie")}
bad = []
for d, (pick, dock, body_dock) in W.items():
    s = html.unescape(open(os.path.join(ROOT, d, "index.html"), encoding="utf-8").read())
    head, body = s.split("</head>", 1)
    title = re.search(r"<title>([^<]*)</title>", head).group(1)
    desc = re.search(r'<meta name="description" content="([^"]*)"', head).group(1)
    if "99" not in title or pick.lower() not in title.lower() or dock.lower() not in title.lower(): bad.append(f"{d}index.html título sin precio/recogida/muelle: {title}")
    if "99" not in desc or "24 h" not in desc: bad.append(f"{d}index.html descripción sin precio o sin cancelación 24 h")
    if body_dock.lower() not in re.sub(r"<[^>]+>", " ", body).lower(): bad.append(f"{d}index.html el cuerpo no dice '{body_dock}': el título no puede prometerlo")
print("\n".join(bad) or "OK portada: precio + recogida + muelle en título y descripción (7 idiomas)")
sys.exit(1 if bad else 0)
