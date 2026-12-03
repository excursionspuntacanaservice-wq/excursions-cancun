#!/usr/bin/env python3
"""Envía URLs a IndexNow (Bing, Yandex, etc.). Copia adaptada de PC (#174/#175).
Uso: indexnow.py [archivos.html ...]  -> solo esas páginas (si están en el sitemap)
     indexnow.py --all               -> todo el sitemap
"""
import json, re, sys, urllib.request
HOST = "excursionscancun.net"
KEY = "b79c369734c34f41a76441b62499805a"
locs = re.findall(r"<loc>([^<]+)</loc>", open("sitemap.xml", encoding="utf-8").read())
args = [a for a in sys.argv[1:] if a]
if args and args != ["--all"]:
    want = set()
    for f in args:
        f = f.strip().lstrip("./")
        if f == "index.html":
            want.add(f"https://{HOST}/")
        elif f.endswith("/index.html"):
            want.add(f"https://{HOST}/{f[:-10]}")
        want.add(f"https://{HOST}/{f}")
    urls = [u for u in locs if u in want]
else:
    urls = locs
if not urls:
    print("Nada que enviar"); sys.exit(0)
body = json.dumps({"host": HOST, "key": KEY,
                   "keyLocation": f"https://{HOST}/{KEY}.txt",
                   "urlList": urls[:10000]}).encode()
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                             headers={"Content-Type": "application/json; charset=utf-8"})
with urllib.request.urlopen(req, timeout=30) as r:
    print("IndexNow", r.status, len(urls), "URL")
