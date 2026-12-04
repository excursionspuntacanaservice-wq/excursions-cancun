#!/usr/bin/env python3
"""Anti-regreso SEO (portado de Punta Cana, 3-dic-2026): toda página del sitemap
debe ser indexable (sin noindex). En PC, poner noindex a páginas de hotel que
traían clics de Google costó la mitad del tráfico de Google."""
import re, sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
locs = re.findall(r'<loc>https://excursionscancun\.net/([^<]*)</loc>', (root / 'sitemap.xml').read_text())
bad = []
for p in locs:
    f = root / (p + 'index.html' if (p == '' or p.endswith('/')) else p)
    if not f.exists(): bad.append(p + ' no existe'); continue
    if 'noindex' in f.read_text().split('</head>')[0]: bad.append(p + ' tiene noindex')
print('\n'.join(bad) or 'OK: %d URL del sitemap indexables' % len(locs))
# Regla de Carlos 4-dic-2026: lo que está abierto no se oculta, no se borra, no se redirige y no sale del sitemap.
def _lista(n):
    return [l for l in (root / 'tools' / n).read_text().split('\n') if l and not l.startswith('#')]
for f in _lista('indexables-lock.txt'):
    q = root / f
    if not q.exists(): bad.append(f + ' BORRADA'); continue
    h = q.read_text(errors='ignore').split('</head>')[0]
    if 'noindex' in h: bad.append(f + ' con noindex')
    if 'http-equiv="refresh"' in h: bad.append(f + ' redirigida')
for p in _lista('sitemap-lock.txt'):
    if p not in locs: bad.append(p + ' fuera del sitemap')
print('\n'.join(bad) or 'OK: %d páginas abiertas bloqueadas' % len(_lista('indexables-lock.txt')))
sys.exit(1 if bad else 0)
