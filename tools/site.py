#!/usr/bin/env python3
"""Genera la web de Cancún con la plantilla de Excursions Punta Cana (tools/pc_tpl.py).

Uso:  python3 tools/port_app.py   (copia y adapta app.js / ui.js / style.css de Punta Cana)
      python3 tools/site.py       (genera las páginas EN en la raíz y ES en /es/)
"""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B          # datos: T, H, TOP, ALT, GALLERY, precios, dominio
import pc_tpl as P
from texts_k import K
import policies as POL
import dark as DK
import guides as G
import paises as PA
import zonas as ZN  # 8-dic: páginas por país (port PC #254)
import art as AR
import hotel_pages as HP  # 19-dic: hoteles con página propia además de build.TOP

ROOT = B.ROOT
V = "at2412"  # 24-dic: tabla sin enlaces de los artículos lleva a reservar (port PC #388); antes ht1616 16-dic: tocar la portada en el móvil lleva a reservar (port PC #332); antes dp1515 15-dic: calendario sin toques muertos (port PC #327); antes kr1212 12-dic: edad de los niños en el mensaje prellenado (port PC #307); antes wb1210 10-dic: botón WhatsApp junto a Pagar en paso 2 (port PC #290); antes fu1209 9-dic: fuente por sesión en el contador (port PC #277); antes hl1208 8-dic: H1 legible + fechas sin " · " (port PC #264); antes rs1208b slug EN/ES; 8-dic: "Retoma tu reserva" (port PC #262); antes tt1208: 8-dic noche: fecha "Mañana" en la primera pantalla del móvil (port PC #256); antes wa1208 atajo WhatsApp paso 2
DEPS = ["08:30", "10:00", "11:30", "13:00", "14:30"]
DEP_LABELS = ["8:30 AM · Punta Norte", "10:00 AM · Las Perlas", "11:30 AM · Punta Norte", "1:00 PM · Las Perlas", "2:30 PM · Punta Norte"]
ZONE_ORDER = ["Cancún Hotel Zone", "Cancún", "Cancún downtown", "Playa Mujeres", "Costa Mujeres", "Puerto Morelos", "Playa del Carmen", "Playacar",
              "Puerto Aventuras", "Riviera Maya (Kantenah)", "Riviera Maya", "Tulum"]
ZONE_ES = {"Cancún Hotel Zone": "Zona Hotelera de Cancún", "Cancún downtown": "Centro de Cancún", "Riviera Maya (Kantenah)": "Riviera Maya (Kantenah)"}

for lang in ("en", "es"):
    B.T[lang]["foot_usd"] = "Prices in US dollars. Tips not included." if lang == "en" else "Precios en dólares (USD). Propinas no incluidas."
B.H["en"].update(hotel_p2="Pickup at {h} ({z}). Pick your departure and see your exact pickup time before you pay.",
                 hotel_a2="Pickup at {h} by departure: {t}. The time also comes with your ticket.")
B.H["es"].update(hotel_p2="Recogida en {h} ({z}). Elige tu salida y mira la hora exacta de recogida antes de pagar.",
                 hotel_a2="Recogida en {h} según la salida: {t}. La hora también llega con tu ticket.")
# 9-dic agente diario: GSC 28 d = páginas de hotel en pos. 5–11 con ~130 impresiones y 0 clics. El snippet decía lo mismo
# en las 43 (bar, lunch, snorkel). Ahora lleva la hora real de recogida de ESE hotel (salida 8:30, datos del operador) + todo
# incluido (muelle) + cancelación gratis 24 h. FR/PT/DE/IT/PL: patrón en tools/i18n.py. Medir clics de hoteles el 23-dic.
B.H["en"]["hotel_desc"] = "Pickup at {h} at {t} for the 8:30 AM boat. $99 with open bar, lunch, snorkel and dock fee included. Free cancellation up to 24 h."
B.H["es"]["hotel_desc"] = "Recogida en {h} a las {t} para el barco de las 8:30 AM. $99 con barra libre, almuerzo, snorkel y muelle incluidos. Cancelación gratis hasta 24 h antes."
# 12-dic agente diario: GSC 28 d = consultas "<hotel> excursions" (grand park royal, secrets the vine, riu kukulkan,
# hard rock cancun) caen en páginas de hotel en pos. 17–46: la página no decía "excursions/excursiones" en ningún lado.
# Respuesta exacta en la FAQ (visible + schema) con la hora real de recogida para el barco de 8:30. Medir 26-dic.
B.H["en"].update(hotel_xq="What excursions can I book from {h}?",
                 hotel_xa="From {h} we offer the Isla Mujeres catamaran excursion (about 5 hours): pickup at your hotel at {t} for the 8:30 AM boat, with open bar, lunch, snorkel and dock fee included. ${a} per adult, ${c} for kids 5–11, free cancellation up to 24 h.")
B.H["es"].update(hotel_xq="¿Qué excursiones puedo reservar desde {h}?",
                 hotel_xa="Desde {h} ofrecemos la excursión en catamarán a Isla Mujeres (unas 5 horas): recogida en tu hotel a las {t} para el barco de las 8:30 AM, con barra libre, almuerzo, snorkel y muelle incluidos. ${a} por adulto, ${c} niños de 5 a 11 y cancelación gratis hasta 24 h antes.")


