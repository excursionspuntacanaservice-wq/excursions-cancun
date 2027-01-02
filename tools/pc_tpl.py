"""Plantilla de la web de Cancún copiada de la página de Saona de Excursions Punta Cana.

Mismo marcado, mismas clases (style.css, app.js y ui.js portados con tools/port_app.py).
Solo cambian los datos: Isla Mujeres, Cancún, precios y hoteles de la API del operador.
Nada inventado: reseñas reales de la empresa sin nota global (ver REVIEWS), sin hora de regreso (pendiente del operador).
"""
import policies as POL
import guides as G
import html, json, os, re
import art as AR
from build import ALT  # 21-dic: alt real en todas las imágenes (aviso de Bing: 6 imágenes sin alt por página)

HERE = os.path.dirname(os.path.abspath(__file__))
ICONS = [v for _, v in json.load(open(os.path.join(HERE, "pc_icons.json")))]
WA_SVG = open(os.path.join(HERE, "wa.svg")).read()
CAL_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>'
I_BOAT, I_WAVE, I_FOOD, I_BUS, I_FREE, I_CARD, I_CHAT, I_CLOCK, I_DRINK, I_KIDS = (ICONS[i] for i in (0, 1, 2, 3, 6, 7, 8, 9, 11, 12))
I_ITI = ICONS[13:18]
I_INC = ICONS[18:24]
e = html.escape


def pic(pre, slug, alt, cls="g", sizes="(min-width:720px) 25vw, 50vw", eager=False):
    lz = 'fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{pre}img/{slug}-800.webp 800w, {pre}img/{slug}-1600.webp 1600w" sizes="{sizes}">'
            f'<img src="{pre}img/{slug}-1600.jpg" alt="{e(alt)}" width="1600" height="1000" {lz}></picture>')


def head(c, lang, fn, ofn, title, desc, ld_graph, noindex=False):
    pre = "../" if lang == "es" else ""
    other = "es" if lang == "en" else "en"
    u = c["url"]
    rob = '<meta name="robots" content="noindex">' if noindex else ""
    ld = json.dumps({"@context": "https://schema.org", "@graph": ld_graph}, ensure_ascii=False)
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="ahrefs-site-verification" content="0bba969fb68486065251985daed19a03728df6f784aaac61d0df864b89203c67"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="google-site-verification" content="l13xzTMnpkYc7JrtvShP_vwkuTcIuAokLgReaOYVKUM">{rob}
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{u(lang, fn)}">
<link rel="alternate" hreflang="{lang}" href="{u(lang, fn)}"><link rel="alternate" hreflang="{other}" href="{u(other, ofn)}"><link rel="alternate" hreflang="x-default" href="{u('en', fn if lang == 'en' else ofn)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u(lang, fn)}"><meta property="og:image" content="https://{c['domain']}/img/catamaran-aerial-1600.jpg"><meta property="og:locale" content="{'es_MX' if lang == 'es' else 'en_US'}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E2A3A"><link rel="icon" type="image/png" href="{pre}img/favicon.png"><link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<script src="{pre}cfg.js?v={c['v']}" defer></script>
<script>(function(c,l,a,r,i,t,y){{c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);}})(window,document,"clarity","script","zkt00q5z6h");</script>
<script src="{pre}sofia.js?v=kr1212" defer></script>
<link rel="stylesheet" href="{pre}style.css?v={c['v']}"><link rel="stylesheet" href="{pre}sofia.css?v=c1129">
<script type="application/ld+json">{ld}</script>
</head><body>"""


def header(c, lang, ofn, crumb_tour=True):
    t = c["t"][lang]
    pre = "../" if lang == "es" else ""
    d = pre + t["dir"]
    other = "es" if lang == "en" else "en"
    wa = (f'<a class="btn btn-wa btn-sm" href="https://wa.me/{c["wa"]}" target="_blank" rel="noopener">{WA_SVG}<span>WhatsApp</span></a>' if c["wa"] else
          f'<a class="btn btn-sea btn-sm" href="{d}index.html#bk-side">{t["book"]}</a>')
    return f"""<a class="skip" href="#main">{t['skip']}</a><header class="hdr"><div class="wrap hdr-in"><a class="logo" href="{d}index.html" aria-label="{c['brand']}"><picture><source type="image/webp" srcset="{pre}img/logo.webp"><img src="{pre}img/logo.png" alt="{c['brand']}" width="72" height="64"></picture></a><nav aria-label="Main"><a class="nl" href="{d}index.html#incluye">{t['nav_inc']}</a><a class="nl" href="{d}{c['h'][lang]['pick_page']}">{c['h'][lang]['nav_pick']}</a><a class="nl" href="{d}index.html#faq">{t['nav_faq']}</a><a class="lang" href="{pre}{c['t'][other]['dir']}{ofn}" hreflang="{other}">{t['lang_other']}</a>{wa}</nav></div></header>"""


def footer(c, lang, ofn):
    t, h = c["t"][lang], c["h"][lang]
    pre = "../" if lang == "es" else ""
    d = pre + t["dir"]
    other = "es" if lang == "en" else "en"
    wa_li = f'<li><a href="https://wa.me/{c["wa"]}" target="_blank" rel="noopener">WhatsApp</a></li>' if c["wa"] else ""
    fab = f'<a class="wa-fab" href="https://wa.me/{c["wa"]}" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_SVG}</a>' if c["wa"] else ""
    tours = f'<li><a href="{d}index.html">Isla Mujeres Full Experience</a></li>'
    help_ = "".join(f'<li><a href="{d}{p}">{n}</a></li>' for p, n in [
        ("index.html#faq", t["nav_faq"]), (t["how"], t["how_h1"]), (t["price"], t["price_h1"]),
        (h["pick_page"], h["nav_pick"]), (h["day_page"], h["nav_day"])])
    legal_ = "".join(f'<li><a href="{d}{POL.SLUG[lang][k]}">{POL.NAME[lang][k]}</a></li>' for k in ("cancel", "terms", "privacy", "about"))
    return f"""<footer class="ftr"><div class="wrap ftr-in"><div class="ftr-brand"><picture><source type="image/webp" srcset="{pre}img/logo.webp"><img src="{pre}img/logo.png" alt="{e(c['brand'])}" width="90" height="80" loading="lazy" decoding="async"></picture><p>{AR.L[lang]['tag']}</p><p class="ftr-legal"><b>{c['legal']}</b> dba {c['brand']}<br><a href="mailto:{c['email']}">{c['email']}</a><br>{t['foot_pay']}</p><p class="ftr-legal">{'Also in the Dominican Republic:' if lang == 'en' else 'También en República Dominicana:'} <a href="https://excursionspuntacana.net/{'' if lang == 'en' else 'es/'}">Excursions Punta Cana</a></p></div>
