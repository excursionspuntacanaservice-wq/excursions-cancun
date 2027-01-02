#!/usr/bin/env python3
"""2-ene-2027 (regla Carlos 27-nov): las reseñas de Google que muestra la web de Cancún son de clientes de Punta Cana
(misma empresa). Cada página con el bloque de opiniones tiene que decirlo; nunca se presentan como del tour a Isla Mujeres.
Uso: python3 tools/check_resenas_origen_2ene.py  (sale con error si alguna página muestra reseñas sin el origen)."""
import glob, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad, n = [], 0
for f in glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True):
    s = open(f, encoding="utf-8").read()
    m = re.search(r'<section class="sec band revs-sec".*?</section>', s, re.S)
    if not m:
        continue
    n += 1
    blk = m.group(0)
    if 'class="intro rev-src"' not in blk or "Punta Cana" not in re.search(r'rev-src">([^<]*)', blk).group(1):
        bad.append(os.path.relpath(f, ROOT))
    elif blk.count('class="g-src"') != blk.count("Punta Cana") - 1:
        bad.append(os.path.relpath(f, ROOT) + " (firma de una reseña sin Punta Cana)")
if bad or not n:
    print("FALLA: reseñas sin decir que son de Punta Cana:", n, bad[:10]); sys.exit(1)
print(f"OK: {n} páginas con reseñas, todas dicen que son de clientes de Punta Cana")
