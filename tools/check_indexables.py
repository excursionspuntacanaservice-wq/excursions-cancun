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
sys.exit(1 if bad else 0)