<div><h2 class="ftr-h">Tours</h2><ul>{tours}</ul></div>
<div><h2 class="ftr-h">{t['foot_help']}</h2><ul>{help_}{wa_li}</ul></div>
<div><h2 class="ftr-h">{'Policies' if lang == 'en' else 'Políticas'}</h2><ul>{legal_}</ul><p class="ftr-legal">{t['foot_usd']}</p><p class="ftr-legal"><a href="{pre}{c['t'][other]['dir']}{ofn}" hreflang="{other}" lang="{other}">{t['lang_other']}</a></p></div></div></footer>
{fab}<script src="{pre}app.js?v={c['v']}" defer></script><script src="{pre}ui.js?v={c['v']}" defer></script></body></html>
"""


def step(lid, label, name, val, lo, hi, rm, add):
    return (f'<div class="fld"><span class="lbl" id="{lid}">{label}</span><div class="step" role="group" aria-labelledby="{lid}">'
            f'<button type="button" class="sb" data-step="-1" aria-label="{rm}">−</button>'
            f'<input name="{name}" type="number" inputmode="numeric" min="{lo}" max="{hi}" value="{val}" aria-labelledby="{lid}">'
            f'<button type="button" class="sb" data-step="1" aria-label="{add}">+</button></div></div>')


def bk_form(c, lang, fid, sticky, hotel=""):
    t, k = c["t"][lang], c["k"][lang]
    wa = f'<a class="chat bk-wa-link" href="https://wa.me/{c["wa"]}" target="_blank" rel="noopener">{k["ask_wa"]}</a>' if c["wa"] else ""
    notes = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in k["notes"])
    return f"""<form class="bk{' bk-sticky' if sticky else ''}" id="{fid}" novalidate data-tour="Isla Mujeres Full Experience" data-tour-l="{k['tour_l']}" data-slug="isla-mujeres" data-adult="{c['adult']}" data-child="{c['child']}" data-mode="pay" data-lang="{lang}">
