"""Prueba anti-regreso (17-dic-2026): la guía "dónde reservar" (7 idiomas) dice el TOTAL por adulto con recogida y el
cargo de muelle de $20 incluidos. Motivo: ChatGPT (17-dic, EN y ES) recomienda a otros y avisa "+$20 de muelle" aparte;
nuestra ventaja real es el total. No debe quedar texto en inglés en FR/PT/DE/IT/PL."""
import sys
P = {"": ("where-to-book-isla-mujeres-catamaran.html", "Compare the total per person"),
     "es/": ("donde-reservar-catamaran-isla-mujeres.html", "Compara el total por persona"),
     "fr/": ("where-to-book-isla-mujeres-catamaran.html", "Comparez le total par personne"),
     "pt/": ("where-to-book-isla-mujeres-catamaran.html", "Compare o total por pessoa"),
     "de/": ("where-to-book-isla-mujeres-catamaran.html", "Vergleichen Sie den Gesamtpreis"),
     "it/": ("where-to-book-isla-mujeres-catamaran.html", "Confronta il totale a persona"),
     "pl/": ("where-to-book-isla-mujeres-catamaran.html", "Porównuj łączną cenę")}
bad = []
for d, (f, h) in P.items():
    s = open(d + f, encoding="utf-8").read()
    if h not in s or "$99" not in s.split(h, 1)[1][:2500].replace("99 $", "$99").replace("US$ 99", "$99"):
        bad.append(d + f)
    if d not in ("", "es/") and ("Total per adult" in s or "headline price" in s):
        bad.append(d + f + " (inglés sin traducir)")
if bad:
    sys.exit("FALLA total en 'dónde reservar': " + ", ".join(bad))
print("OK: 'dónde reservar' con total y muelle incluido en 7 idiomas")
