#!/usr/bin/env python3
"""Genera la web estática de Excursions Isla Mujeres (Cancún) en EN (raíz) y ES (/es/).

Uso:  python3 tools/build.py
Cambia DOMAIN / BRAND / WHATSAPP / EMAIL / precios aquí y vuelve a correr.
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---- datos del negocio (editar aquí) ----
DOMAIN = "excursionscancun.net"           # elegido 27-nov, en el carrito de Namecheap (falta pago de Carlos)
BRAND = "Excursions Cancún"
LEGAL = "CASTILLO GLOBAL LLC"
EMAIL = f"info@{DOMAIN}"
WHATSAPP = "13072426393"                    # +1 307 242 6393 (Sofía Cancún, WhatsApp Cloud API)
ADULT, CHILD = 99, 69                       # niño 5–11: $69 pendiente del sí de Carlos
DEPARTURES = [
    ("norte-0830", "Punta Norte", "8:30"),
    ("perlas-1000", "Las Perlas", "10:00"),
    ("norte-1130", "Punta Norte", "11:30"),
    ("perlas-1300", "Las Perlas", "13:00"),
    ("norte-1430", "Punta Norte", "14:30"),
]

T = {
 "en": {
  "dir": "", "home": "index.html", "price": "isla-mujeres-tour-price.html", "how": "how-to-book-and-pay.html",
  "thanks": "thanks.html", "terms": "terms.html",
  "title": "Isla Mujeres Catamaran Tour from Cancún: $99 with Hotel Pickup and Dock Fee",
  "meta_desc": "Catamaran to Isla Mujeres from Cancún for $99 per adult with hotel pickup and the dock fee included, no extra fees at the marina: Privilege open bar on board, box lunch, 25-minute snorkel with gear and 2.5 hours free on the island. Free cancellation up to 24 h before.",  # 21-dic: solo la meta descripción de la portada; "desc" sigue en el schema de todas las páginas
  "desc": "Catamaran to Isla Mujeres from Cancún: Privilege bar on board, box lunch, 25-minute snorkel with gear and 2.5 hours free on the island. $99 per adult.",
  "h1": "Isla Mujeres catamaran tour from Cancún",
  "lead": "Sail to Isla Mujeres, snorkel in turquoise water and get 2.5 hours free on the island. Pay online and get your ticket by email.",
  "per": "per adult", "kids": f"Kids 5–11 ${CHILD} · 0–4 free",
  "book": "Book now", "skip": "Skip to content", "nav_tour": "The tour", "nav_inc": "What's included", "nav_faq": "Questions", "nav_price": "Price",
  "lang_other": "Español",
  "trust": [("Pickup in Cancún", "Hotels and Airbnbs"), ("Free cancellation", "Up to 24 h before"), ("Pay online", "Secure Stripe checkout"), ("Ticket by email", "Right after paying")],
  "inc_h": "What's included", "inc": ["Hotel pickup and drop-off", "Catamaran to Isla Mujeres", "Privilege bar on board", "Box lunch on board", "25-minute snorkel stop with gear", "2.5 hours free time on Isla Mujeres", "Bilingual host", "Dock fee"],
  "exc_h": "Not included", "exc": ["Entry to IXI Beach club ($5, optional)", "Photos", "Tips"],
  "good_h": "Good to know", "good": ["The tour lasts about 5 hours, plus the ride from and to your hotel.", "Snorkeling is for ages 10 to 60.", "Check in 30 minutes before your departure.", "Bring swimwear, towel, sunscreen and cash for extras."],
  "dep_h": "Departure times", "dep_p": "Pick the marina and time that suit you. We send the exact pickup time from your hotel with your ticket.",
  "gal_h": "What the day looks like", "vid_h": "Watch the tour",
  "f_date": "Date", "f_dep": "Departure", "f_ad": "Adults", "f_ch": "Kids 5–11", "f_inf": "Kids 0–4 (free)", "f_hotel": "Hotel or Airbnb address in Cancún", "f_hotel_ph": "e.g. Hyatt Ziva Cancún", "f_email": "Email",
  "f_total": "Total", "f_hint": "Last step: card, name and phone on Stripe's secure page. Ticket by email right after paying.",
  "f_soon": f"Online booking opens very soon. Write to {EMAIL} and we'll reserve your spot.",
  "f_err": "Please fill in date, departure, hotel and email.",
  "faq_h": "Questions",
  "faq": [
   ("How much is the Isla Mujeres catamaran tour?", f"${ADULT} per adult and ${CHILD} per child aged 5 to 11. Children 0 to 4 go free."),
   ("What is included?", "Catamaran to Isla Mujeres, Privilege bar on board, box lunch, a 25-minute snorkel stop with gear, 2.5 hours free on the island, a bilingual host and the dock fee."),
   ("Where does the catamaran leave from?", "From Las Perlas (10:00 and 13:00) or Punta Norte (8:30, 11:30 and 14:30) in Cancún. Check in 30 minutes before."),
   ("Do you pick me up at my hotel?", "Yes, at hotels and Airbnbs in Cancún. Your exact pickup time comes with your ticket."),
   ("Can I cancel?", "Yes. Free cancellation up to 24 hours before the tour, with a full refund."),
   ("How do I pay?", "Online with card, Apple Pay or Google Pay on Stripe's secure page. 100% prepaid, no cash on the day."),
   ("Can kids snorkel?", "Snorkeling is for ages 10 to 60. Younger kids enjoy the boat and the island."),
  ],
  "foot_pay": "Payments processed securely by Stripe.", "foot_help": "Help", "foot_terms": "Terms and cancellation",
  "price_title": "Isla Mujeres Tour Price from Cancún – $99 per adult",
  "price_desc": f"Isla Mujeres Full Experience catamaran: ${ADULT} per adult, ${CHILD} kids 5–11, 0–4 free. What is included and not included.",
  "price_h1": "Isla Mujeres tour price", "price_tbl": [("Adult (12+)", f"${ADULT}"), ("Child 5–11", f"${CHILD}"), ("Child 0–4", "Free")],
  "cmp_h": "Half day or full day? Compare the total", "cmp_p": "Our tour lasts about 5 hours, with 2.5 hours free on Isla Mujeres, plus the ride from and back to your hotel. Tours sold as \"full day\" (about 7 hours) add a buffet at a beach club; many look cheaper because hotel transport and the $20 dock fee are charged apart.",
  "cmp_th": ["", "With us", "Typical \"full day\" tour"],
  "cmp": [("Price shown", f"${ADULT}", "$57–$79"), ("Hotel pickup and drop-off", "Included", "Often extra"), ("Dock fee ($20)", "Included", "Often paid on site"), ("Food", "Box lunch on board", "Buffet at a beach club"), ("Open bar on board", "Included", "Included"), ("Snorkel with gear", "Included", "Included"), ("Duration", "About 5 h + hotel ride", "About 7 h")],
  "cmp_n": "Prices of other tours seen on public booking sites in November 2026; they change.",
  "how_title": "How to Book and Pay – Isla Mujeres Tour", "how_desc": "Book the Isla Mujeres catamaran online in 2 minutes: pick date and departure, pay on Stripe, get your ticket by email.",
  "how_h1": "How to book and pay", "how_steps": ["Choose your date, departure time and number of people.", "Enter your hotel or Airbnb address in Cancún and your email.", "Pay on Stripe's secure page with card, Apple Pay or Google Pay.", "Get your ticket by email with your pickup time."],
  "thanks_title": "Payment received – your ticket is on its way", "thanks_h1": "Payment received. Thank you!", "thanks_p": "Your ticket with your pickup time arrives by email in a few minutes. Check your spam folder if you don't see it.",
  "terms_title": "Terms and cancellation", "terms_h1": "Terms and cancellation",
  "terms_p": [f"{BRAND} is a trade name of {LEGAL}, a Wyoming LLC.", "Tours are 100% prepaid online through Stripe.", "Free cancellation up to 24 hours before the tour, with a full refund to the same card. Cancellations within 24 hours are not refundable.", "If the port authority closes the port for weather, you choose a new date or get a full refund.", "Snorkeling is for ages 10 to 60."],
  "back": "Back to the tour",
 },
 "es": {
  "dir": "es/", "home": "index.html", "price": "precio-tour-isla-mujeres.html", "how": "como-reservar-y-pagar.html",
  "thanks": "gracias.html", "terms": "terminos.html",
  "title": "Excursión a Isla Mujeres desde Cancún en catamarán: $99 con recogida y muelle incluidos",
  "meta_desc": "Excursión a Isla Mujeres desde Cancún en catamarán por $99 por adulto, con recogida en tu hotel e impuesto de muelle incluidos, sin cargos extra en la marina: barra libre Privilege a bordo, box lunch, snorkel de 25 minutos con equipo y 2.5 horas libres en la isla. Cancelación gratis hasta 24 h antes.",  # 21-dic: solo la meta descripción de la portada; "desc" sigue en el schema de todas las páginas  # 11-dic: GSC "excursion isla mujeres" (17 impr., pos 69,6) = consulta n.º 1 y la portada ES no decía "excursión"
  "desc": "Excursión a Isla Mujeres desde Cancún en catamarán con recogida en tu hotel: barra Privilege a bordo, box lunch, snorkel de 25 minutos con equipo y 2.5 horas libres en la isla. $99 por adulto.",
  "h1": "Tour a Isla Mujeres en catamarán desde Cancún",
  "lead": "Navega a Isla Mujeres, haz snorkel en agua turquesa y disfruta 2.5 horas libres en la isla. Pagas en línea y recibes tu ticket por correo.",
  "per": "por adulto", "kids": f"Niños 5–11 ${CHILD} · 0–4 gratis",
  "book": "Reservar", "skip": "Ir al contenido", "nav_tour": "El tour", "nav_inc": "Qué incluye", "nav_faq": "Preguntas", "nav_price": "Precio",
  "lang_other": "English",
  "trust": [("Recogida en Cancún", "Hoteles y Airbnb"), ("Cancelación gratis", "Hasta 24 h antes"), ("Pago en línea", "Seguro con Stripe"), ("Ticket por correo", "Al momento de pagar")],
  "inc_h": "Qué incluye", "inc": ["Recogida y regreso a tu hotel", "Catamarán a Isla Mujeres", "Barra Privilege a bordo", "Box lunch a bordo", "Parada de snorkel de 25 minutos con equipo", "2.5 horas libres en Isla Mujeres", "Anfitrión bilingüe", "Cargo de muelle"],
  "exc_h": "No incluye", "exc": ["Entrada al club de playa IXI ($5, opcional)", "Fotos", "Propinas"],
  "good_h": "Bueno saber", "good": ["El tour dura unas 5 horas, más el traslado desde y hasta tu hotel.", "El snorkel es para edades de 10 a 60 años.", "Llega 30 minutos antes de tu salida.", "Lleva traje de baño, toalla, bloqueador y efectivo para extras."],
  "dep_h": "Horarios de salida", "dep_p": "Elige la marina y la hora que te convenga. Te mandamos la hora exacta de recogida en tu hotel junto con tu ticket.",
  "gal_h": "Así es el día", "vid_h": "Mira el tour",
  "f_date": "Fecha", "f_dep": "Salida", "f_ad": "Adultos", "f_ch": "Niños 5–11", "f_inf": "Niños 0–4 (gratis)", "f_hotel": "Hotel o dirección del Airbnb en Cancún", "f_hotel_ph": "ej. Hyatt Ziva Cancún", "f_email": "Correo (ahí te llega tu ticket)",
  "f_total": "Total", "f_hint": "Último paso: tarjeta, nombre y teléfono en la página segura de Stripe. Ticket por correo al pagar.",
  "f_soon": f"La reserva en línea abre muy pronto. Escríbenos a {EMAIL} y te apartamos el lugar.",
  "f_err": "Completa fecha, salida, hotel y correo.",
  "faq_h": "Preguntas",
  "faq": [
   ("¿Cuánto cuesta el tour a Isla Mujeres en catamarán?", f"${ADULT} por adulto y ${CHILD} por niño de 5 a 11 años. Niños de 0 a 4 van gratis."),
   ("¿Qué incluye?", "Catamarán a Isla Mujeres, barra Privilege a bordo, box lunch, parada de snorkel de 25 minutos con equipo, 2.5 horas libres en la isla, anfitrión bilingüe y cargo de muelle."),
   ("¿De dónde sale el catamarán?", "De Las Perlas (10:00 y 13:00) o de Punta Norte (8:30, 11:30 y 14:30) en Cancún. Llega 30 minutos antes."),
   ("¿Me recogen en mi hotel?", "Sí, en hoteles y Airbnb de Cancún. La hora exacta de recogida llega con tu ticket."),
   ("¿Puedo cancelar?", "Sí. Cancelación gratis hasta 24 horas antes del tour, con reembolso completo."),
   ("¿Cómo pago?", "En línea con tarjeta, Apple Pay o Google Pay en la página segura de Stripe. Prepago 100 %, sin efectivo el día del tour."),
   ("¿Los niños pueden hacer snorkel?", "El snorkel es para edades de 10 a 60 años. Los más pequeños disfrutan el barco y la isla."),
  ],
  "foot_pay": "Pagos procesados de forma segura por Stripe.", "foot_help": "Ayuda", "foot_terms": "Términos y cancelación",
  "price_title": "Precio del tour a Isla Mujeres desde Cancún – $99 por adulto",
  "price_desc": f"Catamarán Isla Mujeres Full Experience: ${ADULT} por adulto, ${CHILD} niños 5–11, 0–4 gratis. Qué incluye y qué no.",
  "price_h1": "Precio del tour a Isla Mujeres", "price_tbl": [("Adulto (12+)", f"${ADULT}"), ("Niño 5–11", f"${CHILD}"), ("Niño 0–4", "Gratis")],
  "cmp_h": "¿Medio día o día completo? Compara el total", "cmp_p": "Nuestro tour dura unas 5 horas, con 2.5 horas libres en Isla Mujeres, más el traslado desde y hasta tu hotel. Los tours que se venden como \"día completo\" (unas 7 horas) suman un buffet en un club de playa; muchos parecen más baratos porque cobran aparte el transporte del hotel y el cargo de muelle de $20.",
  "cmp_th": ["", "Con nosotros", "Tour típico de \"día completo\""],
  "cmp": [("Precio anunciado", f"${ADULT}", "$57–$79"), ("Recogida y regreso al hotel", "Incluido", "A menudo aparte"), ("Cargo de muelle ($20)", "Incluido", "A menudo se paga en el muelle"), ("Comida", "Box lunch a bordo", "Buffet en club de playa"), ("Barra libre a bordo", "Incluida", "Incluida"), ("Snorkel con equipo", "Incluido", "Incluido"), ("Duración", "Unas 5 h + traslado", "Unas 7 h")],
  "cmp_n": "Precios de otros tours vistos en sitios públicos de reservas en noviembre de 2026; pueden cambiar.",
  "how_title": "Cómo reservar y pagar – Tour a Isla Mujeres", "how_desc": "Reserva el catamarán a Isla Mujeres en 2 minutos: eliges fecha y salida, pagas en Stripe y recibes tu ticket por correo.",
  "how_h1": "Cómo reservar y pagar", "how_steps": ["Elige fecha, hora de salida y número de personas.", "Escribe tu hotel o la dirección de tu Airbnb en Cancún y tu correo.", "Paga en la página segura de Stripe con tarjeta, Apple Pay o Google Pay.", "Recibe tu ticket por correo con tu hora de recogida."],
  "thanks_title": "Pago recibido – tu ticket va en camino", "thanks_h1": "Pago recibido. ¡Gracias!", "thanks_p": "Tu ticket con la hora de recogida llega por correo en unos minutos. Revisa spam si no lo ves.",
  "terms_title": "Términos y cancelación", "terms_h1": "Términos y cancelación",
  "terms_p": [f"{BRAND} es un nombre comercial de {LEGAL}, una LLC de Wyoming.", "Los tours se pagan 100 % por adelantado en línea con Stripe.", "Cancelación gratis hasta 24 horas antes del tour, con reembolso completo a la misma tarjeta. Las cancelaciones dentro de las 24 horas no se reembolsan.", "Si capitanía de puerto cierra el puerto por clima, eliges otra fecha o te devolvemos todo.", "El snorkel es para edades de 10 a 60 años."],
  "back": "Volver al tour",
 },
}

GALLERY = ["catamaran-top", "cheers-on-deck", "isla-mujeres-beach", "jump-snorkel", "snorkel-family", "sun-deck", "sailing-couple", "box-lunch"]
ALT = {
 "en": {"catamaran-aerial": "Catamaran sailing in turquoise water near Isla Mujeres", "catamaran-top": "Catamaran from above on the way to Isla Mujeres", "cheers-on-deck": "Couple toasting on the catamaran deck", "isla-mujeres-beach": "Couple walking on the beach in Isla Mujeres", "jump-snorkel": "Guest jumping into the sea at the snorkel stop", "snorkel-family": "Family with life vests ready to snorkel", "sun-deck": "Guests relaxing on the catamaran sun deck", "sailing-couple": "Couple sailing on the catamaran", "box-lunch": "Guest eating the box lunch on board"},
 "es": {"catamaran-aerial": "Catamarán navegando en agua turquesa cerca de Isla Mujeres", "catamaran-top": "Catamarán visto desde arriba rumbo a Isla Mujeres", "cheers-on-deck": "Pareja brindando en la cubierta del catamarán", "isla-mujeres-beach": "Pareja caminando en la playa de Isla Mujeres", "jump-snorkel": "Persona saltando al mar en la parada de snorkel", "snorkel-family": "Familia con chalecos lista para el snorkel", "sun-deck": "Personas descansando en la cubierta del catamarán", "sailing-couple": "Pareja navegando en el catamarán", "box-lunch": "Persona comiendo el box lunch a bordo"},
}

e = html.escape


def pic(slug, alt, pre, cls="", eager=False, sizes="100vw"):
    lz = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture class="{cls}"><source type="image/webp" srcset="{pre}img/{slug}-800.webp 800w, {pre}img/{slug}-1600.webp 1600w" sizes="{sizes}">'
            f'<img src="{pre}img/{slug}-1600.jpg" alt="{e(alt)}" {lz}></picture>')


def url(lang, page):
    d = T[lang]["dir"]
    p = "" if page == "index.html" else page
    return f"https://{DOMAIN}/{d}{p}"


def head(lang, key_page, title, desc, other_page, extra_ld=None):
    t = T[lang]
    pre = "../" if lang == "es" else ""
    other = "es" if lang == "en" else "en"
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "TravelAgency", "name": BRAND, "url": f"https://{DOMAIN}/", "email": EMAIL, "legalName": LEGAL, "areaServed": ["Cancún", "Isla Mujeres"]}]}
    if extra_ld:
        ld["@graph"] += extra_ld
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="google-site-verification" content="l13xzTMnpkYc7JrtvShP_vwkuTcIuAokLgReaOYVKUM">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(lang, key_page)}">
<link rel="alternate" hreflang="{lang}" href="{url(lang, key_page)}"><link rel="alternate" hreflang="{other}" href="{url(other, other_page)}"><link rel="alternate" hreflang="x-default" href="{url('en', key_page if lang == 'en' else other_page)}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(lang, key_page)}"><meta property="og:image" content="https://{DOMAIN}/img/catamaran-aerial-1600.jpg">
<meta name="theme-color" content="#0E2A3A"><link rel="preload" href="{pre}fonts/figtree.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}site.css?v=1"><script src="{pre}cfg.js?v=1" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head><body><a class="skip" href="#main">{t['skip']}</a>
<header class="hdr"><div class="wrap hdr-in"><a class="logo" href="{pre}{t['dir']}index.html">{BRAND}</a>
<nav><a href="{pre}{t['dir']}index.html#incluye">{t['nav_inc']}</a><a href="{pre}{t['dir']}{t['price']}">{t['nav_price']}</a><a href="{pre}{t['dir']}{H[lang]['pick_page']}">{H[lang]['nav_pick']}</a><a href="{pre}{t['dir']}index.html#faq">{t['nav_faq']}</a>
<a class="lang" href="{pre}{T[other]['dir']}{other_page}" hreflang="{other}">{t['lang_other']}</a><a class="btn btn-sm" href="{pre}{t['dir']}index.html#reservar">{t['book']}</a></nav></div></header>
"""