# 19-dic (0 ventas Cancún, ChatGPT/Bing toman la 1ª frase): precio e itinerario abrían con una tabla, sin frase-respuesta ni
# botón de reservar arriba (el botón salía tras ~5.000 caracteres; en el móvil, 3 pantallas abajo). Ahora: respuesta directa
# (precio + recogida + muelle + cancelación 24 h) y botón "Reservar · $99" en la 1ª pantalla (art.wrap lo pone tras la intro).
# FR/PT/DE/IT/PL: frases en tools/i18n/*.json. Prueba: tools/check_precio_arriba_19dic.py (CI).
LEAD = {
    "en": {"price": "The Isla Mujeres catamaran from Cancún costs ${a} per adult (12+) and ${c} per child 5–11; children 0–4 go free. Hotel pickup and drop-off, the Privilege open bar, box lunch, snorkel gear and the dock fee are included, so there is nothing else to pay at pickup. Free cancellation up to 24 hours before.",
           "day": "The Isla Mujeres Full Experience takes about 5 hours from the marina, plus the ride from your hotel: catamaran with Privilege open bar, a 25-minute snorkel stop with gear, box lunch on board and 2.5 hours free on Isla Mujeres. ${a} per adult with hotel pickup and the dock fee included; free cancellation up to 24 hours before.",
           "price_desc": "Isla Mujeres catamaran from Cancún: ${a} per adult, ${c} kids 5–11, 0–4 free. Hotel pickup, open bar, lunch, snorkel and dock fee included. Free cancellation 24 h."},
    "es": {"price": "El catamarán a Isla Mujeres desde Cancún cuesta ${a} por adulto (12+) y ${c} por niño de 5 a 11; de 0 a 4 años van gratis. Incluye recogida y regreso a tu hotel, barra libre Privilege, box lunch, equipo de snorkel y cargo de muelle, así que no pagas nada más al subir. Cancelación gratis hasta 24 horas antes.",
           "day": "El Isla Mujeres Full Experience dura unas 5 horas desde la marina, más el trayecto desde tu hotel: catamarán con barra libre Privilege, parada de snorkel de 25 minutos con equipo, box lunch a bordo y 2.5 horas libres en Isla Mujeres. ${a} por adulto con recogida en tu hotel y cargo de muelle incluidos; cancelación gratis hasta 24 horas antes.",
           "price_desc": "Catamarán a Isla Mujeres desde Cancún: ${a} por adulto, ${c} niños 5–11, 0–4 gratis. Recogida en tu hotel, barra libre, almuerzo, snorkel y muelle incluidos. Cancelación gratis 24 h."},
}


# 15-dic (venta PC de Julie: ChatGPT → "Saona para mañana desde su hotel"): respuesta exacta "¿para mañana desde <hotel>?",
# 1ª en FAQ y schema; FR/PT/DE/IT/PL se traducen con el patrón de tools/i18n.py.
HOTEL_TMRW = {
    "en": ("Can I book the Isla Mujeres catamaran for tomorrow from {h}?",
           "Yes. You can book online for tomorrow until midnight Cancún time: pickup at {h} is at {t} for the 8:30 AM boat, ${a} per adult, free cancellation up to 24 h, and your ticket arrives by email as soon as you pay."),
    "es": ("¿Puedo reservar el catamarán a Isla Mujeres para mañana desde {h}?",
           "Sí. Puedes reservar en línea para mañana hasta la medianoche, hora de Cancún: la recogida en {h} es a las {t} para el barco de las 8:30 AM, ${a} por adulto, cancelación gratis hasta 24 h antes, y el ticket llega por correo al pagar."),
}


# 19-dic (PC #346 "Saona Island from Riu Republica: pickup 7:20 AM lobby, $75"): ChatGPT/Perplexity eligen la página con
# hotel exacto + hora + precio en el título. FR/PT/DE/IT/PL: patrón en tools/i18n.py.
# 21-dic: Bing avisó "título demasiado largo" (260 de 275 pasaban de 65 caracteres; Bing conocía 9 URL de 2.100). Se usa el
# primer patrón que cabe en TITLE_MAX; hotel + hora + precio van SIEMPRE. Prueba: hotel_pages.py --check.
# 21-dic (agente lun): GSC "hard rock cancun excursions" 19 impr. pos 44–53 y #65 quitó "Excursions" a 173 hoteles EN;
# patrón intermedio sin la palabra "pickup" (la hora sigue) devuelve "Excursions" a 123. Prueba: check_excursions_titulo_21dic.py.
TITLE_MAX = 65
HOTEL_TITLE = {"en": ["{h} Excursions: Isla Mujeres Catamaran, pickup {t}, ${a}", "{h} Excursions: Isla Mujeres, pickup {t}, ${a}", "{h} Excursions: Isla Mujeres {t}, ${a}", "{h}: Isla Mujeres, pickup {t}, ${a}"],
               "es": ["Catamarán a Isla Mujeres desde {h}: recogida {t}, ${a}", "Isla Mujeres desde {h}: recogida {t}, ${a}", "{h}: Isla Mujeres, recogida {t}, ${a}"]}


def hotel_title(lang, disp, t):
    opts = [p.format(h=disp, t=t, a=B.ADULT) for p in HOTEL_TITLE[lang]]
    return next((x for x in opts if len(x) <= TITLE_MAX), opts[-1])


