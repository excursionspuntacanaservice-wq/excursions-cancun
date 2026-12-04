"""Copias FR/PT/DE/IT/PL de las páginas que venden (Carlos 28-nov: "mismo que Punta Cana, todos los idiomas").

Corre DESPUÉS de site.py (site.py lo llama al final). Toma el HTML inglés ya generado y reemplaza cada
texto por su traducción de tools/i18n/<lang>.json (índices de tools/i18n/en.json). No editar el HTML a mano:
para cambiar un texto, cambiarlo en inglés (site.py), agregar la frase nueva a en.json y su traducción a cada idioma.
Textos sin traducción quedan en inglés y se listan al correr (revisar que solo sean nombres propios).
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOM = "https://excursionscancun.net/"
LANGS = ["fr", "pt", "de", "it", "pl"]
NAMES = {"en": "English", "es": "Español", "fr": "Français", "pt": "Português", "de": "Deutsch", "it": "Italiano", "pl": "Polski"}
LOCALE = {"fr": "fr_FR", "pt": "pt_BR", "de": "de_DE", "it": "it_IT", "pl": "pl_PL"}
PAGES = ["index.html", "isla-mujeres-tour-price.html", "isla-mujeres-tour-itinerary.html", "isla-mujeres-pickup-by-hotel.html",
         "isla-mujeres-catamaran-departure-times.html", "isla-mujeres-catamaran-with-kids.html",
         "where-to-book-isla-mujeres-catamaran.html", "isla-mujeres-catamaran-or-ferry.html", "how-to-book-and-pay.html"]
TEXT_ATTRS = ("alt", "title", "aria-label", "placeholder")
META_TEXT = re.compile(r'(name|property)="(description|og:title|og:description|twitter:title|twitter:description)"')
URL_ATTRS = ("href", "src", "data-src", "action", "poster")


def load():
    en = json.load(open(os.path.join(ROOT, "tools", "i18n", "en.json"), encoding="utf-8"))
    tr = {}
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, "tools", "i18n", l + ".json"), encoding="utf-8"))
        tr[l] = {en[int(k)]: v for k, v in d.items()}
    return en, tr


def page_url(lang, p):
    base = DOM if lang == "en" else DOM + lang + "/"
    return base if p == "index.html" else base + p


def rel(u):
    """Ruta relativa de una página traducida (/fr/...) hacia el resto del sitio."""
    if not u or u.startswith(("http:", "https:", "mailto:", "tel:", "#", "/", "data:", "javascript:")):
        return u
    path = re.split(r"[?#]", u, 1)[0]
    return u if path in PAGES else "../" + u


def alt_links(es_map, p):
    out = [f'<link rel="alternate" hreflang="en" href="{page_url("en", p)}">',
           f'<link rel="alternate" hreflang="es" href="{DOM}es/{es_map[p]}">'.replace(f"{DOM}es/index.html", f"{DOM}es/")]
    out += [f'<link rel="alternate" hreflang="{l}" href="{page_url(l, p)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{page_url("en", p)}">')
    return "".join(out)


ALT_RE = re.compile(r'(<link rel="alternate" hreflang="[^"]+" href="[^"]+">)+')
FTR_RE = re.compile(r'<p class="ftr-legal"><a href="[^"]*" hreflang="(en|es)" lang="(en|es)">[^<]*</a></p>')


def lang_row(cur, es_map, p):
    """Fila de idiomas del pie (sin el actual), con rutas relativas desde la carpeta de cur."""
    up = "" if cur == "en" else "../"
    links = []
    for l in ["en", "es"] + LANGS:
        if l != cur:
            href = up + (p if l == "en" else (f"es/{es_map[p]}" if l == "es" else f"{l}/{p}"))
            links.append(f'<a href="{href}" hreflang="{l}" lang="{l}">{NAMES[l]}</a>')
    return '<p class="ftr-legal ftr-langs">' + " · ".join(links) + "</p>"


def tr_text(s, d, miss):
    raw = html.unescape(s)
    core = raw.strip()
    if not core:
        return s
    if core in d:
        lead = raw[: len(raw) - len(raw.lstrip())]
        tail = raw[len(raw.rstrip()):]
        return lead + html.escape(d[core], quote=False) + tail
    if re.search(r"[A-Za-z]{3}", core):
        miss.add(core)
    return s


KEEP_LD = {"priceCurrency", "price", "availability", "url", "telephone", "email", "addressCountry", "currency"}


def tr_ld(obj, d, l, miss):
    if isinstance(obj, dict):
        # @type, @context, códigos y precios nunca se traducen ("Answer" → "Réponse" invalidaba el FAQ en Google, arreglado 4-dic)
        return {k: (l if k == "inLanguage" else v if (k.startswith("@") or k in KEEP_LD) else tr_ld(v, d, l, miss)) for k, v in obj.items()}
    if isinstance(obj, list):
        return [tr_ld(v, d, l, miss) for v in obj]
    if isinstance(obj, str):
        if obj.startswith(DOM):
            p = obj[len(DOM):] or "index.html"
            return page_url(l, p) if p in PAGES else obj
        return d.get(obj.strip(), obj)
    return obj


TOKEN = re.compile(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>|<!--.*?-->|<[^>]+>)", re.S)
ATTR = re.compile(r'([\w:-]+)="([^"]*)"')


def tr_tag(tag, d, l, p, miss):
    if tag.startswith("<script"):
        if 'type="application/ld+json"' in tag:
            i = tag.index(">") + 1
            j = tag.rindex("</script>")
            data = tr_ld(json.loads(tag[i:j]), d, l, miss)
            return tag[:i] + json.dumps(data, ensure_ascii=False) + tag[j:]
        return tag.replace('src="', 'src="../', 1) if re.match(r'<script[^>]*\ssrc="(?!https?:|/)', tag) else tag
    if tag.startswith(("<style", "<!--", "</")):
        return tag
    is_meta_text = tag.startswith("<meta") and META_TEXT.search(tag)

    def fix(m):
        k, v = m.group(1), m.group(2)
        if k in TEXT_ATTRS or (k == "content" and is_meta_text):
            core = html.unescape(v).strip()
            if core in d:
                return f'{k}="{html.escape(d[core])}"'
            if re.search(r"[A-Za-z]{3}", core) and k != "content":
                miss.add(core)
            return m.group(0)
        if k in URL_ATTRS:
            return f'{k}="{rel(v)}"'
        if k in ("srcset", "data-srcset"):
            return f'{k}="' + ", ".join(" ".join([rel(x.split()[0])] + x.split()[1:]) for x in v.split(",") if x.strip()) + '"'
        if k == "data-lang" and v == "en":
            return f'{k}="{l}"'
        return m.group(0)

    out = ATTR.sub(fix, tag)
    if tag.startswith("<html"):
        out = out.replace('lang="en"', f'lang="{l}"', 1)
    if tag.startswith('<link rel="canonical"') or 'property="og:url"' in tag:
        out = out.replace(page_url("en", p) + '"', page_url(l, p) + '"')
    if 'property="og:locale"' in tag:
        out = out.replace('content="en_US"', f'content="{LOCALE[l]}"')
    return out


def translate(src, d, l, p, miss):
    parts = TOKEN.split(src)
    out = []
    for i, part in enumerate(parts):
        if i % 2:  # etiqueta
            out.append(tr_tag(part, d, l, p, miss))
        else:
            out.append(tr_text(part, d, miss))
    return "".join(out)


def main():
    en, tr = load()
    es_map, urls, missing = {}, [], {}
    for p in PAGES:
        s = open(os.path.join(ROOT, p), encoding="utf-8").read()
        m = re.search(r'hreflang="es" href="' + re.escape(DOM) + r'es/([^"]*)"', s)
        es_map[p] = m.group(1) or "index.html"
    for p in PAGES:
        fn = os.path.join(ROOT, p)
        src = open(fn, encoding="utf-8").read()
        alts = alt_links(es_map, p)
        src = ALT_RE.sub(alts, src, count=1)
        # versión EN y ES: hreflang de 7 idiomas y fila de idiomas en el pie
        en_out, n = FTR_RE.subn(lang_row("en", es_map, p), src, count=1)
        assert n == 1, "pie sin enlace de idioma (¿i18n ya corrió? correr site.py primero): " + p
        open(fn, "w", encoding="utf-8").write(en_out)
        fes = os.path.join(ROOT, "es", es_map[p])
        ses = open(fes, encoding="utf-8").read()
        ses = ALT_RE.sub(alts, ses, count=1)
        ses = FTR_RE.sub(lang_row("es", es_map, p), ses, count=1)
        open(fes, "w", encoding="utf-8").write(ses)
        for l in LANGS:
            miss = set()
            out = translate(src, tr[l], l, p, miss)
            out, n = FTR_RE.subn(lang_row(l, es_map, p), out, count=1)
            assert n == 1, p
            os.makedirs(os.path.join(ROOT, l), exist_ok=True)
            open(os.path.join(ROOT, l, p), "w", encoding="utf-8").write(out)
            urls.append(page_url(l, p))
            for x in miss:
                missing.setdefault(x, set()).add(l)
    sm = os.path.join(ROOT, "sitemap.xml")
    s = open(sm, encoding="utf-8").read()
    s = s.replace("</urlset>", "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>")
    open(sm, "w", encoding="utf-8").write(s)
    print("idiomas", len(urls), "páginas")
    if missing:
        print("sin traducción (quedan en inglés):")
        for x in sorted(missing):
            print("  -", x[:90])
    return urls


if __name__ == "__main__":
    main()
