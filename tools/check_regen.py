"""Prueba anti-regreso (2-dic-2026): regenerar el sitio NO debe cambiar nada publicado.
Si falla, alguien editó HTML a mano (PR #9 y #11 lo hicieron y se perdía al regenerar): pásalo a tools/*.py.
Uso: python3 tools/check_regen.py  (en un árbol limpio, después de commitear)"""
import subprocess, sys
r = lambda *a: subprocess.run(a, capture_output=True, text=True)
if r("git", "status", "--porcelain").stdout.strip():
    sys.exit("árbol con cambios: commitea antes de probar")
subprocess.run([sys.executable, "tools/site.py"], capture_output=True, check=True)
diff = r("git", "status", "--porcelain").stdout.strip()
if diff:
    print("FALLA: regenerar cambia estos archivos (hay HTML hecho a mano):\n" + diff[:3000])
    r("git", "checkout", "--", ".")
    sys.exit(1)
print("OK: regenerar no cambia nada")