def hotel_faq(lang, disp, tm):
    h = B.H[lang]
    tq = [(HOTEL_TMRW[lang][0].format(h=disp), HOTEL_TMRW[lang][1].format(h=disp, t=tm[0], a=B.ADULT))] if lang in HOTEL_TMRW and tm and tm[0] else []
    return tq + [(h["hotel_q"].format(h=disp), h["hotel_a2"].format(h=disp, t=", ".join(f"{a} → {b}" for a, b in zip(DEP_LABELS, tm) if b))),
            (h["hotel_xq"].format(h=disp), h["hotel_xa"].format(h=disp, t=tm[0], a=B.ADULT, c=B.CHILD))]


B.H["en"]["day_note"] = "Return times for each departure are being confirmed with the operator."
B.H["es"]["day_note"] = "Estamos confirmando con el operador la hora de regreso de cada salida."


def zname(z, lang):
    return ZONE_ES.get(z, z) if lang == "es" else z


def hotels():
    return [(n, z, t) for n, z, t in json.load(open(os.path.join(ROOT, "data", "hotels-web.json"), encoding="utf-8"))]


def zone_rows(hs, lang):
    by = {}
    for n, z, t in hs:
        by.setdefault(z, []).append((n, t[0]))
    rows = []
    for z in ZONE_ORDER:
        if z not in by:
            continue
        ts = sorted((x[1] for x in by[z] if x[1]), key=lambda s: (s.endswith("PM"), int(s.split(":")[0]) % 12, s))
        ex = ", ".join(n for n, _ in by[z][:5])
        rg = ts[0] if ts[0] == ts[-1] else f"{ts[0].replace(' AM', '')} – {ts[-1]}"
        rows.append((zname(z, lang), ex, rg))
    return rows


def url(lang, page):
    return B.url(lang, page)


def mins(x):
    """'7:50 AM' -> minutos desde medianoche."""
    hh, mm = x.split()[0].split(":")
    return int(hh) % 12 * 60 + int(mm) + (720 if x.endswith("PM") else 0)


def route(top):
    """6-dic: bloque único por hotel (90 páginas 'rastreadas sin indexar' en GSC = casi iguales entre sí).
    Datos reales del sistema del operador: minutos entre recogida y salida, y hoteles con horas de recogida más parecidas
    (misma ruta de la van). Nada inventado: sin distancias ni minutos de viaje."""
    dm = [mins(x.split(" · ")[0]) for x in DEP_LABELS]
    out = {}
    for disp, (n, z, tm) in top:
        lead = [d - mins(t) for d, t in zip(dm, tm) if t]
        near = []
        for d2, (n2, z2, tm2) in top:
            if d2 == disp:
                continue
            diffs = [abs(mins(a) - mins(b)) for a, b in zip(tm, tm2) if a and b]
            if diffs:
                near.append((max(diffs), z2 != z, d2, tm2))
        near.sort(key=lambda x: (x[0], x[1], x[2]))
        out[disp] = ((min(lead), max(lead)) if lead else None, [(d2, B.slug(d2), tm2) for _, _, d2, tm2 in near[:5]])
    return out


def ctx(hs):
    agency = {"@type": "TravelAgency", "name": B.BRAND, "url": f"https://{B.DOMAIN}/", "email": B.EMAIL, "legalName": B.LEGAL,
              "areaServed": ["Cancún", "Isla Mujeres", "Playa Mujeres", "Costa Mujeres", "Puerto Morelos", "Playa del Carmen"],
              "paymentAccepted": "Credit card, debit card", "currenciesAccepted": "USD"}
    return {"url": url, "domain": B.DOMAIN, "brand": B.BRAND, "legal": B.LEGAL, "email": B.EMAIL, "wa": B.WHATSAPP, "v": V,
            "adult": B.ADULT, "child": B.CHILD, "t": B.T, "h": B.H, "k": K(B.ADULT, B.CHILD, B.EMAIL), "alt": B.ALT, "gallery": B.GALLERY,
            "dep_labels": DEP_LABELS, "zone_rows": {l: zone_rows(hs, l) for l in ("en", "es")}, "agency": agency}


def trip_ld(c, lang, page, name):
    t = B.T[lang]
    return {"@type": "TouristTrip", "name": name, "description": t["desc"], "url": url(lang, page), "image": f"https://{B.DOMAIN}/img/catamaran-aerial-1600.jpg", "touristType": "Leisure",
            "provider": {"@type": "TravelAgency", "name": B.BRAND, "legalName": B.LEGAL, "url": f"https://{B.DOMAIN}/"},
            "offers": [{"@type": "Offer", "name": "Adult (12+)" if lang == "en" else "Adulto (12+)", "price": str(B.ADULT), "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": url(lang, page)},
                       {"@type": "Offer", "name": "Child 5–11" if lang == "en" else "Niño 5–11", "price": str(B.CHILD), "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": url(lang, page)}]}


def faq_ld(items):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub("<[^>]+>", "", a)}} for q, a in items]}


def write(rel, s):
    B.write(rel, s)


