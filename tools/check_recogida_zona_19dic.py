#!/usr/bin/env python3
"""Anti-regreso (19-dic-2026): la página de recogida (7 idiomas) abre con la tabla "hora de recogida por zona"
(incluye Playa del Carmen) y su FAQ en el schema; ningún rango que cruce mediodía pierde el AM ("11:00–12:10 PM")."""
import re, sys, pathlib, json
R = pathlib.Path(__file__).resolve().parent.parent
pages = ["isla-mujeres-pickup-by-hotel.html", "es/recogida-isla-mujeres-por-hotel.html"] + \
        [f"{l}/isla-mujeres-pickup-by-hotel.html" for l in ("fr", "pt", "de", "it", "pl")]
bad = []
for p in pages:
    s = (R / p).read_text(encoding="utf-8")
    m = re.search(r'<h2 id="by-area">.*?</table>', s, re.S)
    if not m: bad.append(f"{p}: falta la tabla por zona"); continue
    if "Playa del Carmen" not in m.group(0): bad.append(f"{p}: la tabla por zona no tiene Playa del Carmen")
    pm = re.search(r'<h2(?: id="z-playa-mujeres")?>Playa Mujeres', s)  # 19-dic: h2 de zona con ancla (índice por zona)
    if not pm or s.find('id="by-area"') > pm.start(): bad.append(f"{p}: la tabla por zona no va arriba")
    lds = [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)]
    if "Playa del Carmen, Puerto Morelos" not in json.dumps(lds, ensure_ascii=False) and "Playa del Carmen, Playacar" not in json.dumps(lds, ensure_ascii=False):
        bad.append(f"{p}: falta la FAQ de Playa del Carmen en el schema")
for f in R.rglob("*.html"):
    if ".git" in f.parts: continue
    for x in re.findall(r"\b(1[01]:\d\d)–(12:\d\d PM)", f.read_text(errors="ignore")):
        bad.append(f"{f.relative_to(R)}: rango sin AM {x[0]}–{x[1]}")
print("\n".join(bad) if bad else f"OK: tabla por zona en {len(pages)} páginas de recogida")
sys.exit(1 if bad else 0)