def foot(lang):
    t = T[lang]
    pre = "../" if lang == "es" else ""
    d = pre + t["dir"]
    return f"""<footer class="ftr"><div class="wrap ftr-in"><div><p class="ftr-b">{BRAND}</p><p><b>{LEGAL}</b> dba {BRAND}<br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{t['foot_pay']}</p></div>
<div><p class="ftr-b">{t['foot_help']}</p><ul><li><a href="{d}{t['price']}">{t['nav_price']}</a></li><li><a href="{d}{t['how']}">{t['how_h1']}</a></li><li><a href="{d}{H[lang]['pick_page']}">{H[lang]['nav_pick']}</a></li><li><a href="{d}{H[lang]['day_page']}">{H[lang]['nav_day']}</a></li><li><a href="{d}{t['terms']}">{t['foot_terms']}</a></li><li><a href="{d}index.html#faq">{t['nav_faq']}</a></li></ul></div></div></footer>
<script src="{pre}book.js?v=1" defer></script></body></html>
"""


def form(lang, hotel=""):
    t = T[lang]
    opts = "".join(f'<option value="{k}">{e(m)} · {h}</option>' for k, m, h in DEPARTURES)
    return f"""<form class="bk" id="reservar" novalidate data-lang="{lang}" data-adult="{ADULT}" data-child="{CHILD}" data-tour="Isla Mujeres Full Experience">
<div class="bk-top"><p class="bk-price"><b>${ADULT}</b> <span>{t['per']}</span></p><p class="bk-kids">{t['kids']}</p></div>
<label class="fld"><span>{t['f_date']}</span><input type="date" name="date" required></label>
<label class="fld"><span>{t['f_dep']}</span><select name="departure" required><option value="">—</option>{opts}</select></label>
<div class="row3"><label class="fld"><span>{t['f_ad']}</span><input type="number" name="adults" min="1" max="30" value="2" inputmode="numeric"></label>
<label class="fld"><span>{t['f_ch']}</span><input type="number" name="children" min="0" max="20" value="0" inputmode="numeric"></label>
<label class="fld"><span>{t['f_inf']}</span><input type="number" name="infants" min="0" max="10" value="0" inputmode="numeric"></label></div>
<label class="fld"><span>{t['f_hotel']}</span><input name="hotel" maxlength="100" placeholder="{e(t['f_hotel_ph'])}" value="{e(hotel)}" required autocomplete="off"></label>
<label class="fld"><span>{t['f_email']}</span><input type="email" name="email" maxlength="80" required autocomplete="email"></label>
<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div>
<p class="total">{t['f_total']}: <b data-total>${ADULT * 2}</b></p>
<p class="hint">{t['f_hint']}</p>
<button class="btn btn-lg btn-block" type="submit">{t['book']}</button>
<p class="msg" role="alert" hidden data-soon="{e(t['f_soon'])}" data-err="{e(t['f_err'])}"></p>
</form>"""