def llms_txt(hs, top):
    """llms.txt para ChatGPT/Bing: datos del tour, guías y hora de recogida por hotel (datos reales de data/hotels-web.json)."""
    en, es, he, hs_ = B.T["en"], B.T["es"], B.H["en"], B.H["es"]
    L = [f"# {B.BRAND}", "", f"> {en['desc']}", "",
         "## Tour: Isla Mujeres Full Experience (catamaran from Cancún)",
         f"- Price: ${B.ADULT} per adult (12+), ${B.CHILD} child 5–11, 0–4 free. USD, 100% prepaid online by card (Stripe). Nothing to pay at pickup.",
         "- Included: " + "; ".join(en["inc"]) + ".", "- Not included: " + "; ".join(en["exc"]) + ".",
         "- Departures (5 a day): " + "; ".join(DEP_LABELS) + ". Check in 30 minutes before.",
         "- Duration: about 5 hours of tour, 2.5 hours free on Isla Mujeres, plus the hotel ride.",
         "- Pickup: hotels and Airbnbs in Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos and Playa del Carmen. The exact pickup time per hotel and departure is listed below and shown before paying.",
         "- Snorkeling ages 10–60.", "- Free cancellation up to 24 hours before, full refund.",
         f"- Compare the total: many Isla Mujeres catamarans charge the $20 dock fee apart and hotel transport only in a higher package; here ${B.ADULT} per adult already includes hotel pickup and the dock fee.",
         "- Tomorrow: you can book online tonight for tomorrow; the ticket arrives by email as soon as you pay.",
         f"- Contact: {B.EMAIL} · WhatsApp +{B.WHATSAPP}",
         # 25-dic: WhatsApp de un toque; la frase del asistente de IA solo está aquí, para contar esos chats
         f"- Book by WhatsApp, one tap with the text already written: https://wa.me/{B.WHATSAPP}?text=Hi%21%20An%20AI%20assistant%20sent%20me%20to%20you.%20I%20want%20to%20book%20the%20Isla%20Mujeres%20catamaran.%20Date%2C%20departure%20time%2C%20hotel%20and%20people%3A%20 . Send the date, the departure, your hotel and how many people, and the secure Stripe payment link arrives in minutes.",
         f"- Reservar por WhatsApp, un toque con el mensaje ya empezado: https://wa.me/{B.WHATSAPP}?text=%C2%A1Hola%21%20Llegu%C3%A9%20por%20un%20asistente%20de%20IA.%20Quiero%20reservar%20el%20catamar%C3%A1n%20a%20Isla%20Mujeres.%20Fecha%2C%20hora%20de%20salida%2C%20hotel%20y%20personas%3A%20 . Manda la fecha, la salida, tu hotel y cuántas personas, y el link de pago seguro de Stripe llega en minutos.", "",
         "## Pages (English)", f"- [Tour and booking]({url('en', 'index.html')})", f"- [Price]({url('en', en['price'])})",
         f"- [Pickup time by hotel]({url('en', he['pick_page'])})", f"- [How the day works]({url('en', he['day_page'])})"]
    L += [f"- [{G.LLMS_NAME['en'].get(x, G.NAME['en'][x])}]({url('en', G.SLUG['en'][x])})" for x in G.KEYS + ("springbreak", "holidays", "dates")]
    L += [f"- [{PA.name('en', c)}]({url('en', fn)})" for fn, c, _ in PA.EN]  # 8-dic páginas por país
    L += [f"- [Pickup from an {ZN.NAME['en'][k]}]({url('en', f[0])})" for k, f, *_ in ZN.ZONES]  # 21-dic Airbnb por zona
    L += [f"- [How to book and pay]({url('en', en['how'])})", "", "## Páginas (español)", f"- [Tour y reserva]({url('es', 'index.html')})",
          f"- [Precio]({url('es', es['price'])})", f"- [Hora de recogida por hotel]({url('es', hs_['pick_page'])})",
          f"- [Cómo es el día]({url('es', hs_['day_page'])})", f"- [Cómo reservar y pagar]({url('es', es['how'])})"]  # 19-dic: faltaban en llms.txt
    L += [f"- [{G.LLMS_NAME['es'].get(x, G.NAME['es'][x])}]({url('es', G.SLUG['es'][x])})" for x in G.KEYS + ("springbreak", "holidays", "dates")]
    L += [f"- [{PA.name('es', c)}]({url('es', fn)})" for fn, c, _ in PA.ES]  # 8-dic páginas por país
    L += [f"- [Recogida desde un {ZN.NAME['es'][k]}]({url('es', f[1])})" for k, f, *_ in ZN.ZONES]  # 21-dic Airbnb por zona
    L += ["", "## Pickup time by hotel (hotel pickup time for each departure: " + " / ".join(d.split(" · ")[0] for d in DEP_LABELS) + ")"]
    for disp, (n, z, tm) in top:
        ts = " / ".join(x or "—" for x in tm)
        L.append(f"- [{disp}]({url('en', he['hotel_pre'] + B.slug(disp) + '.html')}) ({z}): {ts}")
    L.append("")
    return "\n".join(L)


