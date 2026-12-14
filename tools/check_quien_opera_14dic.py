#!/usr/bin/env python3
"""Anti-regreso 14-dic: FAQ "quién opera" (LLC EE.UU., sin RNC, sin cruce con PC) en la portada EN/ES."""
import json, re, sys
bad = []
for f, k in [('index.html', 'Who operates your Isla Mujeres catamaran tour?'), ('es/index.html', '¿Quién opera tu tour en catamarán a Isla Mujeres?')]:
    t = open(f, encoding='utf-8').read()
    ld = [x for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S) if '"FAQPage"' in x]
    if not ld or k not in ld[0] or t.count(k) < 2: bad.append(f)
    else: json.loads(ld[0])
    if 'RNC' in t: bad.append(f + ' RNC')
if bad: print('FALLA', bad); sys.exit(1)
print('OK quién opera Cancún')