def page_home(lang):
    t = T[lang]
    pre = "../" if lang == "es" else ""
    other_home = "index.html"
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    trip_ld = {"@type": "TouristTrip", "name": "Isla Mujeres Full Experience", "description": t["desc"], "touristType": "Leisure",
               "offers": [{"@type": "Offer", "price": str(ADULT), "priceCurrency": "USD", "url": url(lang, "index.html"), "availability": "https://schema.org/InStock"}]}
    out = head(lang, "index.html", t["title"], t["desc"], other_home, [trip_ld, faq_ld])
    trust = "".join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in t["trust"])
    inc = "".join(f"<li>{x}</li>" for x in t["inc"])
    exc = "".join(f"<li>{x}</li>" for x in t["exc"])
    good = "".join(f"<li>{x}</li>" for x in t["good"])
    deps = "".join(f"<li><b>{h}</b> · {m}</li>" for _, m, h in DEPARTURES)
    gal = "".join(pic(s, ALT[lang][s], pre, "g", sizes="(min-width:900px) 25vw, 50vw") for s in GALLERY)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    out += f"""<main id="main">
<section class="hero"><div class="hero-media" aria-hidden="true"><picture class="hero-img"><source media="(max-width:760px)" srcset="{pre}img/hero_mob_poster.jpg"><img src="{pre}img/hero_desk_poster.jpg" alt="" fetchpriority="high"></picture><video class="hv hv-d" data-src="{pre}media/hero_desk.mp4?v=1" muted playsinline loop preload="none"></video><video class="hv hv-m" data-src="{pre}media/hero_mob.mp4?v=1" muted playsinline loop preload="none"></video></div>
<div class="wrap hero-in"><h1>{t['h1']}</h1><p class="lead">{t['lead']}</p><p class="hero-p"><b>${ADULT}</b> {t['per']} · {t['kids']}</p><a class="btn btn-lg" href="#reservar">{t['book']}</a></div></section>
<div class="wrap"><ul class="trust">{trust}</ul></div>
<div class="wrap tb"><div class="tb-main">
<section id="incluye"><h2>{t['inc_h']}</h2><ul class="chk">{inc}</ul><h3>{t['exc_h']}</h3><ul class="x">{exc}</ul></section>
<section><h2>{t['dep_h']}</h2><p>{t['dep_p']}</p><ul class="deps">{deps}</ul></section>
<section><h2>{t['gal_h']}</h2><div class="gal">{gal}</div></section>
<section><h2>{t['vid_h']}</h2><video class="vid" controls muted playsinline preload="none" poster="{pre}img/video-poster.jpg"><source src="{pre}media/full-experience.mp4" type="video/mp4"></video></section>
<section><h2>{t['good_h']}</h2><ul class="dot">{good}</ul></section>
<section id="faq"><h2>{t['faq_h']}</h2><div class="faq">{faq}</div></section>
</div><aside class="tb-side">{form(lang)}</aside></div>
</main>
<div class="mbar"><p><b>${ADULT}</b> {t['per']}</p><a class="btn" href="#reservar">{t['book']}</a></div>
"""
    return out + foot(lang)