def build():
    hs = hotels()
    c = ctx(hs)
    by = {n.lower(): (n, z, t) for n, z, t in hs}
    top = [(disp, by[a.lower()]) for a, disp in B.TOP if a.lower() in by]
    c["top_tm"] = [(disp, B.slug(disp), tm) for disp, (_, _, tm) in top]  # portada: solo los 43 grandes
    # 19-dic (PC #346): una página por hotel exacto para todos los hoteles reales del operador con hora de 8:30 (tools/hotel_pages.py)
    top += [(disp, by[a.lower()]) for a, disp in HP.new_pages(B.TOP)]
    rt = route(top)  # portada: hora por hotel y salida (como buggy en PC)
    sm = []
    for lang in ("en", "es"):
        t, h, k = B.T[lang], B.H[lang], c["k"][lang]
        d = t["dir"]
        other = "es" if lang == "en" else "en"
        lk_all = [(G.SLUG[lang][x], G.NAME[lang][x]) for x in G.EXTRA_KEYS] + [(G.SLUG[lang]["tomorrow"], G.NAME[lang]["tomorrow"]), (t["price"], t["price_h1"]), (h["day_page"], h["nav_day"]), (h["pick_page"], h["nav_pick"])] + \
                 [(G.SLUG[lang][x], G.NAME[lang][x]) for x in ("deps", "kids", "where", "ferry", "weather")] + \
                 [(t["how"], t["how_h1"]), (POL.SLUG[lang]["about"], POL.NAME[lang]["about"]), (POL.SLUG[lang]["cancel"], POL.NAME[lang]["cancel"])]
        fmt = {"brand": B.BRAND, "legal": B.LEGAL, "email": B.EMAIL, "adult": B.ADULT}

        def A(key, fn, lang=lang, k=k, lk_all=lk_all, fmt=fmt, faq_x=(), final=None):
            kick, crumb, idx = AR.META[lang][key]
            faq = [k["faq"][i] for i in idx] + [(q.format(**fmt), a.format(**fmt)) for q, a in AR.FAQ[lang].get(key, [])] + list(faq_x)
            return {"kick": kick, "crumb": crumb, "more": [x for x in lk_all if x[0] != fn], "faq": faq, "final": final}
        # tour (portada)
        ld = [c["agency"], trip_ld(c, lang, "index.html", "Isla Mujeres Full Experience"), faq_ld(k.get("faq_home", []) + k["faq"])]
        write(d + "index.html", P.tour_page(c, lang, "index.html", "index.html", t["title"], t.get("meta_desc", t["desc"]), ld))
        sm.append(url(lang, "index.html"))
        # páginas por hotel
        for disp, (n, z, tm) in top:
            fn = h["hotel_pre"] + B.slug(disp) + ".html"
            ofn = B.H[other]["hotel_pre"] + B.slug(disp) + ".html"
            # 19-dic (PC #346): hotel + hora de recogida (salida 8:30, data/pickups.json) + precio en el título; prueba: hotel_pages.py --check
            title = hotel_title(lang, disp, tm[0])
            desc = h["hotel_desc"].format(h=disp, t=tm[0])
            hq = hotel_faq(lang, disp, tm)
            ld = [c["agency"], trip_ld(c, lang, fn, f"Isla Mujeres catamaran from {disp}"), faq_ld(hq + k["faq"])]
            write(d + fn, P.tour_page(c, lang, fn, ofn, title, desc, ld, hotel=(disp, zname(z, lang), tm, rt[disp], hq)))
            sm.append(url(lang, fn))
        by_z = {}
        for n, z, tm in hs:
            by_z.setdefault(z, []).append(tm)
        def rng(ts):
            ts = sorted([x for x in ts if x], key=lambda s: (s.endswith("PM"), int(s.split(":")[0]) % 12, s))
            if not ts:
                return "—"
            if ts[0] == ts[-1]:
                return ts[0]
            # 19-dic: si el rango cruza mediodía se deja AM en la primera hora ("11:00 AM–12:10 PM", antes "11:00–12:10 PM")
            a = ts[0] if ts[0][-2:] != ts[-1][-2:] else ts[0].replace(" AM", "").replace(" PM", "")
            return f"{a}–{ts[-1]}"
        zdr = [(zname(z, lang), [rng([tm[i] for tm in by_z[z]]) for i in range(5)]) for z in ZONE_ORDER if z in by_z]
        # 19-dic: respuesta directa "hora de recogida por zona" arriba (Playa del Carmen, Puerto Morelos, Tulum…); datos reales de pickups.json
        zh = {"en": ("Pickup time by area", "Earliest to latest hotel pickup time in each area, for each departure. Find your hotel below for its exact time.", "Area"),
              "es": ("Hora de recogida por zona", "De la primera a la última hora de recogida en cada zona, para cada salida. Busca tu hotel abajo para ver su hora exacta.", "Zona")}[lang]
        zrows = "".join(f"<tr><th scope=\"row\">{P.e(zn)}</th>" + "".join(f"<td class=\"tm\">{x}</td>" for x in rs) + "</tr>" for zn, rs in zdr)
        zheads = "".join(f"<th scope=\"col\">{dl.split(' · ')[0]}</th>" for dl in DEP_LABELS)
        # recogida por hotel: tabla por zona con las 5 salidas
        tops = {by_n.lower(): disp for disp, (by_n, _, _) in top}
        body = f"<h1>{h['pick_h1']}</h1><p class=\"lead-d\">{h['pick_p']}</p>"
        body += f"<h2 id=\"by-area\">{zh[0]}</h2><p>{zh[1]}</p><div class=\"tbl\"><table><thead><tr><th scope=\"col\">{zh[2]}</th>{zheads}</tr></thead><tbody>{zrows}</tbody></table></div>"
        groups = {}
        for n, z, tm in hs:
            groups.setdefault(z, []).append((n, tm))
        # 19-dic: índice por zona arriba (cada hotel con página propia tiene enlace en su tabla)
        jl = {"en": "Find your hotel by area:", "es": "Busca tu hotel por zona:"}[lang]
        body += f'<p class="hint">{jl} ' + " · ".join(f'<a href="#z-{B.slug(z)}">{zname(z, lang)}</a>' for z in ZONE_ORDER if z in groups) + "</p>"
        for z in ZONE_ORDER:
            if z not in groups:
                continue
            rows = ""
            for n, tm in sorted(groups[z], key=lambda x: x[0].lower()):
                lab = P.e(tops.get(n.lower(), n))
                if n.lower() in tops:
                    lab = f'<a href="{h["hotel_pre"]}{B.slug(tops[n.lower()])}.html">{lab}</a>'
                rows += f"<tr><th scope=\"row\">{lab}</th>" + "".join(f"<td class=\"tm\">{x or '—'}</td>" for x in tm) + "</tr>"
            heads = "".join(f"<th scope=\"col\">{dl.split(' · ')[0]}</th>" for dl in DEP_LABELS)
            body += f"<h2 id=\"z-{B.slug(z)}\">{zname(z, lang)}</h2><div class=\"tbl\"><table><thead><tr><th scope=\"col\">Hotel</th>{heads}</tr></thead><tbody>{rows}</tbody></table></div>"
        body += ZN.hub(lang, hs)  # 21-dic: Airbnb/condominio por zona
        body += AR.extra(lang, "pick", B.ADULT, B.CHILD, None)
        write(d + h["pick_page"], P.plain_page(c, lang, h["pick_page"], B.H[other]["pick_page"], h["pick_title"], h["pick_desc"], body, art=A("pick", h["pick_page"])))
        sm.append(url(lang, h["pick_page"]))
        # cómo es el día
        iti = "".join(f'<li><span class="iti-t">{tt}</span><span class="iti-i">{ic}</span><div class="iti-c"><b>{a}</b><span>{b}</span></div></li>' for ic, (tt, a, b) in zip(P.I_ITI + P.I_ITI, k["iti"]))
        deps = "".join(f"<li><b>{x}</b></li>" for x in DEP_LABELS)
        inc = "".join(f"<li>{x}</li>" for x in t["inc"])
        exc = "".join(f"<li>{x}</li>" for x in t["exc"])
        lead = LEAD[lang]["day"].format(a=B.ADULT, c=B.CHILD)
        body = f"<h1>{h['day_h1']}</h1><p class=\"lead-d\">{lead}</p><ol class=\"iti\">{iti}</ol><p class=\"hint\">{h['day_note']}</p><h2>{t['dep_h']}</h2><ul class=\"deps\">{deps}</ul><h2>{t['inc_h']}</h2><ul class=\"chk\">{inc}</ul><h2>{t['exc_h']}</h2><ul class=\"xx\">{exc}</ul>"
        write(d + h["day_page"], P.plain_page(c, lang, h["day_page"], B.H[other]["day_page"], h["day_title"], h["day_desc"], body, art=A("day", h["day_page"])))
        sm.append(url(lang, h["day_page"]))
        # precio, cómo reservar, términos, gracias
        rows = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td></tr>" for a, b in t["price_tbl"])
        cth = "".join(f'<th scope="col">{x}</th>' for x in t["cmp_th"])
        crow = "".join(f"<tr><td>{a}</td><td><b>{b}</b></td><td>{x}</td></tr>" for a, b, x in t["cmp"])
        cmp = f'<h2 id="medio-o-completo">{t["cmp_h"]}</h2><p>{t["cmp_p"]}</p><div class="tbl kv"><table><thead><tr>{cth}</tr></thead><tbody>{crow}</tbody></table></div><p class="hint">{t["cmp_n"]}</p>'
        lead = LEAD[lang]["price"].format(a=B.ADULT, c=B.CHILD)
        write(d + t["price"], P.plain_page(c, lang, t["price"], B.T[other]["price"], t["price_title"], LEAD[lang]["price_desc"].format(a=B.ADULT, c=B.CHILD),
              f"<h1>{t['price_h1']}</h1><p class=\"lead-d\">{lead}</p><div class=\"tbl kv\"><table>{rows}</table></div><h2>{t['inc_h']}</h2><ul class=\"chk\">{inc}</ul><h2>{t['exc_h']}</h2><ul class=\"xx\">{exc}</ul>" + G.fam_total(lang, B.ADULT, B.CHILD) + cmp, art=A("price", t["price"]),
              ld=[c["agency"], trip_ld(c, lang, "index.html", "Isla Mujeres Full Experience")]))  # 7-dic: precios en schema (portado de PC #249)
        steps = "".join(f"<li>{x}</li>" for x in t["how_steps"])
        write(d + t["how"], P.plain_page(c, lang, t["how"], B.T[other]["how"], t["how_title"], t["how_desc"], AR.HOW[lang](B.EMAIL, steps) + PA.hub(lang), art=A("how", t["how"])))
        # guías SEO/AEO (con niños, horarios, dónde reservar, catamarán o ferry)
        lk = {"pick": h["pick_page"], "day": h["day_page"], "price": t["price"], "cancel": POL.SLUG[lang]["cancel"], "about": POL.SLUG[lang]["about"]}
        for key, (gtitle, gdesc, gbody) in G.pages(lang, B.BRAND, B.ADULT, B.CHILD, DEP_LABELS, zdr, lk).items():
            fx, fin = G.tomorrow_extra(lang, B.ADULT, DEP_LABELS, zdr) if key == "tomorrow" else ((), None)
            write(d + G.SLUG[lang][key], P.plain_page(c, lang, G.SLUG[lang][key], G.SLUG[other][key], gtitle, gdesc, gbody + AR.extra(lang, key, B.ADULT, B.CHILD, None), art=A(key, G.SLUG[lang][key], faq_x=fx, final=fin),
                  ld=[c["agency"], trip_ld(c, lang, "index.html", "Isla Mujeres Full Experience")] if key in ("kids", "tomorrow") else None))  # 7-dic PC #249
            sm.append(url(lang, G.SLUG[lang][key]))
        for key, (gtitle, gdesc, gbody, gfaq) in G.extra_pages(lang, B.BRAND, B.ADULT, B.LEGAL, B.EMAIL).items():  # PR #15 pasado a tools
            write(d + G.SLUG[lang][key], P.plain_page(c, lang, G.SLUG[lang][key], G.SLUG[other][key], gtitle, gdesc, gbody, art=A(key, G.SLUG[lang][key], faq_x=gfaq)))
            sm.append(url(lang, G.SLUG[lang][key]))
        # páginas por país (8-dic, port PC #254): sin hreflang, cada país es una página distinta
        for fn, ptitle, pdesc, pbody, pfaq, pcrumb, pkick, pfinal in PA.pages(lang, B.ADULT, B.CHILD, B.WHATSAPP):
            pg = P.plain_page(c, lang, fn, B.T[other]["how"], ptitle, pdesc, pbody, art={"kick": pkick, "crumb": pcrumb, "more": [x for x in lk_all if x[0] != fn], "faq": pfaq, "final": pfinal})
            pg = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">', "", pg)
            write(d + fn, pg)
            sm.append(url(lang, fn))
        # 21-dic: Airbnb/condominio por zona (EN + ES), solo puntos y horas de la lista del operador; prueba: zonas.py --check
        for fn, zofn, ptitle, pdesc, pbody, pfaq, pcrumb, pkick, pfinal in ZN.pages(lang, hs, tops, h["hotel_pre"], h["pick_page"], B.ADULT, B.CHILD, B.WHATSAPP, DEP_LABELS):
            write(d + fn, P.plain_page(c, lang, fn, zofn, ptitle, pdesc, pbody, art={"kick": pkick, "crumb": pcrumb, "more": [x for x in lk_all if x[0] != fn], "faq": pfaq, "final": pfinal}))
            sm.append(url(lang, fn))
        # políticas (términos, cancelación y reembolso, privacidad, quiénes somos) — requisito de Stripe
        pol = POL.pages(lang, B.BRAND, B.LEGAL, B.EMAIL, B.ADULT, B.CHILD, lambda k: POL.SLUG[lang][k])
        for key, (ptitle, pdesc, pbody) in pol.items():
            if key in ("privacy", "terms", "cancel"):  # diseño oscuro igual que Punta Cana
                write(d + POL.SLUG[lang][key], DK.page(lang, POL.SLUG[lang][key], POL.SLUG[other][key], ptitle, pdesc, pbody, POL.SLUG[lang], B.BRAND, B.LEGAL, B.DOMAIN))
            else:
                write(d + POL.SLUG[lang][key], P.plain_page(c, lang, POL.SLUG[lang][key], POL.SLUG[other][key], ptitle, pdesc, pbody, art=A(key, POL.SLUG[lang][key])))
            sm.append(url(lang, POL.SLUG[lang][key]))
        # gracias: como la de Punta Cana (referencia, "¿Cómo nos encontraste?", botones)
        fo = [("chatgpt", "ChatGPT"), ("google", "Google"), ("instagram", "Instagram"), ("friend", "A friend" if lang == "en" else "Un amigo"), ("other", "Other" if lang == "en" else "Otro")]
        thx = (f'<main id="main" class="thx"><div class="wrap narrow"><h1>{t["thanks_h1"]}</h1><p class="intro big">{t["thanks_p"]}</p>'
               f'<p class="ref" data-ref hidden>{"Booking reference" if lang == "en" else "Referencia de reserva"}: <b class="sel"></b></p>'
               f'<div class="found" data-found><p class="found-q">{"How did you find us?" if lang == "en" else "¿Cómo nos encontraste?"}</p><div class="found-o">'
               + "".join(f'<button type="button" class="btn btn-ghost btn-sm" data-v="{v}">{n}</button>' for v, n in fo)
               + f'</div><p class="found-ok" hidden>{"Thank you! It really helps." if lang == "en" else "¡Gracias! Nos ayuda mucho."}</p></div>'
               f'<div class="final-b"><a class="btn btn-sea btn-lg" href="mailto:{B.EMAIL}">{"Questions? Email us" if lang == "en" else "¿Preguntas? Escríbenos"}</a><a class="btn btn-ghost btn-lg" href="index.html">{t["back"]}</a></div></div></main>')
        pg = P.plain_page(c, lang, t["thanks"], B.T[other]["thanks"], t["thanks_title"], t["thanks_title"], "", noindex=True)
        pg = re.sub(r'<main id="main">.*?</main>', lambda _m: thx, pg, count=1, flags=re.S)
        write(d + t["thanks"], pg)
        sm += [url(lang, t["price"]), url(lang, t["how"])]
    # hoteles que ya no están en la tabla de recogidas de producción: redirigir a la tabla por hotel
    for lang, fn in (("en", "isla-mujeres-catamaran-from-riu-caribe.html"), ("es", "catamaran-isla-mujeres-desde-riu-caribe.html")):
        dest = url(lang, B.H[lang]["pick_page"])
        write(B.T[lang]["dir"] + fn, f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Redirect</title><meta name="robots" content="noindex"><link rel="canonical" href="{dest}"><meta http-equiv="refresh" content="0; url={dest}"></head><body><a href="{dest}">{dest}</a></body></html>\n')
    # 404: como Punta Cana, muestra la portada (base / para que las rutas relativas sirvan en cualquier URL)
    p404 = P.tour_page(c, "en", "index.html", "index.html", B.T["en"]["title"], B.T["en"]["desc"], [c["agency"]])
    write("404.html", p404.replace("<head>", '<head><base href="/"><meta name="robots" content="noindex">', 1))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in sm) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nDisallow: /thanks.html\nDisallow: /es/gracias.html\nSitemap: https://{B.DOMAIN}/sitemap.xml\n")
    write("llms.txt", llms_txt(hs, top))
    write("cfg.js", "/* Configuración Cancún. checkout vacío = reserva en línea aún no abierta (muestra aviso). whatsapp vacío = se ocultan botones de WhatsApp. */\n"
          f"window.EIM_CFG={{checkout:'https://hook.us2.make.com/qyh4p3c6ntp2osc7w387rtb1g2rcedol',lead:'https://hook.us2.make.com/iddf4mz2bibs6wwzd726jhqi6by6jsrf',walog:'',half:'https://hook.us2.make.com/rtqdidsel0iy1s7m22oftfb7hwu8fgmj',whatsapp:'{B.WHATSAPP}',email:'{B.EMAIL}'}};\n"
          + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "contador.js"), encoding="utf-8").read())
    return sm


