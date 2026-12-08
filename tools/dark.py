"""Políticas (privacidad, términos, cancelación) con el mismo diseño oscuro de Punta Cana
(excursions-web/privacidad/index.html): Carlos 28-nov "copia exacta". El texto es el de Cancún (policies.py)."""
import re

CSS = """:root{--bg:#0b0d10;--bg2:#111418;--line:#22262c;--text:#f5f6f7;--muted:#a6adb6;--accent:#20c997}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.7}
a{color:var(--accent)}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{background:rgba(11,13,16,.95);border-bottom:1px solid var(--line);padding:16px 0}
.brand{font-weight:800;letter-spacing:.2px;display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--text)}
.brand .dot{width:10px;height:10px;border-radius:50%;background:var(--accent);flex-shrink:0}
main{padding:56px 0 80px}
h1{font-size:clamp(26px,4vw,38px);margin:0 0 8px;font-weight:800;letter-spacing:-.02em}
.updated{color:var(--muted);font-size:14px;margin:0 0 40px}
h2{font-size:20px;font-weight:700;margin:40px 0 12px;color:var(--text)}
h3{font-size:17px;font-weight:700;margin:28px 0 10px;color:var(--text)}
p,li{color:var(--muted);font-size:15px;margin:0 0 16px}
b,strong{color:#d7dbe0}
ul{padding-left:20px}
.table-wrap{overflow-x:auto;margin:0 0 24px}
table{width:100%;border-collapse:collapse;font-size:14px}
th{background:var(--bg2);color:var(--text);font-weight:700;padding:12px 16px;text-align:left;border:1px solid var(--line)}
td{padding:12px 16px;border:1px solid var(--line);color:var(--muted)}
.highlight{background:rgba(32,201,151,.07);border:1px solid rgba(32,201,151,.2);border-radius:12px;padding:20px 24px;margin:0 0 32px}
.highlight p{margin:0;color:var(--text)}
footer{border-top:1px solid var(--line);padding:24px 0;color:var(--muted);font-size:13px}"""

L = {"en": {"home": "Home", "cancel": "Cancellation policy", "terms": "Terms of service", "privacy": "Privacy policy", "other": "Español"},
     "es": {"home": "Inicio", "cancel": "Política de cancelación", "terms": "Términos de servicio", "privacy": "Política de privacidad", "other": "English"}}


def page(lang, slug, other_slug, title, desc, body, slugs, brand, legal, domain):
    pre = "" if lang == "en" else "es/"
    opre = "es/" if lang == "en" else ""
    canon = f"https://{domain}/{pre}{slug}"
    alt_en = f"https://{domain}/{slug if lang == 'en' else other_slug}"
    alt_es = f"https://{domain}/es/{other_slug if lang == 'en' else slug}"
    body = body.replace('<p class="hint">', '<p class="updated">')
    # resumen en caja verde (como cancelación de PC) si empieza con negrita; si no, párrafo normal
    body = re.sub(r'<p class="lead-d">(<b>.*?)</p>', r'<div class="highlight"><p>\1</p></div>', body, count=1, flags=re.S)
    body = body.replace('<p class="lead-d">', "<p>")
    body = body.replace('<div class="tbl">', '<div class="table-wrap">')
    t = L[lang]
    links = " · ".join(f'<a href="{slugs[k]}">{t[k]}</a>' for k in ("cancel", "terms", "privacy") if slugs[k] != slug)
    up = "" if lang == "en" else "../"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="en" href="{alt_en}"><link rel="alternate" hreflang="es" href="{alt_es}"><link rel="alternate" hreflang="x-default" href="{alt_en}">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="icon" href="{up}img/favicon.png">
<style>
{CSS}
</style>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zkt00q5z6h");</script>
<link rel="stylesheet" href="{up}sofia.css?v=c1129"><script src="{up}cfg.js?v=c1129" defer></script><script src="{up}sofia.js?v=rt1208" defer></script>
</head>
<body>
<header>
<div class="wrap">
<a class="brand" href="index.html"><span class="dot"></span> {brand}</a>
</div>
</header>
<main>
<div class="wrap">
{body}
</div>
</main>
<footer>
<div class="wrap" style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px">
<div>2026 {brand} · {legal}</div>
<div>{links} · <a href="index.html">{t['home']}</a> · <a href="{up}{opre if lang == 'en' else ''}{other_slug}" hreflang="{'es' if lang == 'en' else 'en'}">{t['other']}</a></div>
</div>
</footer>
</body>
</html>
"""