def simple(lang, key, other_key, title, desc, body):
    t = T[lang]
    out = head(lang, t[key], title, desc, T["es" if lang == "en" else "en"][other_key])
    pre = "../" if lang == "es" else ""
    out += f'<main id="main" class="wrap narrow page">{body}<p><a class="btn" href="{pre}{t["dir"]}index.html#reservar">{t["book"]}</a> <a href="{pre}{t["dir"]}index.html">{t["back"]}</a></p></main>'
    return out + foot(lang)


def write(rel, s):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(s)


# ---- páginas de hoteles, recogida por zona y cómo funciona el día ----
import re, unicodedata

# Horas de recogida por hotel: SOLO se publican cuando estén verificadas con la llave de producción.
TIMES_VERIFIED = True
PICKUP_FILE = os.path.join(ROOT, "data", "pickups.json")   # [{zone, name, times{salida: recogida}}]

ZONES = {  # zona de la API -> (EN, ES)
    "Cancun": ("Cancún Hotel Zone and downtown", "Zona Hotelera y centro de Cancún"),
    "Zona Hotelera Cancun": ("Cancún Hotel Zone and downtown", "Zona Hotelera y centro de Cancún"),
    "Cancun Centro": ("Cancún Hotel Zone and downtown", "Zona Hotelera y centro de Cancún"),
    "Playa Mujeres": ("Playa Mujeres and Costa Mujeres", "Playa Mujeres y Costa Mujeres"),
    "Costa Mujeres": ("Playa Mujeres and Costa Mujeres", "Playa Mujeres y Costa Mujeres"),
    "Puerto Morelos": ("Puerto Morelos", "Puerto Morelos"),
}
SKIP = re.compile(r"pendiente|custom_meeting|llegan directo|oficina|aeropuerto|airport|oxxo|chedraui|plaza kokai|fuente malecon", re.I)

