#!/usr/bin/env python3
"""Anti-regreso 15-dic: cada página de hotel (7 idiomas) responde "¿catamarán para mañana desde <hotel>?" como 1ª pregunta
del FAQ, en su idioma (FR–PL traducidas por tools/i18n.py, nunca en inglés)."""
import glob, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = {"": "Can I book the Isla Mujeres catamaran for tomorrow from", "es/": "¿Puedo reservar el catamarán a Isla Mujeres para mañana desde",
     "fr/": "Puis-je réserver le catamaran pour Isla Mujeres pour demain depuis", "pt/": "Posso reservar o catamarã a Isla Mujeres para amanhã",
     "de/": "Kann ich den Katamaran nach Isla Mujeres für morgen ab", "it/": "Posso prenotare il catamarano a Isla Mujeres per domani dal",
     "pl/": "Czy mogę zarezerwować katamaran na Isla Mujeres na jutro z"}
bad, n = [], 0
for d, q in Q.items():
    fs = [f for f in glob.glob(os.path.join(R, d + "*catamaran*-*.html")) if re.search(r"-(from|desde)-", os.path.basename(f)) and "riu-caribe" not in f and not re.search(r"-(colombia|espana|argentina|peru|mexico|chile|usa|canada|uk)\.html$", f)]
    if len(fs) < 40: bad.append(f"{d or 'en/'}: solo {len(fs)} páginas de hotel")
    for f in fs:
        t = open(f, encoding="utf-8").read(); n += 1
        if q not in t: bad.append(os.path.relpath(f, R) + ": falta la pregunta de mañana")
        elif d not in ("", "es/") and "You can book online for tomorrow" in t: bad.append(os.path.relpath(f, R) + ": respuesta en inglés")
if bad: print("\n".join(bad[:30])); sys.exit(1)
print(f"OK mañana desde hotel: {n} páginas")
