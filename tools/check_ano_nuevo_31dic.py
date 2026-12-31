"""Prueba anti-regreso (31-dic-2026): la guía de fiestas responde Año Nuevo 2027 con fecha exacta.
1-ene-2027 sin salidas, primera salida sáb 2-ene-2027 8:30 AM, enlace que abre la reserva el 2-ene; debe coincidir con DATES_CLOSED."""
import sys, re, pathlib
sys.path.insert(0, "tools"); import guides as G
assert "2027-01-01" in G.DATES_CLOSED and "2027-01-02" not in G.DATES_CLOSED
ok = True
for f, must in (("isla-mujeres-catamaran-christmas-new-year.html", ["January 1, 2027", "Saturday, January 2, 2027 at 8:30 AM", "date=2027-01-02", "first Isla Mujeres catamaran of 2027"]),
                ("es/catamaran-isla-mujeres-navidad-ano-nuevo.html", ["1 de enero de 2027 no hay salidas", "sábado 2 de enero de 2027 a las 8:30 AM", "date=2027-01-02", "primer catamarán a Isla Mujeres de 2027"])):
    t = pathlib.Path(f).read_text()
    title = re.search(r"<title>(.*?)</title>", t).group(1)
    for m in must + ["2027"]:
        if m not in t: print("FALTA", f, m); ok = False
    if "2027" not in title or len(title) > 70: print("TÍTULO", f, title); ok = False
sys.exit(0 if ok else 1) if not ok else print("OK: Año Nuevo 2027 con fecha exacta (EN/ES)")
