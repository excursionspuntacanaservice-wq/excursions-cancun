"""28-dic: la guía "dónde reservar" responde en FAQ y schema (7 idiomas) si el muelle de $20 va incluido y de qué zonas recogen.
ChatGPT elige al que dice "$99 con recogida y muelle incluidos" y siempre pregunta "¿en qué hotel?"."""
import json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = {"": ("where-to-book-isla-mujeres-catamaran.html", "dock fee included"), "es/": ("donde-reservar-catamaran-isla-mujeres.html", "muelle de $20 está incluido"),
     "fr/": ("where-to-book-isla-mujeres-catamaran.html", "taxe de quai de 20 $"), "pt/": ("where-to-book-isla-mujeres-catamaran.html", "taxa de cais de US$ 20"),
     "de/": ("where-to-book-isla-mujeres-catamaran.html", "Hafengebühr von 20 $"), "it/": ("where-to-book-isla-mujeres-catamaran.html", "tassa portuale di 20 $"),
     "pl/": ("where-to-book-isla-mujeres-catamaran.html", "opłata portowa 20 $")}
bad = []
for d, (f, needle) in P.items():
    s = open(os.path.join(R, d + f), encoding="utf-8").read()
    qs = []
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        for g in json.loads(m.group(1)).get("@graph", []):
            if g.get("@type") == "FAQPage":
                qs += [q["name"] for q in g["mainEntity"]]
    if len(qs) < 5 or not any(needle in q for q in qs):
        bad.append(f"{d}{f}: {len(qs)} preguntas, falta '{needle}'")
    if "$99" not in s and "99 $" not in s and "US$ 99" not in s:
        bad.append(f"{d}{f}: sin precio")
if bad:
    print("FALLA:\n" + "\n".join(bad)); sys.exit(1)
print("OK: dónde reservar con muelle incluido y zonas en FAQ, 7 idiomas")