<div class="bk-top"><div class="bk-price"><b>${c['adult']}</b><span>{t['per']}</span></div><p class="bk-kids">{k['kids_line']}</p><p class="bk-kids">{k['public']}</p><p class="bk-op">{I_CHAT}<span>{k['op']}</span></p></div>
<div class="fld dp"><span class="lbl" id="{fid}-dl">{k['date']}</span><button type="button" class="dp-btn" aria-haspopup="dialog" aria-expanded="false" aria-labelledby="{fid}-dl {fid}-dv"><span class="dp-v" id="{fid}-dv">{k['date_ph']}</span>{CAL_SVG}</button><input type="hidden" name="date" value="" data-req="1"><div class="dp-pop" hidden role="dialog" aria-label="{k['date_ph']}" data-prev="{k['prev']}" data-next="{k['next']}"></div></div>
<div class="row2">{step(fid + '-la', k['adults'], 'adults', 2, 1, 30, k['rm'], k['add'])}{step(fid + '-lc', k['kids'], 'children', 0, 0, 20, k['rm'], k['add'])}</div>
<fieldset class="pk-sel"><legend class="lbl">{k['where']}</legend><div class="seg" role="radiogroup"><label><input type="radio" name="{fid}-pk" value="hotel" checked><span>{k['at_hotel']}</span></label><label><input type="radio" name="{fid}-pk" value="nohotel"><span>{k['no_hotel']}</span></label></div>
<div class="pk-h fld"><label for="{fid}-hotel">{k['hotel_l']}</label><input id="{fid}-hotel" name="hotel" maxlength="80" placeholder="{k['hotel_ph']}" value="{e(hotel)}" required autocomplete="off"></div>
<div class="pk-n" hidden><label class="opt"><input type="radio" name="{fid}-nh" value="near" checked><span><b>{k['near_b']}</b><small>{k['near_s']}</small></span></label><div class="fld pk-near"><label for="{fid}-near">{k['near_l']}</label><input id="{fid}-near" name="near" maxlength="80" placeholder="{k['near_ph']}" autocomplete="off"></div></div></fieldset>
<div class="fld"><label for="{fid}-email">{k['email']}</label><input id="{fid}-email" name="email" type="email" maxlength="80" required autocomplete="email"></div>
<p class="hint">{k['hint']}</p>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<button class="btn btn-sea btn-block btn-lg pay" type="submit">{t['book']}</button>
<p class="bk-trust">{I_CARD}<span><b>{k['trust_b']}</b> {k['trust']}</span></p>
<ul class="bk-notes">{notes}</ul>{wa}<p class="msg" role="alert" hidden></p></form>"""


G_SVG = '<svg viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.54 0 6.71 1.22 9.21 3.6l6.85-6.85C35.9 2.38 30.47 0 24 0 14.62 0 6.51 5.38 2.56 13.22l7.98 6.19C12.43 13.72 17.74 9.5 24 9.5z"/><path fill="#4285F4" d="M46.98 24.55c0-1.57-.15-3.09-.38-4.55H24v9.02h12.94c-.58 2.96-2.26 5.48-4.78 7.18l7.73 6c4.51-4.18 7.09-10.36 7.09-17.65z"/><path fill="#FBBC05" d="M10.53 28.59c-.48-1.45-.76-2.99-.76-4.59s.27-3.14.76-4.59l-7.98-6.19C.92 16.46 0 20.12 0 24c0 3.88.92 7.54 2.56 10.78l7.97-6.19z"/><path fill="#34A853" d="M24 48c6.48 0 11.93-2.13 15.89-5.81l-7.73-6c-2.15 1.45-4.92 2.3-8.16 2.3-6.26 0-11.57-4.22-13.47-9.91l-7.98 6.19C6.51 42.62 14.62 48 24 48z"/></svg>'
# Reseñas reales de Google del perfil de la empresa (CASTILLO GLOBAL LLC), texto tal cual (Carlos 28-nov).
# Solo las que no hablan de un tour o lugar de RD. Sin AggregateRating ni nota global: no son reseñas de este tour.
REVIEWS = [
    ("C", "Cristian A.", "Una experiencia única y segura donde conoces y te divierte en las mejores manos recomendado al 100%",
     "A unique and safe experience where you get to know places and have fun in the best hands, 100% recommended"),
    ("E", "Estarling D.", "Me encantó lo bien organizados que son. Sin esperas largas, todo explicado claro y siempre pendientes de que la pasáramos bien. Repetiría seguro.",
     "I loved how well organized they are. No long waits, everything explained clearly, and always making sure we had a good time. I would do it again for sure."),
    ("S", "Susana C.", "Excelente servicio y buena comunicación..me gustó la experiencia",
     "Excellent service and good communication..I liked the experience"),
]
# 2-ene-2027 (regla Carlos 27-nov): Cancún aún no tiene reseñas propias; estas son de Google de clientes de Punta Cana
# (misma empresa). Se dice siempre, nunca se presentan como del tour a Isla Mujeres. Prueba: check_resenas_origen_2ene.py
REV_T = {"en": ("Reviews", "What our customers say", "Google review, Punta Cana, translated from Spanish",
                "Google reviews from our customers in Punta Cana, Dominican Republic. Same company, new in Cancún."),
         "es": ("Opiniones", "Lo que dicen nuestros clientes", "Opinión de Google, Punta Cana",
                "Opiniones de Google de nuestros clientes en Punta Cana, República Dominicana. Misma empresa, nueva en Cancún.")}


def reviews_html(lang):
    kk, hh, src, note = REV_T[lang]
    cards = "".join(
        f'<div class="rv"><span class="g-stars" aria-hidden="true">★★★★★</span><q>{e(es if lang == "es" else en)}</q>'
        f'<span class="rv-by"><span class="{"av av-" + str(i + 1) if i else "av"}" aria-hidden="true">{ini}</span><span><b>{e(name)}</b>'
        f'<span class="g-src">{G_SVG}{src}</span></span></span></div>'
        for i, (ini, name, es, en) in enumerate(REVIEWS))
    return (f'<section class="sec band revs-sec" id="reviews"><div class="wrap"><div class="rev-head"><div><p class="kick">{kk}</p>'
            f'<h2>{hh}</h2><p class="intro rev-src">{note}</p></div></div><div class="rev-g">{cards}</div></div></section>')


LEAD = {
  "en": ("Not booking today? Save this tour", "We email you the price, the pickup at your hotel and the link to book, so you have it when you are ready. No payment, no spam.",
         "Email", "you@email.com", "Hotel (optional)", "e.g. Riu Cancún", "When are you traveling? (optional)", "e.g. March 2027", "Email me the details",
         "One email with the details. Reply “stop” and we won’t write again."),
  "es": ("¿Hoy no reservas? Guarda este tour", "Te mandamos por correo el precio, la recogida en tu hotel y el link para reservar, para que lo tengas cuando estés listo. Sin pago y sin spam.",
         "Correo", "tu@correo.com", "Hotel (opcional)", "ej. Riu Cancún", "¿Cuándo viajas? (opcional)", "ej. marzo 2027", "Mándame los detalles",
         "Un solo correo con los detalles. Responde “stop” y no te escribimos más."),
}


def lead_html(lang):
    """'Guarda este tour' como Punta Cana (form.lead#lead-in): Make Cancún 7228536 (hoja Leads + correo + aviso a info@)."""
    h, p, le, pe, lh, ph, lw, pw, b, fine = LEAD["es" if lang == "es" else "en"]
    return (f'<form class="lead" id="lead-in" data-tour="Isla Mujeres Full Experience" data-slug="isla-mujeres" data-lang="{lang}" novalidate><h3>{h}</h3><p>{p}</p>'
            f'<div class="lead-r"><div class="fld"><label for="ld-email">{le}</label><input id="ld-email" name="email" type="email" maxlength="80" required autocomplete="email" placeholder="{pe}"></div>'
            f'<div class="fld"><label for="ld-hotel">{lh}</label><input id="ld-hotel" name="hotel" maxlength="80" placeholder="{ph}" autocomplete="off"></div>'
            f'<div class="fld"><label for="ld-when">{lw}</label><input id="ld-when" name="when" maxlength="60" placeholder="{pw}"></div></div>'
            '<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>'
            f'<button class="btn btn-sea btn-lg" type="submit">{b}</button><p class="msg" role="alert" hidden></p><p class="lead-ok" role="status" hidden></p><p class="lead-fine">{fine}</p></form>')


LATER = {
  "en": ("Not booking today? Get the price, your hotel pickup and the booking link by email", "No payment now. One email, no spam.", "you@email.com", "Email", "Send"),
  "es": ("¿Hoy no reservas? Te mandamos por correo el precio, la recogida en tu hotel y el link para reservar", "Sin pago ahora. Un solo correo, sin spam.", "tu@correo.com", "Correo", "Enviar"),
}


def later_html(lang, hotel=""):
    """Bloque visible 'recíbelo por correo' bajo el formulario de reserva (lateral y modal), igual que Punta Cana (#178/#179).
    Va al mismo Make Cancún (7228536); en páginas de hotel manda el hotel para que el correo traiga su recogida."""
    h, p, ph, al, b = LATER["es" if lang == "es" else "en"]
    hid = f'<input type="hidden" name="hotel" value="{e(hotel)}">' if hotel else ""
    return (f'<details class="bk-later" open><summary>{h}</summary><form class="lead" data-lang="{lang}" data-tour="Isla Mujeres Full Experience" data-slug="isla-mujeres" novalidate>'
            f'<p>{p}</p>{hid}<div class="save-r"><input name="email" type="email" maxlength="80" required autocomplete="email" placeholder="{ph}" aria-label="{al}">'
            f'<button class="btn btn-sea" type="submit">{b}</button></div>'
            '<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>'
            '<p class="msg" role="alert" hidden></p><p class="lead-ok" role="status" hidden></p></form></details>')


def tour_page(c, lang, fn, ofn, title, desc, ld, hotel=None):
    """Página de tour igual a la de Saona. hotel = (nombre, zona, [horas por salida]) para las páginas por hotel."""
    t, k, h = c["t"][lang], c["k"][lang], c["h"][lang]
    pre = "../" if lang == "es" else ""
    d = pre + t["dir"]
    hn = hotel[0] if hotel else ""
    h1 = h["hotel_h1"].format(h=hn) if hotel else t["h1"]
    lede = h["hotel_p2"].format(h=hn, z=hotel[1]) if hotel else k["lede"]
    # 19-dic (PC #346): en la página de hotel la 1ª pantalla dice la hora de recogida de ESE hotel (salida 8:30, datos del operador)
    key1 = ((f"Pickup at {e(hn)}: {hotel[2][0]}" if lang == "en" else f"Recogida en {e(hn)}: {hotel[2][0]}") if hotel and hotel[2] and hotel[2][0] else k["key1"])
    crumb = f'<a href="{d}index.html">Isla Mujeres</a><span aria-hidden="true">/</span><span>{e(hn)}</span>' if hotel else f'<a href="{d}index.html">Tours</a><span aria-hidden="true">/</span><span>Isla Mujeres</span>'
    # como Punta Cana (#170): en la página de un hotel, '¿Vas mañana?' con su hora y WhatsApp con el hotel ya escrito
    wa_url = f'https://wa.me/{c["wa"]}'
    # como PC: la portada lleva del '¿Vas mañana?' a la página que vende (hora de recogida por hotel)
    tom_html = f'<p class="v2-tom">{k["tomorrow"]} <a href="{d}{h["pick_page"]}">{h["nav_pick"]}</a></p>'
    if hotel and c["wa"]:
        from urllib.parse import quote
        wa_url += "?text=" + quote((f"Hi! I want the Isla Mujeres catamaran. My hotel is {hn}." if lang == "en" else f"¡Hola! Quiero el catamarán a Isla Mujeres. Mi hotel es {hn}."), safe="")
        first = next(((dl, tm) for dl, tm in zip(c["dep_labels"], hotel[2]) if tm), None)
        if first:
            tom_html = (f'<p class="v2-tom tmrw"><b>Going tomorrow?</b> Book here tonight, even late, and we pick you up at <b>{e(hn)}</b> at <b>{first[1]}</b> for the {first[0].split(" · ")[0]} departure. Your ticket arrives by email as soon as you pay.</p>' if lang == "en" else
                        f'<p class="v2-tom tmrw"><b>¿Vas mañana?</b> Reserva aquí esta noche, aunque sea tarde, y te recogemos en <b>{e(hn)}</b> a las <b>{first[1]}</b> para la salida de las {first[0].split(" · ")[0]}. El ticket te llega por correo apenas pagas.</p>')
            # 2-ene: para hoy, la última salida con recogida en este hotel (solo EN y ES; i18n.py quita este bloque)
            dl, tm = [(x, y) for x, y in zip(c["dep_labels"], hotel[2]) if y][-1]; dl = dl.split(" · ")[0]
            wh = "https://wa.me/" + c["wa"] + "?text=" + quote(f"Hi! I want the Isla Mujeres catamaran today. My hotel is {hn}. Adults and kids (ages): " if lang == "en" else f"¡Hola! Quiero el catamarán a Isla Mujeres hoy. Mi hotel es {hn}. Adultos y niños (edades): ", safe="")
            tom_html += "<!--hoy-->" + (f'<p class="v2-tom"><b>Want to go today?</b> The last boat is at {dl}, with pickup at {e(hn)} at <b>{tm}</b>. Bookings close 2 hours before each departure. <a href="{wh}" target="_blank" rel="noopener">Ask for a seat today on WhatsApp</a> or see <a href="isla-mujeres-catamaran-today.html">until what time you can book</a>.</p>' if lang == "en" else
                         f'<p class="v2-tom"><b>¿Quieres ir hoy?</b> El último barco sale a las {dl}, con recogida en {e(hn)} a las <b>{tm}</b>. Las reservas cierran 2 horas antes de cada salida. <a href="{wh}" target="_blank" rel="noopener">Pregunta por WhatsApp si hay lugar hoy</a> o mira <a href="catamaran-isla-mujeres-hoy.html">hasta qué hora puedes reservar</a>.</p>').replace("a las 1:", "a la 1:").replace("a las <b>1:", "a la <b>1:") + "<!--/hoy-->"
    wa_q = (f'<p class="qk-n">{k["q_first"]} <a class="qk-wa" href="{wa_url}" target="_blank" rel="noopener">{k["ask_wa"]}</a></p>' if c["wa"] else "")
    inc_icons = [I_BUS, I_BOAT, I_DRINK, I_FOOD, I_WAVE, I_CLOCK]
    offer_inc = "".join(f"<li>{ic}<span>{a}<small>{b}</small></span></li>" for ic, (a, b) in zip([I_BOAT, I_WAVE, I_FOOD, I_BUS], k["offer_inc"]))
    trust = "".join(f'<div class="ti">{ic}<div><b>{a}</b><span>{b}</span></div></div>' for ic, (a, b) in zip([I_BUS, I_FREE, I_CARD, I_CHAT], k["trust_row"]))
    gal = "".join(pic(pre, s, c["alt"][lang][s], "g") for s in c["gallery"])
    glance = "".join(f"<li>{ic}<div><b>{a}</b><span>{b}</span></div></li>" for ic, (a, b) in zip([I_CLOCK, I_BOAT, I_DRINK, I_KIDS], k["glance"]))
    hlc = "".join(f'<li>{pic(pre, s, a, "", "(min-width:760px) 22vw, 50vw")}<div><b>{a}</b><span>{b}</span></div></li>' for s, a, b in k["hlc"])
    iti = "".join(f'<li><span class="iti-t">{tt}</span><span class="iti-i">{ic}</span><div class="iti-c"><b>{a}</b><span>{b}</span></div></li>' for ic, (tt, a, b) in zip(I_ITI + I_ITI, k["iti"]))
    gtk = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in k["gtk"])
    inc = "".join(f"<li>{ic}<span>{x}</span></li>" for ic, x in zip(inc_icons + [I_KIDS], t["inc"]))
    exc = "".join(f"<li>{x}</li>" for x in t["exc"])
    bring = "".join(f"<li>{x}</li>" for x in k["bring"])
    good = "".join(f"<li>{x}</li>" for x in k["good2"])
    _fk, _fh, _fr = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "facts.json"), encoding="utf-8"))[lang]
    facts_html = ('<section class="blk cmp" id="facts"><div class="sec-h"><p class="kick">' + _fk + '</p><h2>' + _fh + '</h2></div><div class="tbl"><table><tbody>'
                  + "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td></tr>' for a, b in _fr) + '</tbody></table></div></section>') if not hotel else ""
    # tabla de recogida: por hotel (página de hotel) o por zona (rangos)
    if hotel:
        rows = "".join(f'<tr><th scope="row">{dl}</th><td class="tm">{tm or "—"}</td></tr>' for dl, tm in zip(c["dep_labels"], hotel[2]))
        pk_tbl = f'<table><thead><tr><th scope="col">{k["dep"]}</th><th scope="col">{k["pickup"]} · {e(hn)}</th></tr></thead><tbody>{rows}</tbody></table>'
        pk_intro = k["pk_intro_hotel"].format(h=hn)
        # 6-dic: lo único de cada hotel (antes la página era igual a las demás salvo 5 horas). Datos del sistema del operador.
        lead, near = hotel[3] if len(hotel) > 3 else (None, [])
        if lead:
            r = str(lead[0]) if lead[0] == lead[1] else f"{lead[0]}–{lead[1]}"
            pk_tbl += "<p class=\"hint\">" + (f"From {e(hn)}, pickup is {r} minutes before the boat leaves, depending on the departure."
                       if lang == "en" else f"Desde {e(hn)}, la recogida es {r} minutos antes de que salga el barco, según la salida.") + "</p>"
        if near:
            nh = "Hotels on the same pickup route (time for the 8:30 AM departure)" if lang == "en" else "Hoteles en la misma ruta de recogida (hora para la salida de 8:30 AM)"
            nrows = "".join(f'<tr><th scope="row"><a href="{d}{h["hotel_pre"]}{sl}.html">{e(n2)}</a></th><td class="tm">{tm2[0] or "—"}</td></tr>' for n2, sl, tm2 in near)
            pk_tbl += f'<h3 style="margin-top:1rem">{nh}</h3><table><thead><tr><th scope="col">Hotel</th><th scope="col">{c["dep_labels"][0]}</th></tr></thead><tbody>{nrows}</tbody></table>'
    else:
        # como los buggys de Punta Cana: tabla plegable hotel × salida, con las horas del sistema del operador
        heads = "".join(f'<th scope="col">{dl.split(" · ")[0]}</th>' for dl in c["dep_labels"])
        rows = "".join(f'<tr><th scope="row"><a href="{d}{h["hotel_pre"]}{sl}.html">{e(n)}</a></th>' + "".join(f'<td class="tm">{x or "—"}</td>' for x in tm) + "</tr>" for n, sl, tm in c["top_tm"])
        pk_tbl = f'<details class="pkt"><summary>{k["pk_sum"]}</summary><div class="tbl"><table><thead><tr><th scope="col">Hotel</th>{heads}</tr></thead><tbody>{rows}</tbody></table></div></details>'
        pk_intro = k["pk_intro"]
    faq_items = (list(hotel[4]) + k["faq"]) if hotel and len(hotel) > 4 else ([(h["hotel_q"].format(h=hn), h["hotel_a2"].format(h=hn, t=", ".join(f"{dl} → {tm}" for dl, tm in zip(c["dep_labels"], hotel[2]) if tm)))] if hotel else k.get("faq_home", [])) + k["faq"]
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faq_items)
    faq_ask = (f'<div class="faq-ask"><p><b>{k["still_q"]}</b> {k["still_p"]}</p><a class="btn btn-wa" href="{wa_url}" target="_blank" rel="noopener">{WA_SVG}<span>{k["ask_wa"]}</span></a></div>' if c["wa"] else
               f'<div class="faq-ask"><p><b>{k["still_q"]}</b> {k["still_mail"]}</p><a class="btn btn-sea" href="mailto:{c["email"]}">{c["email"]}</a></div>')
    guides = " · ".join(f'<a href="{d}{p}">{n}</a>' for p, n in [(t["price"], t["price_h1"]), (h["pick_page"], h["nav_pick"]), (h["day_page"], h["nav_day"]), (t["how"], t["how_h1"])] + [(G.SLUG[lang][k], G.NAME[lang][k]) for k in ("kids", "deps", "where", "ferry", "weather", "tomorrow")])
    hero_vid = (f'<div class="hero-media" aria-hidden="true"><video class="hv hv-d" data-src="{pre}media/hero_desk.mp4?v={c["v"]}" muted playsinline loop preload="none"></video>'
                f'<video class="hv hv-m" data-src="{pre}media/hero_mob.mp4?v={c["v"]}" muted playsinline loop preload="none"></video></div>')
    mbar_wa = (f'<a class="btn btn-wa mbar-wa" href="{wa_url}" target="_blank" rel="noopener" aria-label="{k["ask_wa"]}">{WA_SVG}</a>' if c["wa"] else "")
    final_wa = (f'<a class="btn btn-wa btn-lg" href="{wa_url}" target="_blank" rel="noopener">{WA_SVG}<span>{k["chat_wa"]}</span></a>' if c["wa"] else "")
    own_btn = (f'<a class="btn btn-wa" href="{wa_url}" target="_blank" rel="noopener">{WA_SVG}<span>{k["msg_wa"]}</span></a>' if c["wa"] else
               f'<a class="btn btn-sea" href="mailto:{c["email"]}">{c["email"]}</a>')
    out = head(c, lang, fn, ofn, title, desc, ld) + header(c, lang, ofn)
    out += f"""<main id="main"><section class="th th-tour th-v2"><picture class="th-img"><source media="(max-width:760px)" type="image/webp" srcset="{pre}img/hero_mob_poster.webp?v={c['v']}"><source media="(max-width:760px)" type="image/jpeg" srcset="{pre}img/hero_mob_poster.jpg?v={c['v']}"><source type="image/webp" srcset="{pre}img/hero_desk_poster.webp?v={c['v']}"><img src="{pre}img/hero_desk_poster.jpg?v={c['v']}" alt="{e(k['hero_alt'])}" width="1280" height="720" fetchpriority="high" decoding="async"></picture>{hero_vid}
<div class="wrap th-in"><nav class="crumb" aria-label="Breadcrumb">{crumb}</nav><p class="eyebrow">{k['eyebrow']}</p><h1>{e(h1)}</h1><p class="lede{'' if hotel else ' lede-facts'}">{e(lede)}</p></div></section>
<div class="wrap offer-w"><div class="offer sa-tight"><div class="v2-strip"><img src="{pre}img/jump-snorkel-800.webp" alt="{e(ALT[lang]['jump-snorkel'])}"><img src="{pre}img/cheers-on-deck-800.webp" alt="{e(ALT[lang]['cheers-on-deck'])}"><img src="{pre}img/isla-mujeres-beach-800.webp" alt="{e(ALT[lang]['isla-mujeres-beach'])}"></div>
<div class="offer-top"><div class="offer-p"><b>${c['adult']}</b><span>{t['per']}</span></div><p class="offer-kids">{k['offer_kids']}</p></div>
<p class="offer-key"><span>✓ {key1}</span><span>✓ {k['key2']}</span></p>
<div class="qk" data-target="bk-m" data-lang="{lang}" data-adult="{c['adult']}" data-child="{c['child']}" data-slug="isla-mujeres" data-tour-l="{k['tour_l']}"><p class="qk-h">{k['qk_h']}</p>
<div class="fld dp"><span class="lbl" id="qk-dl">{k['date']}</span><button type="button" class="dp-btn" aria-haspopup="dialog" aria-expanded="false" aria-labelledby="qk-dl qk-dv"><span class="dp-v" id="qk-dv">{k['date_ph']}</span>{CAL_SVG}</button><input type="hidden" name="date" value=""><div class="dp-pop" hidden role="dialog" aria-label="{k['date_ph']}" data-prev="{k['prev']}" data-next="{k['next']}"></div></div>
<div class="row2">{step('qk-la', k['adults'], 'adults', 2, 1, 30, k['rm'], k['add'])}{step('qk-lc', k['kids'], 'children', 0, 0, 20, k['rm'], k['add'])}</div>
<div class="fld qk-hf"><label class="lbl" for="qk-hotel">{k['your_hotel']} <small>{k['see_time']}</small></label><input id="qk-hotel" name="hotel" maxlength="80" placeholder="{k['hotel_ph']}" value="{e(hn)}" autocomplete="off"></div><p class="hf-r" hidden aria-live="polite"></p>
<button class="btn btn-sea btn-lg btn-block hero-cta v2-cta qk-go" type="button">{k['continue']} · <span class="qk-t">${c['adult'] * 2}</span></button><p class="qk-n">{k['qk_pay']}</p>{wa_q}</div><p class="offer-incl">{k['offer_incl']}</p>
<p class="v2-save">{k['save']}</p><p class="v2-trust">{k['v2_trust']}</p><ul class="offer-inc">{offer_inc}</ul>
<a class="btn btn-sea btn-lg btn-block hero-cta v2-cta qk-desk" href="#bk-side">{k['check_dates']} · ${c['adult']}</a>{tom_html}
<ul class="v2-safe">{''.join(f'<li>{x}</li>' for x in k['safe'])}</ul><p class="offer-op">{I_CHAT}<span><b>{k['op_b']}</b> {k['op_s']} <a href="mailto:{c['email']}">{c['email']}</a></span></p></div></div>
<div class="wrap"><p class="notice" data-cancelled hidden></p></div>
<div class="wrap tb tb-tour"><div class="tb-main"><div class="trust-row">{trust}</div>
<div class="gal gal-tour">{gal}</div>
<section class="blk"><div class="sec-h"><p class="kick">{k['k_over']}</p><h2>{k['h_over']}</h2></div><p class="intro big">{k['intro']}</p><ul class="glance glance-in">{glance}</ul></section>
<section class="blk"><div class="sec-h"><p class="kick">{k['k_hl']}</p><h2>{k['h_hl']}</h2></div><ul class="hlc">{hlc}</ul></section>
{facts_html}<section class="blk"><div class="sec-h"><p class="kick">{k['k_iti']}</p><h2>{k['h_iti']}</h2></div><ol class="iti">{iti}</ol><p class="hint">{c['h'][lang]['day_note']}</p></section>
<div class="gtk"><p class="kick">{t['good_h']}</p><ul>{gtk}</ul></div>
<section class="blk" id="incluye"><div class="sec-h"><p class="kick">{t['inc_h']}</p><h2>{k['h_inc']}</h2></div><div class="inc"><div class="inc-y"><h3>{k['included']}</h3><ul class="ici">{inc}</ul></div><div class="inc-n"><h3>{t['exc_h']}</h3><ul class="xx">{exc}</ul></div></div>
<div class="lists lists-2"><div><h3>{k['h_bring']}</h3><ul class="dt">{bring}</ul></div><div><h3>{t['good_h']}</h3><ul class="dt">{good}</ul></div></div></section>
<section class="blk"><div class="sec-h"><p class="kick">{k['k_vid']}</p><h2>{t['vid_h']}</h2></div><video class="vid" controls muted playsinline preload="none" poster="{pre}img/video-poster.jpg"><source src="{pre}media/full-experience.mp4" type="video/mp4"></video></section>
<section class="blk" id="pickup"><div class="sec-h"><p class="kick">{k['k_pk']}</p><h2>{k['h_pk']}</h2><p class="intro">{pk_intro} <a href="{d}{h['pick_page']}">{k['all_hotels']}</a></p></div>{pk_tbl if not hotel else f'<div class="pk"><div class="tbl">{pk_tbl}</div></div>'}</section>{lead_html(lang) if not hotel and fn == 'index.html' else ''}
</div><aside class="tb-side">{bk_form(c, lang, 'bk-side', True, hn)}{later_html(lang, hn)}</aside></div>
{reviews_html(lang)}<section class="owner"><picture class="own-bg"><source type="image/webp" srcset="{pre}img/catamaran-aerial-800.webp 800w, {pre}img/catamaran-aerial-1600.webp 1600w" sizes="100vw"><img src="{pre}img/catamaran-aerial-1600.jpg" alt="{e(ALT[lang]['catamaran-aerial'])}" width="1600" height="1000" loading="lazy" decoding="async"></picture><div class="wrap narrow"><div class="own"><p class="own-k">{k['own_k']}</p><p class="own-q">{k['own_q']}</p><span class="own-by"><b>Carlos</b> · {k['own_by']}</span><div>{own_btn}</div></div></div></section>
<section class="sec" id="faq"><div class="wrap faq-l"><div class="faq-side"><p class="kick">FAQ</p><h2>{k['h_faq']}</h2>{faq_ask}</div><div class="faq"><p class="faq-more">{k['guides']}: {guides}</p>{faq}</div></div></section>
<section class="final"><picture class="final-bg"><source type="image/webp" srcset="{pre}img/sun-deck-800.webp 800w, {pre}img/sun-deck-1600.webp 1600w" sizes="100vw"><img src="{pre}img/sun-deck-1600.jpg" alt="{e(ALT[lang]['sun-deck'])}" width="1600" height="1000" loading="lazy" decoding="async"></picture><div class="wrap final-in"><div><h2>{k['ready']}</h2><p>{k['ready_p']}</p></div><div class="final-b"><a class="btn btn-sea btn-lg hero-cta" href="#bk-side">{t['book']} · ${c['adult']}</a>{final_wa}</div></div></section></main>
<div class="mbar"><div class="mbar-p"><b>${c['adult']}</b><span>{t['per']}</span></div><div class="mbar-act">{mbar_wa}<button class="btn btn-sea" type="button" data-open="bk-modal">{k['check_dates']}</button></div></div>
<div class="modal" id="bk-modal" hidden><div class="modal-in" role="dialog" aria-modal="true" aria-label="{t['book']}"><button class="x" type="button" data-close aria-label="{k['close']}">×</button>{bk_form(c, lang, 'bk-m', False, hn)}{later_html(lang, hn)}</div></div>
"""
    return out + footer(c, lang, ofn)


def plain_page(c, lang, fn, ofn, title, desc, body, ld=None, noindex=False, art=None):
    t = c["t"][lang]
    pre = "../" if lang == "es" else ""
    d = pre + t["dir"]
    ld = ld or [c["agency"]]
    if art is not None and art.get("faq"):
        ld = ld + [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a)}} for q, a in art["faq"]]}]
    out = head(c, lang, fn, ofn, title, desc, ld, noindex).replace("<body>", '<body class="art-pg">', 1) + header(c, lang, ofn)
    if art is not None:  # plantilla de artículo de Punta Cana
        return out + '<main id="main">' + AR.wrap(lang, d, body, art.get("kick", ""), art.get("crumb", ""), art.get("more"), art.get("faq"), c["adult"], art.get("final")) + "</main>" + footer(c, lang, ofn)
    out += f"""<main id="main"><div class="wrap narrow page">{body}<p class="pg-cta"><a class="btn btn-sea btn-lg" href="{d}index.html#bk-side">{t['book']} · ${c['adult']}</a> <a href="{d}index.html">{t['back']}</a></p></div></main>"""
    return out + footer(c, lang, ofn)
