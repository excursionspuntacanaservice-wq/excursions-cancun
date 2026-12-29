#!/usr/bin/env python3
"""29-dic: los enlaces de ChatGPT que llegan con &amp;utm_source (sin decodificar) cuentan como ChatGPT, no como directo,
en el contador (cfg.js, generado desde tools/contador.js) y en el origen de la reserva (app.js)."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parent.parent
bad = [f for f, q in (('cfg.js', "location.search.replace(/&amp;/g,'&')"), ('tools/contador.js', "location.search.replace(/&amp;/g,'&')"), ('app.js', "search.replace(/&amp;/g, '&')")) if q not in (R / f).read_text(encoding='utf-8')]
print('FALLA: no leen &amp;utm_source: ' + ', '.join(bad) if bad else 'OK fuente con &amp;'); sys.exit(1 if bad else 0)