# Hoteles grandes con página propia: (nombre en la API, nombre visible)
TOP = [
 ("Hard Rock Cancun", "Hard Rock Hotel Cancún"), ("Riu Cancun", "Riu Cancún"), ("Riu Palace Las Americas", "Riu Palace Las Américas"),
 ("Riu Caribe", "Riu Caribe"), ("Riu Palace Peninsula", "Riu Palace Peninsula"), ("Riu Palace Kukulkan", "Riu Palace Kukulcan"),
 ("Iberostar Cancun", "Iberostar Selection Cancún"), ("Hyatt Ziva Cancun", "Hyatt Ziva Cancún"), ("Hyatt Zilara Cancun", "Hyatt Zilara Cancún"),
 ("Grand Oasis Cancun", "Grand Oasis Cancún"), ("Oasis Palm Beach", "Oasis Palm"), ("Moon Palace Grand", "Moon Palace The Grand Cancún"),
 ("Moon Palace Nizuc", "Moon Palace Cancún"), ("Live Aqua", "Live Aqua Beach Resort Cancún"), ("Secrets The Vine Cancun", "Secrets The Vine Cancún"),
 ("Dreams Sands Cancun", "Dreams Sands Cancún"), ("Krystal Cancun", "Krystal Cancún"), ("Fiesta Americana Condesa", "Fiesta Americana Condesa Cancún"),
 ("Paradisus Cancun", "Paradisus Cancún"), ("Jw Marriott", "JW Marriott Cancún"), ("Marriott Cancun Resort", "Marriott Cancún Resort"),
 ("Westin Laguna Mar", "Westin Lagunamar"), ("Royalton Suites Cancun", "Royalton Suites Cancún"), ("Le Blanc", "Le Blanc Spa Resort Cancún"),
 ("Amare //soul Breathless Cancun", "Breathless Cancún Soul"), ("Temptation Resort", "Temptation Cancún Resort"), ("Club Med", "Club Med Cancún"),
 ("Nizuc Resorts & Spa", "NIZUC Resort & Spa"), ("Presidente Intercontinental", "Presidente InterContinental Cancún"),
 ("Wyndham Alltra // Sunscape Cancun", "Wyndham Alltra Cancún"), ("Beach Palace", "Beach Palace Cancún"), ("Sun Palace", "Sun Palace Cancún"),
 ("Royal Solaris Cancun", "Royal Solaris Cancún"), ("Grand Park Royal Cancun Caribe", "Grand Park Royal Cancún"),
 ("Planet Hollywood Beach Resort", "Planet Hollywood Cancún"), ("Riu Palace Costa Mujeres", "Riu Palace Costa Mujeres"), ("Riu Dunamar", "Riu Dunamar"),
 ("Majestic Elegance Playa Mujeres", "Majestic Elegance Costa Mujeres"), ("Excellence Playa Mujeres", "Excellence Playa Mujeres"),
 ("Secrets Playa Mujeres", "Secrets Playa Mujeres"), ("Dreams Playa Mujeres", "Dreams Playa Mujeres"), ("Palladium Costa G. P.", "Grand Palladium Costa Mujeres"),
 ("Atelier Playa Mujeres", "Atelier Playa Mujeres"), ("Finest Playa Mujeres", "Finest Playa Mujeres"),
]

