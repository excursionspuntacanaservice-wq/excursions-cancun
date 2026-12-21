#!/usr/bin/env python3
"""14-dic: títulos de hotel EN/ES con el patrón de hotel (GSC: búsquedas "<hotel> excursions").
19-dic (PC #346): patrón "Isla Mujeres Catamaran from <hotel>: pickup <hora>, $99" / "Catamarán a Isla Mujeres desde <hotel>: …";
la hora la comprueba tools/hotel_pages.py --check contra data/pickups.json. FR/PT/DE/IT/PL deben seguir traducidos."""
import glob, re, sys
bad = []
def title(f): m = re.search(r"<title>([^<]*)", open(f, encoding="utf-8").read()); return m.group(1) if m else ""
en = [f for f in glob.glob("isla-mujeres-catamaran-from-*.html") if "riu-caribe" not in f]
es = [f"es/catamaran-isla-mujeres-desde-{f[len('isla-mujeres-catamaran-from-'):]}" for f in en]  # solo hoteles (no países)
for f in en:
    if not re.match(r".+?(?:(?: Excursions)?: Isla Mujeres(?: Catamaran)?, pickup| Excursions: Isla Mujeres) \d{1,2}:\d{2} [AP]M, \$99$", title(f)): bad.append(f)  # 21-dic: patrones cortos (≤ 65); 'Excursions' sin 'pickup' (check_excursions_titulo_21dic.py)
for f in es:
    if not re.match(r"(?:(?:Catamarán a )?Isla Mujeres desde .+: recogida|.+: Isla Mujeres, recogida) \d{1,2}:\d{2} [AP]M, \$99$", title(f)): bad.append(f)
for lang in ("fr", "pt", "de", "it", "pl"):
    for f in glob.glob(f"{lang}/isla-mujeres-catamaran-from-*.html"):
        if "Excursions: Isla Mujeres Catamaran" in title(f) or "Isla Mujeres Catamaran from" in title(f): bad.append(f)
if len(en) < 40 or len(es) < 40: bad.append(f"pocas páginas: en={len(en)} es={len(es)}")
print("\n".join(bad) if bad else f"OK títulos hotel: {len(en)} EN + {len(es)} ES")
sys.exit(1 if bad else 0)
