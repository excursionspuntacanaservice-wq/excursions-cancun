# Anti-regreso (8-dic noche, port PC #256): "Mañana · fecha" en la primera pantalla del móvil.
# La tarjeta de oferta es compacta (sa-tight) y la línea larga de "incluye" va DEBAJO de la tarjeta de fecha (.qk).
import sys, glob
bad = []
if '.sa-tight' not in open('style.css', encoding='utf-8').read(): bad.append('style.css sin .sa-tight')
for f in ['index.html'] + glob.glob('*/index.html'):
    s = open(f, encoding='utf-8').read()
    if 'class="qk"' not in s: continue
    if 'class="offer sa-tight"' not in s: bad.append(f + ' sin offer sa-tight')
    i, q = s.find('class="offer-incl"'), s.find('class="qk"')
    if i != -1 and i < q: bad.append(f + ': offer-incl encima de la fecha')
if bad: print('\n'.join(bad)); sys.exit(1)
print('fecha en primera pantalla OK')