H = {
 "en": {
  "pick_page": "isla-mujeres-pickup-by-hotel.html", "day_page": "isla-mujeres-tour-itinerary.html", "hotel_pre": "isla-mujeres-catamaran-from-",
  "pick_title": "Isla Mujeres Catamaran: Pickup by Hotel in Cancún", "pick_desc": "Hotels with pickup for the Isla Mujeres catamaran: Cancún Hotel Zone, downtown, Playa Mujeres, Costa Mujeres and Puerto Morelos.",
  "pick_h1": "Pickup time for Isla Mujeres at your hotel", "pick_p": "We pick you up at your hotel lobby or at the closest pickup point. Your exact pickup time comes with your ticket and depends on the departure you choose. Not on the list or staying at an Airbnb? Write the address when you book and we confirm the closest point.",
  "time_by_dep": "Pickup time by departure", "dep": "Departure", "pickup": "Pickup",
  "hotel_title": "{h} Excursions: Isla Mujeres Catamaran $99 with Pickup", "hotel_desc": "Isla Mujeres catamaran tour with pickup at {h}: Privilege bar, box lunch, snorkel and 2.5 hours on the island. $99 per adult.",
  "hotel_h1": "Isla Mujeres catamaran from {h}", "hotel_p": "Pickup at {h} ({z}). Pick your departure, pay online and get your ticket with the exact pickup time by email.",
  "hotel_q": "What time is pickup from {h}?", "hotel_a_pending": "It depends on the departure you choose. Your exact pickup time at {h} comes with your ticket right after paying.",
  "hotel_a_time": "For the {d} departure, pickup at {h} is at {p}. Other departures: {o}.",
  "other_hotels": "Other hotels nearby",
  "day_title": "Isla Mujeres Catamaran Tour: How the Day Works", "day_desc": "Step by step: hotel pickup, check-in at the marina, catamaran with Privilege bar, snorkel, box lunch and 2.5 hours free on Isla Mujeres.",
  "day_h1": "How the day works",
  "day_steps": ["Pickup at your hotel lobby or pickup point. The time comes with your ticket.", "Check in at the marina 30 minutes before your departure (Las Perlas or Punta Norte).", "Sail to Isla Mujeres on the catamaran with the Privilege bar on board.", "25-minute snorkel stop with gear (ages 10 to 60).", "Box lunch on board.", "2.5 hours free on Isla Mujeres to enjoy the beach and the island at your own pace.", "Sail back to Cancún and ride back to your hotel."],
  "day_note": "Return times for each departure are being confirmed with the operator.",
  "nav_pick": "Pickup by hotel", "nav_day": "How the day works",
 },
 "es": {
  "pick_page": "recogida-isla-mujeres-por-hotel.html", "day_page": "itinerario-tour-isla-mujeres.html", "hotel_pre": "catamaran-isla-mujeres-desde-",
  "pick_title": "Catamarán a Isla Mujeres: recogida por hotel en Cancún", "pick_desc": "Hoteles con recogida para el catamarán a Isla Mujeres: Zona Hotelera, centro de Cancún, Playa Mujeres, Costa Mujeres y Puerto Morelos.",
  "pick_h1": "Hora de recogida para Isla Mujeres en tu hotel", "pick_p": "Te recogemos en el lobby de tu hotel o en el punto de recogida más cercano. La hora exacta llega con tu ticket y depende de la salida que elijas. ¿No ves tu hotel o estás en un Airbnb? Escribe la dirección al reservar y te confirmamos el punto más cercano.",
  "time_by_dep": "Hora de recogida por salida", "dep": "Salida", "pickup": "Recogida",
  "hotel_title": "Excursión desde {h}: catamarán a Isla Mujeres $99 con recogida", "hotel_desc": "Tour en catamarán a Isla Mujeres con recogida en {h}: barra Privilege, box lunch, snorkel y 2.5 horas en la isla. $99 por adulto.",
  "hotel_h1": "Catamarán a Isla Mujeres desde {h}", "hotel_p": "Recogida en {h} ({z}). Eliges la salida, pagas en línea y te llega el ticket con la hora exacta de recogida por correo.",
  "hotel_q": "¿A qué hora me recogen en {h}?", "hotel_a_pending": "Depende de la salida que elijas. La hora exacta de recogida en {h} llega con tu ticket al pagar.",
  "hotel_a_time": "Para la salida de las {d}, la recogida en {h} es a las {p}. Otras salidas: {o}.",
  "other_hotels": "Otros hoteles cerca",
  "day_title": "Tour a Isla Mujeres en catamarán: cómo es el día", "day_desc": "Paso a paso: recogida en el hotel, check-in en la marina, catamarán con barra Privilege, snorkel, box lunch y 2.5 horas libres en Isla Mujeres.",
  "day_h1": "Cómo es el día",
  "day_steps": ["Recogida en el lobby de tu hotel o en el punto de recogida. La hora llega con tu ticket.", "Check-in en la marina 30 minutos antes de tu salida (Las Perlas o Punta Norte).", "Navegas a Isla Mujeres en el catamarán con la barra Privilege a bordo.", "Parada de snorkel de 25 minutos con equipo (de 10 a 60 años).", "Box lunch a bordo.", "2.5 horas libres en Isla Mujeres para disfrutar la playa y la isla a tu ritmo.", "Regreso en catamarán a Cancún y traslado de vuelta a tu hotel."],
  "day_note": "Estamos confirmando con el operador la hora de regreso de cada salida.",
  "nav_pick": "Recogida por hotel", "nav_day": "Cómo es el día",
 },
}


