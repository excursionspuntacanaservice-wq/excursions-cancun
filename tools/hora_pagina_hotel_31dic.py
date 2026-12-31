#!/usr/bin/env python3
"""31-dic: la reserva de cada página de hotel dice la misma hora de recogida que la página.
El nombre de la página ("Hard Rock Hotel Cancún") no siempre coincide con el de la tabla ("hard rock cancun") y el
formulario decía "hora por confirmar" aunque la página ya publicaba la hora. PK_ALIAS (app.js) une los dos nombres; sale
del mismo emparejamiento que usan las páginas (build.TOP + hotel_pages), nunca de un parecido.
Uso: python3 tools/hora_pagina_hotel_31dic.py [--check]   (sin --check reescribe PK_ALIAS en app.js)"""
import glob, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B, hotel_pages as HP, port_app as PA

APP = os.path.join(PA.ROOT, "app.js")
src = open(APP, encoding="utf-8").read()
arr = lambda rx: json.loads(re.search(rx, src)[1])
PK = {r[0]: r[1:] for r in arr(r"PK\.im = (\[\[.*?\]\]);")}
PK["casa maya"], PK["secrets mirabel"] = PK["melia casa maya"], PK["secrets mirabel cancun resort"]
NT = [r[2] for r in arr(r"var HOTELS_NT = (\[\[.*?\]\]);")]


def hora(nombre, tabla):  # igual que pickupTime() de app.js, salida de las 8:30
    n = f" {PA.norm(nombre)} "
    if any(f" {k} " in n for k in NT):
        return ""
    m = [k for k in tabla if f" {k} " in n]
    return tabla[max(m, key=len)][0] if m else ""


alias = []
for api, disp in list(B.TOP) + list(HP.new_pages(B.TOP)):
    n, k = PA.norm(disp), PA.norm(api)
    if k in PK and not hora(disp, PK) and not any(f" {x} " in f" {n} " for x in NT):
        alias.append([n, k])
RX = r"var PK_ALIAS = (\[.*?\]\]);"
if "--check" not in sys.argv:
    open(APP, "w", encoding="utf-8").write(re.sub(RX, lambda m: "var PK_ALIAS = " + json.dumps(alias, ensure_ascii=False) + ";", src))
    sys.exit(f"{len(alias)} nombres unidos")

bad, ok = [], 0
if arr(RX) != alias:
    bad.append("PK_ALIAS no está al día: corre python3 tools/hora_pagina_hotel_31dic.py")
tabla = {**PK, **{n: PK[k] for n, k in alias}}
# unir nombres no le cambia la hora a ningún hotel que ya la tenía
bad += [f"cambia la hora de {k}" for k in PK if hora(k, PK) != hora(k, tabla)]
for f in sorted(glob.glob(os.path.join(PA.ROOT, "isla-mujeres-catamaran-from-*.html"))):
    s = open(f, encoding="utf-8").read()
    v = re.search(r'id="bk-side-hotel"[^>]*value="([^"]*)"', s)
    t = re.search(r"\b\d{1,2}:\d\d AM", re.sub(r"<[^>]+>", " ", s.split("<main", 1)[1]))
    if not v or not t:
        continue
    h = hora(html.unescape(v[1]), tabla)
    ok += 1
    if h != t[0]:
        bad.append(f"{os.path.basename(f)}: la página dice {t[0]} y la reserva {h or 'por confirmar'}")
if bad:
    sys.exit("\n".join(bad))
print(f"OK: {ok} páginas de hotel con la misma hora en el texto y en la reserva")
