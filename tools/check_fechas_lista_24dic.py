"""24-dic-2026: la lista de fechas en HTML (isla-mujeres-catamaran-dates.html EN/ES) debe coincidir con el calendario:
los días cerrados en app.js (CLOSED_D) salen 'sin salidas' y sin enlace; los demás con enlace a la reserva con esa fecha."""
import re, sys
js = open("app.js", encoding="utf-8").read()
m = re.search(r"CLOSED_D\s*=\s*\{([^}]*)\}", js)
closed = set(re.findall(r"'(\d{4}-\d{2}-\d{2})'", m.group(1))) if m else set()
bad = []
for f in ("isla-mujeres-catamaran-dates.html", "es/fechas-catamaran-isla-mujeres.html"):
    h = open(f, encoding="utf-8").read()
    items = re.findall(r'<li data-d="(\d{4}-\d{2}-\d{2})"( data-off="1")?>(.*?)</li>', h)
    if len(items) < 60: bad.append(f"{f}: solo {len(items)} fechas")
    for d, off, inner in items:
        link = f'?date={d}#bk-side' in inner
        if d in closed and (not off or link): bad.append(f"{f}: {d} está cerrado en app.js y la lista lo ofrece")
        if d not in closed and (off or not link): bad.append(f"{f}: {d} abierto en app.js y la lista no lo enlaza")
    for d in closed:
        if d >= items[0][0] and d <= items[-1][0] and d not in {x[0] for x in items}: bad.append(f"{f}: falta {d}")
if bad: sys.exit("FALLA:\n" + "\n".join(bad))
print(f"OK: lista de fechas = calendario ({len(closed)} días cerrados)")