def slug(x):
    x = unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", x).strip("-")


def load_pickups():
    if not os.path.exists(PICKUP_FILE):
        return []
    rows = json.load(open(PICKUP_FILE, encoding="utf-8"))
    out, seen = [], set()
    for r in rows:
        if r["zone"] not in ZONES or SKIP.search(r["name"]):
            continue
        k = r["name"].lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(r)
    return out


def times_html(lang, times):
    h = H[lang]
    if not (TIMES_VERIFIED and times):
        return ""
    rows = "".join(f"<tr><td>{d} · {m}</td><td><b>{times.get(d, '—')}</b></td></tr>" for _, m, d in [(k, m, (hh if len(hh) == 5 else "0" + hh)) for k, m, hh in DEPARTURES])
    return f"<h2>{h['time_by_dep']}</h2><table class='ptbl'><tr><th>{h['dep']}</th><th>{h['pickup']}</th></tr>{rows}</table>"


def page_hotel(lang, disp, row, others):
    t, h = T[lang], H[lang]
    pre = "../" if lang == "es" else ""
    other = "es" if lang == "en" else "en"
    z = ZONES[row["zone"]][0 if lang == "en" else 1]
    fn = h["hotel_pre"] + slug(disp) + ".html"
    ofn = H[other]["hotel_pre"] + slug(disp) + ".html"
    times = row.get("times", {})
    if TIMES_VERIFIED and times.get("10:00"):
        oth = ", ".join(f"{d} → {times[d]}" for d in sorted(times) if d != "10:00" and times[d])
        a = h["hotel_a_time"].format(d="10:00", h=disp, p=times["10:00"], o=oth)
    else:
        a = h["hotel_a_pending"].format(h=disp)
    faq = [(h["hotel_q"].format(h=disp), a)] + t["faq"][:2] + t["faq"][4:6]
    ld = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": aa}} for q, aa in faq]}]
    out = head(lang, fn, h["hotel_title"].format(h=disp), h["hotel_desc"].format(h=disp), ofn, ld)
    inc = "".join(f"<li>{x}</li>" for x in t["inc"])
    deps = "".join(f"<li><b>{hh}</b> · {m}</li>" for _, m, hh in DEPARTURES)
    fq = "".join(f"<details open><summary>{q}</summary><p>{aa}</p></details>" if i == 0 else f"<details><summary>{q}</summary><p>{aa}</p></details>" for i, (q, aa) in enumerate(faq))
    oth = "".join(f'<li><a href="{H[lang]["hotel_pre"]}{slug(o)}.html">{e(o)}</a></li>' for o in others)
    out += f"""<main id="main"><div class="wrap tb page-top"><div class="tb-main">
<p class="crumbs"><a href="index.html">Isla Mujeres</a> / <a href="{h['pick_page']}">{h['nav_pick']}</a></p>
<h1>{e(h['hotel_h1'].format(h=disp))}</h1><p class="lead-d">{e(h['hotel_p'].format(h=disp, z=z))}</p>
{pic('catamaran-top', ALT[lang]['catamaran-top'], pre, 'hotel-img', eager=True, sizes='(min-width:900px) 700px, 100vw')}
<section><h2>{t['dep_h']}</h2><p>{t['dep_p']}</p><ul class="deps">{deps}</ul>{times_html(lang, times)}</section>
<section><h2>{t['inc_h']}</h2><ul class="chk">{inc}</ul></section>
<section><h2>{h['nav_day']}</h2><p><a href="{h['day_page']}">{h['day_title']}</a></p></section>
<section id="faq"><h2>{t['faq_h']}</h2><div class="faq">{fq}</div></section>
<section><h2>{h['other_hotels']}</h2><ul class="dot cols">{oth}</ul></section>
</div><aside class="tb-side">{form(lang, disp)}</aside></div></main>
<div class="mbar"><p><b>${ADULT}</b> {t['per']}</p><a class="btn" href="#reservar">{t['book']}</a></div>
"""
    return fn, out + foot(lang)