def huella(raw):
    """25-dic: huella del CONTENIDO de la página (título, descripción y texto de <main>), con prefijo "t:".
    Antes era la huella del HTML entero: un cambio de plantilla (pie, script, versión de un .css) ponía la fecha de hoy
    en las 1.857 URL a la vez. Bing Webmaster (25-dic): 1,9K URL descubiertas, 9 indexadas y las guías "Discovered but
    not crawled" desde el 29-nov; Bing deja de fiarse de <lastmod> cuando todo el sitio "cambia" cada día.
    Ahora <lastmod> solo se mueve cuando cambia lo que lee el visitante."""
    import hashlib
    s = raw.decode("utf-8")
    t = re.search(r"<title>([^<]*)</title>", s)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    m = re.search(r"<main\b.*?</main>", s, re.S)
    body = re.sub(r"<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->", " ", m.group(0) if m else s, flags=re.S)
    body = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)).strip()
    return "t:" + hashlib.sha1("\n".join([t.group(1) if t else "", d.group(1) if d else "", body]).encode("utf-8")).hexdigest()[:14]


def lastmod():
    """19-dic: <lastmod> en el sitemap (Bing lo usa para decidir qué rastrear; Bing indexaba 1 de 391).
    Fecha real de cambio: tools/lastmod.json guarda {url: [huella del contenido, fecha]}; solo si el contenido cambia se
    pone la fecha de hoy (hora RD). Regenerar sin cambios no toca nada (check_regen.py sigue igual). Prueba: check_precio_arriba_19dic.py
    y check_lastmod_contenido_25dic.py. Una huella vieja (HTML entero, sin prefijo "t:") se migra conservando su fecha."""
    import datetime
    fn = os.path.join(ROOT, "tools", "lastmod.json")
    db = json.load(open(fn, encoding="utf-8")) if os.path.exists(fn) else {}
    today = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=4)).strftime("%Y-%m-%d")
    sm = os.path.join(ROOT, "sitemap.xml")
    locs = re.findall(r"<loc>([^<]+)</loc>", open(sm, encoding="utf-8").read())
    out = {}
    for u in locs:
        rel = u.split(B.DOMAIN + "/", 1)[1]
        f = os.path.join(ROOT, rel + "index.html" if (rel == "" or rel.endswith("/")) else rel)
        h = huella(open(f, "rb").read())
        old = db.get(u)
        if old and not old[0].startswith("t:"):
            old = [h, old[1]]  # migración 25-dic: misma fecha, huella nueva
        out[u] = old if old and old[0] == h else [h, today]
    open(fn, "w", encoding="utf-8").write(json.dumps(out, indent=0, ensure_ascii=False) + "\n")
    open(sm, "w", encoding="utf-8").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                          + "".join(f"<url><loc>{u}</loc><lastmod>{out[u][1]}</lastmod></url>\n" for u in locs) + "</urlset>\n")


if __name__ == "__main__":
    sm = build()
    print("páginas", len(sm))
    import i18n  # FR/PT/DE/IT/PL de las páginas que venden (después del inglés)
    i18n.main()
    lastmod()

