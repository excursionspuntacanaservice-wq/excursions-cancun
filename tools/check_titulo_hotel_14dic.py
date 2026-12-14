#!/usr/bin/env python3
"""14-dic: títulos de hotel EN/ES con "excursions"/"Excursión desde" (GSC: búsquedas "<hotel> excursions").
FR/PT/DE/IT/PL deben seguir traducidos (nunca el título EN en otro idioma)."""
import glob, re, sys
bad = []
def title(f): m = re.search(r"<title>([^<]*)", open(f, encoding="utf-8").read()); return m.group(1) if m else ""
en = [f for f in glob.glob("isla-mujeres-catamaran-from-*.html") if "riu-caribe" not in f]
es = [f"es/catamaran-isla-mujeres-desde-{f[len('isla-mujeres-catamaran-from-'):]}" for f in en]  # solo hoteles (no países)
for f in en:
    if " Excursions: Isla Mujeres Catamaran $99 with Pickup" not in title(f): bad.append(f)
for f in es:
    if not title(f).startswith("Excursión desde "): bad.append(f)
for lang in ("fr", "pt", "de", "it", "pl"):
    for f in glob.glob(f"{lang}/isla-mujeres-catamaran-from-*.html"):
        if "Excursions: Isla Mujeres Catamaran" in title(f): bad.append(f)
if len(en) < 40 or len(es) < 40: bad.append(f"pocas páginas: en={len(en)} es={len(es)}")
print("\n".join(bad) if bad else f"OK títulos hotel: {len(en)} EN + {len(es)} ES")
sys.exit(1 if bad else 0)