def build_hotels():
    urls = []
    rows = load_pickups()
    by_name = {r["name"].lower(): r for r in rows}
    top = [(disp, by_name[a.lower()]) for a, disp in TOP if a.lower() in by_name]
    for lang in ("en", "es"):
        t, h = T[lang], H[lang]
        d = t["dir"]
        other = "es" if lang == "en" else "en"
        # páginas por hotel
        for i, (disp, row) in enumerate(top):
            near = [o for o, r in top if r["zone"] == row["zone"] and o != disp][:6]
            fn, html_ = page_hotel(lang, disp, row, near)
            write(d + fn, html_)
            urls.append(url(lang, fn))
        # recogida por hotel (todas)
        groups = {}
        for r in rows:
            groups.setdefault(ZONES[r["zone"]][0 if lang == "en" else 1], []).append(r)
        topnames = {row["name"].lower(): disp for disp, row in top}
        body = f"<h1>{h['pick_h1']}</h1><p>{h['pick_p']}</p>"
        for zname, rs in groups.items():
            items = []
            for r in sorted(rs, key=lambda r: r["name"].lower()):
                nm = topnames.get(r["name"].lower())
                label = e(nm or r["name"].title().replace("//", "/"))
                if nm:
                    label = f'<a href="{h["hotel_pre"]}{slug(nm)}.html">{label}</a>'
                tt = f" · {r['times']['10:00']}" if TIMES_VERIFIED and r["times"].get("10:00") else ""
                items.append(f"<li>{label}{tt}</li>")
            body += f"<h2>{zname}</h2><ul class='dot cols'>{''.join(items)}</ul>"
        write(d + h["pick_page"], simple_any(lang, h["pick_page"], H[other]["pick_page"], h["pick_title"], h["pick_desc"], body))
        urls.append(url(lang, h["pick_page"]))
        # cómo es el día
        steps = "".join(f"<li>{x}</li>" for x in h["day_steps"])
        inc = "".join(f"<li>{x}</li>" for x in t["inc"])
        exc = "".join(f"<li>{x}</li>" for x in t["exc"])
        body = f"<h1>{h['day_h1']}</h1><ol class='steps'>{steps}</ol><p class='hint'>{h['day_note']}</p><h2>{t['dep_h']}</h2><ul class='deps'>" + "".join(f"<li><b>{hh}</b> · {m}</li>" for _, m, hh in DEPARTURES) + f"</ul><h2>{t['inc_h']}</h2><ul class='chk'>{inc}</ul><h2>{t['exc_h']}</h2><ul class='x'>{exc}</ul>"
        write(d + h["day_page"], simple_any(lang, h["day_page"], H[other]["day_page"], h["day_title"], h["day_desc"], body))
        urls.append(url(lang, h["day_page"]))
    return urls


def simple_any(lang, fn, ofn, title, desc, body):
    t = T[lang]
    out = head(lang, fn, title, desc, ofn)
    pre = "../" if lang == "es" else ""
    out += f'<main id="main" class="wrap narrow page">{body}<p><a class="btn" href="{pre}{t["dir"]}index.html#reservar">{t["book"]}</a> <a href="{pre}{t["dir"]}index.html">{t["back"]}</a></p></main>'
    return out + foot(lang)


def build():
    sitemap = []
    for lang in ("en", "es"):
        t = T[lang]
        d = t["dir"]
        write(d + "index.html", page_home(lang))
        rows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td></tr>" for a, b in t["price_tbl"])
        inc = "".join(f"<li>{x}</li>" for x in t["inc"])
        exc = "".join(f"<li>{x}</li>" for x in t["exc"])
        write(d + t["price"], simple(lang, "price", "price", t["price_title"], t["price_desc"],
              f"<h1>{t['price_h1']}</h1><table class='ptbl'>{rows}</table><h2>{t['inc_h']}</h2><ul class='chk'>{inc}</ul><h2>{t['exc_h']}</h2><ul class='x'>{exc}</ul>"))
        steps = "".join(f"<li>{x}</li>" for x in t["how_steps"])
        write(d + t["how"], simple(lang, "how", "how", t["how_title"], t["how_desc"], f"<h1>{t['how_h1']}</h1><ol class='steps'>{steps}</ol>"))
        terms = "".join(f"<p>{x}</p>" for x in t["terms_p"])
        write(d + t["terms"], simple(lang, "terms", "terms", t["terms_title"], t["terms_title"], f"<h1>{t['terms_h1']}</h1>{terms}"))
        write(d + t["thanks"], simple(lang, "thanks", "thanks", t["thanks_title"], t["thanks_title"], f"<h1>{t['thanks_h1']}</h1><p>{t['thanks_p']}</p>").replace("<head>", '<head><meta name="robots" content="noindex">', 1))
        for k in ("home", "price", "how", "terms"):
            sitemap.append(url(lang, t[k]))
    sitemap += build_hotels()
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in sitemap) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thanks.html\nDisallow: /es/gracias.html\nSitemap: https://{DOMAIN}/sitemap.xml\n")
    en, es = T["en"], T["es"]
    llms = [f"# {BRAND}", "", f"> {en['desc']}", "", "## Tour: Isla Mujeres Full Experience (catamaran from Cancún)",
            f"- Price: ${ADULT} per adult (12+), ${CHILD} child 5–11, 0–4 free. USD, 100% prepaid online with Stripe.",
            "- Included: " + "; ".join(en["inc"]) + ".", "- Not included: " + "; ".join(en["exc"]) + ".",
            "- Departures: " + "; ".join(f"{m} {h}" for _, m, h in DEPARTURES) + ". Check in 30 minutes before.",
            "- Pickup: hotels and Airbnbs in Cancún; exact pickup time sent with the ticket.",
            "- Snorkeling ages 10–60.", "- Free cancellation up to 24 hours before.", f"- Contact: {EMAIL}", "",
            "## Pages", f"- [Tour and booking]({url('en', 'index.html')})", f"- [Price]({url('en', en['price'])})", f"- [How to book and pay]({url('en', en['how'])})",
            f"- [Tour en español]({url('es', 'index.html')})", f"- [Precio]({url('es', es['price'])})", ""]
    write("llms.txt", "\n".join(llms))
    write("404.html", simple("en", "terms", "terms", "Page not found", "Page not found", "<h1>Page not found</h1>").replace("<head>", '<head><meta name="robots" content="noindex">', 1))
    write("cfg.js", "/* Configuración Cancún. CHECKOUT vacío = reserva en línea aún no abierta (muestra aviso). */\n"
          "window.EIM_CFG={checkout:'',whatsapp:'" + WHATSAPP + "'};\n")


if __name__ == "__main__":
    build()
    print("ok")
