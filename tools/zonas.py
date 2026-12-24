#!/usr/bin/env python3
"""21-dic: páginas "Isla Mujeres desde un Airbnb en <zona>" (EN + ES), como PC #341 (Airbnb Los Corales).

Quien se queda en un Airbnb o condominio no tiene lobby de hotel: pregunta "¿dónde me recogen?". La lista del operador
(data/pickups.json → data/hotels-web.json) trae puntos que NO son hoteles (esquinas de la Av. 10 de Playa del Carmen,
plazas, condominios, casetas) y que no tienen página propia (tools/hotel_pages.py EXCLUDE / STREET). Aquí se publican
por zona, con su hora para cada salida.

REGLAS: solo puntos y horas que están en la lista del operador. Nada de distancias a pie, minutos de viaje ni horas calculadas.
Una zona sin punto en los datos no tiene página (Tulum pueblo: no hay). Si el operador quita un punto, la fila desaparece sola;
si una zona se queda sin puntos, --check falla.

Uso:  python3 tools/zonas.py --check   (CI: cada hora de las páginas = data/pickups.json; títulos, sitemap, llms.txt, enlaces)
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape
UPD = {"en": "Updated December 21, 2026", "es": "Actualizado el 21 de diciembre de 2026"}
CORNER = re.compile(r"^av\.? ?10 con (?:calle |av\. )?(.+)$", re.I)

# nombre en la lista del operador -> nombre visible (en, es). Solo puntos que no son hoteles.
POINTS = {
    "Centro Maya (starbucks)": ("Centro Maya mall (Starbucks)", "Plaza Centro Maya (Starbucks)"),
    "Plaza Antigua": ("Plaza Antigua", "Plaza Antigua"),
    "Coco Bongo": ("Coco Bongo Playa del Carmen", "Coco Bongo Playa del Carmen"),
    # "5ta Con 34 Bodeguita" NO se publica: en la lista del operador su hora para el barco de 2:30 PM (1:40 PM) no cuadra con la ruta (12:45 PM); preguntar al operador.
    "The Elements Condominios": ("The Elements condos", "Condominios The Elements"),
    "Gran Coral Residencial": ("Gran Coral residential", "Residencial Gran Coral"),
    "Marea Azul Pluma": ("Marea Azul condos (entrance gate)", "Condominios Marea Azul (caseta de entrada)"),
    "Scotiabank Constituyentes": ("Scotiabank on Av. Constituyentes", "Scotiabank de Av. Constituyentes"),
    "Magic Express": ("Magic Express", "Magic Express"),
    "Fonda Argentina Pdc": ("Fonda Argentina restaurant", "Restaurante Fonda Argentina"),
    "Plaza Playacar": ("Plaza Playacar", "Plaza Playacar"),
    "Condominios Brisas": ("Condominios Brisas", "Condominios Brisas"),
    "Suites Brisas Pluma": ("Suites Brisas (entrance gate)", "Suites Brisas (caseta de entrada)"),
    "Salvia Condominios": ("Salvia condos", "Condominios Salvia"),
    "Villas Las Cupulas Pluma": ("Villas Las Cúpulas (entrance gate)", "Villas Las Cúpulas (caseta de entrada)"),
    "Ocean View Aparment": ("Ocean View apartments", "Apartamentos Ocean View"),
    "Ammaris Beach Club": ("Ammaris Beach Club", "Ammaris Beach Club"),
    "The Beach Residence/mia Bahia Petempich": ("The Beach Residence / Mía Bahía Petempich", "The Beach Residence / Mía Bahía Petempich"),
    "Subway Puerto Aventuras": ("Subway at Puerto Aventuras", "Subway de Puerto Aventuras"),
    "Bahia Principe Glorieta Del Caballito": ("Bahia Principe roundabout (Glorieta del Caballito)", "Glorieta del Caballito (Bahia Principe)"),
}
# hoteles del centro de Cancún (ciudad, no Zona Hotelera) de la lista del operador
DOWNTOWN = ["Ibis Cancun", "Krystal Urban", "City Express Cancun", "Wyndham Garden Cancun (quinta Inn)", "Oasis Smart", "Oasis Urban", "Selina Centro",
            "Four Points By Sheraton", "Hampton Inn By Hilton", "Hotel Xbalanque", "Hotel Adhara Cancun", "Hotel Terra Caribe", "Grand City Hotel"]

# clave, (archivo en, archivo es), (zona en, zona es), zona(s) del operador para los hoteles, puntos no-hotel, ¿esquinas Av. 10?, lista fija de hoteles
ZONES = [
    ("pdc", ("isla-mujeres-catamaran-airbnb-playa-del-carmen.html", "catamaran-isla-mujeres-airbnb-playa-del-carmen.html"), ("Playa del Carmen", "Playa del Carmen"),
     [], ["Centro Maya (starbucks)", "Plaza Antigua", "Coco Bongo", "The Elements Condominios", "Gran Coral Residencial", "Marea Azul Pluma",
          "Scotiabank Constituyentes", "Magic Express", "Fonda Argentina Pdc"], True, None, "z-playa-del-carmen"),
    ("playacar", ("isla-mujeres-catamaran-airbnb-playacar.html", "catamaran-isla-mujeres-airbnb-playacar.html"), ("Playacar", "Playacar"),
     ["Playacar"], ["Plaza Playacar"], False, None, "z-playacar"),
    ("cancun", ("isla-mujeres-catamaran-airbnb-cancun-condo.html", "catamaran-isla-mujeres-airbnb-condominio-cancun.html"), ("Cancún condo", "condominio de Cancún"),
     [], ["Condominios Brisas", "Suites Brisas Pluma", "Salvia Condominios", "Villas Las Cupulas Pluma", "Ocean View Aparment"], False, None, "z-cancun"),
    ("centro", ("isla-mujeres-catamaran-airbnb-downtown-cancun.html", "catamaran-isla-mujeres-airbnb-centro-cancun.html"), ("downtown Cancún", "el centro de Cancún"),
     [], [], False, DOWNTOWN, "z-cancun"),
    ("pm", ("isla-mujeres-catamaran-airbnb-puerto-morelos.html", "catamaran-isla-mujeres-airbnb-puerto-morelos.html"), ("Puerto Morelos", "Puerto Morelos"),
     ["Puerto Morelos"], ["Ammaris Beach Club", "The Beach Residence/mia Bahia Petempich"], False, None, "z-puerto-morelos"),
    ("pa", ("isla-mujeres-catamaran-airbnb-puerto-aventuras-akumal.html", "catamaran-isla-mujeres-airbnb-puerto-aventuras-akumal.html"), ("Puerto Aventuras or Akumal", "Puerto Aventuras o Akumal"),
     ["Riviera Maya (Kantenah)"], ["Subway Puerto Aventuras", "Bahia Principe Glorieta Del Caballito"], False, None, "z-riviera-maya-kantenah"),
]
TITLE = {"en": "{p}: Isla Mujeres, pickup from {t}, ${a}", "es": "{p}: Isla Mujeres, recogida desde {t}, ${a}"}
TITLE_EN_P = {"pdc": "Playa del Carmen Airbnb", "playacar": "Playacar Airbnb", "cancun": "Cancún Airbnb or condo", "centro": "Downtown Cancún Airbnb",
              "pm": "Puerto Morelos Airbnb", "pa": "Puerto Aventuras or Akumal Airbnb"}
NAME = {"en": {"pdc": "Airbnb in Playa del Carmen", "playacar": "Airbnb in Playacar", "cancun": "Airbnb or condo in Cancún", "centro": "Airbnb in downtown Cancún",
               "pm": "Airbnb in Puerto Morelos", "pa": "Airbnb in Puerto Aventuras or Akumal"},
        "es": {"pdc": "Airbnb en Playa del Carmen", "playacar": "Airbnb en Playacar", "cancun": "Airbnb o condominio en Cancún", "centro": "Airbnb en el centro de Cancún",
               "pm": "Airbnb en Puerto Morelos", "pa": "Airbnb en Puerto Aventuras o Akumal"}}
HUB_H = {"en": "Staying in an Airbnb or condo? Pickup points by area", "es": "¿Te quedas en un Airbnb o condominio? Puntos de recogida por zona"}


def mins(x):
    hh, mm = x.split()[0].split(":")
    return int(hh) % 12 * 60 + int(mm) + (720 if x.endswith("PM") else 0)


def corner_label(x, lang):
    """'Calle 8 (banorte)' -> 'Calle 8 (Banorte)'; 'Juarez' -> 'Av. Juárez'; '48' -> 'Calle 48'."""
    x = x.strip()
    m = re.match(r"^(\d+)( bis| norte)?( \(.+\))?$", x, re.I)
    if m:
        return "Calle " + m.group(1) + (m.group(2) or "").title() + (m.group(3) or "").title()
    return {"juarez": "Av. Juárez", "colosio": "Av. Colosio", "ctm": "Av. CTM"}.get(x.lower(), x.title())


def all_tops():
    """nombre del operador (minúsculas) -> nombre visible, de los hoteles con página propia."""
    import build as B
    import hotel_pages as HP
    return {a.lower(): d for a, d in list(B.TOP) + HP.new_pages(B.TOP)}


def data(hs, tops=None):
    """Filas por zona a partir de hotels-web.json: [(etiqueta_en, etiqueta_es, horas[5], nombre del operador o None)].
    Hoteles: solo los que tienen página propia (nombre identificable)."""
    tops = all_tops() if tops is None else tops
    by = {n: (z, tm) for n, z, tm in hs}
    out = {}
    for key, fns, zn, hz, pts, corners, fixed, anchor in ZONES:
        street, points, hotels = [], [], []
        if corners:
            groups = {}
            for n, z, tm in hs:
                m = CORNER.match(n) if z == "Playa del Carmen" else None
                if m and tm and tm[0]:
                    groups.setdefault(tuple(tm), []).append(m.group(1))
            for tm, xs in sorted(groups.items(), key=lambda kv: mins(kv[0][0])):
                lab = ", ".join(corner_label(x, "en") for x in xs)
                street.append((lab, lab, list(tm), None))
        for n in pts:
            if n in by and by[n][1] and by[n][1][0]:
                points.append((POINTS[n][0], POINTS[n][1], by[n][1], None))
        names = fixed if fixed is not None else [n for n, z, tm in hs if z in hz and n not in POINTS and not CORNER.match(n)]
        for n in names:
            if n in by and by[n][1] and by[n][1][0] and n.lower() in tops:
                hotels.append((tops[n.lower()], tops[n.lower()], by[n][1], n))
        out[key] = (street, points, hotels)
    return out


def tbl(rows, lang, deps, first, link=None):
    heads = "".join(f'<th scope="col">{d.split(" · ")[0]}</th>' for d in deps)
    body = ""
    for en, es, tm, api in rows:
        lab = e(en if lang == "en" else es)
        if api and link:
            lab = link(api, lab)
        body += f'<tr><th scope="row">{lab}</th>' + "".join(f'<td class="tm">{x or "—"}</td>' for x in tm) + "</tr>"
    return f'<div class="tbl"><table><thead><tr><th scope="col">{first}</th>{heads}</tr></thead><tbody>{body}</tbody></table></div>'


def first_time(d):
    ts = [r[2][0] for part in d for r in part if r[2] and r[2][0]]
    return min(ts, key=mins) if ts else None


def title(lang, key, zn, t, adult):
    return TITLE[lang].format(p=TITLE_EN_P[key] if lang == "en" else NAME["es"][key], t=t, a=adult)


def pages(lang, hs, tops, hotel_pre, pick_page, adult, child, whatsapp, deps):
    """[(archivo, archivo otro idioma, title, desc, body, faq, crumb, kick, final)] — una por zona con puntos en los datos."""
    i = 0 if lang == "en" else 1
    D = data(hs)
    import build as B

    def link(api, lab):
        disp = tops.get(api.lower())
        return f'<a href="{hotel_pre}{B.slug(disp)}.html">{e(disp)}</a>' if disp else lab
    out = []
    for key, fns, zn, hz, pts, corners, fixed, anchor in ZONES:
        street, points, hotels = D[key]
        t = first_time(D[key])
        if not t:
            continue
        z = zn[i]
        others = "".join(f'<li><a href="{f[i]}">{NAME[lang][k]}</a></li>' for k, f, *_ in ZONES if k != key and first_time(D[k]))
        if lang == "en":
            ttl = title(lang, key, zn, t, adult)
            desc = f"Staying in an Airbnb or condo in {z if key != 'cancun' else 'Cancún'}? Pickup points for the Isla Mujeres catamaran with the time for each departure. ${adult} per adult, dock fee included, free cancellation 24 h."
            where = {"pdc": "an Airbnb or condo in Playa del Carmen", "playacar": "an Airbnb or condo in Playacar", "cancun": "a condo or apartment in Cancún",
                     "centro": "an Airbnb in downtown Cancún", "pm": "an Airbnb or condo in Puerto Morelos", "pa": "an Airbnb, condo or villa in Puerto Aventuras or Akumal"}[key]
            body = (f"<h1>Isla Mujeres catamaran from {where}: where and when we pick you up</h1><p class=\"hint\">{UPD['en']}</p>"
                    f"<p class=\"lead-d\">Yes, you can take the Isla Mujeres catamaran if you are staying in {where}. You do not need a hotel: we pick you up at the closest pickup point on the route. For the 8:30 AM boat the first pickup in this area is at <b>{t}</b>. The price is the same as from a hotel: <b>${adult} per adult</b> and ${child} per child 5–11, with round-trip transport, open bar, box lunch, snorkel gear and the dock fee included.</p>"
                    "<h2>How pickup works without a hotel</h2><ol><li>In the booking form, type your Airbnb address or tap “Use my location”.</li>"
                    "<li>If there is a pickup point within 1 km, the form shows you the point and the pickup time for your departure before you pay.</li>"
                    "<li>If there is none that close, you can still book: we confirm your pickup point and time by email before the tour. You can also ask us on WhatsApp first.</li></ol>")
            if street:
                body += ("<h2>Pickup on 10th Avenue (Av. 10), by cross street</h2><p>In downtown Playa del Carmen the van stops along 10th Avenue. Wait at the corner of Av. 10 and the cross street closest to you.</p>"
                         + tbl(street, lang, deps, "Av. 10 and…"))
            if points:
                body += (f"<h2>{'Condo and apartment pickup points' if key == 'cancun' else 'Other pickup points that are not hotels'}</h2>" + tbl(points, lang, deps, "Pickup point"))
            if hotels:
                hh = "Downtown Cancún hotels that are pickup points" if key == "centro" else f"Hotels in {z} that are pickup points"
                body += (f"<h2>{hh}</h2><p>If one of these is close to your place, you can meet the van at its lobby.</p>" + tbl(hotels, lang, deps, "Hotel", link))
            body += (f'<p>The full list, with every hotel and all five departures, is on <a href="{pick_page}#{anchor}">pickup time by hotel</a>.</p>'
                     f"<h2>Price from an Airbnb</h2><div class=\"tbl kv\"><table><tr><td>Adult (12 and older)</td><td><b>${adult}</b></td></tr><tr><td>Kids 5 to 11</td><td><b>${child}</b></td></tr><tr><td>Kids 0 to 4</td><td><b>Free</b></td></tr></table></div>"
                     "<p>Included: round-trip transport from your pickup point, catamaran with open bar, box lunch, 25-minute snorkel stop with gear, 2.5 hours free on Isla Mujeres and the dock fee. Not included: IXI beach club entry ($5, optional), photos and tips. You pay once online by card; there is nothing to pay at pickup.</p>"
                     f"<h2>Other areas</h2><ul class=\"art-links\">{others}</ul>")
            faq = [(f"Do you pick up at Airbnbs in {z if key != 'cancun' else 'Cancún'}?", f"We pick you up at the closest pickup point on the route, not at the door of every Airbnb. Type your address in the booking form and it shows the point and time if one is within 1 km; otherwise we confirm the point and time by email before the tour. For the 8:30 AM boat the first pickup in this area is at {t}."),
                   ("Is the price different from an Airbnb?", f"No. It is ${adult} per adult and ${child} per child 5–11 (0–4 free), the same as from a hotel, with round-trip transport and the dock fee included."),
                   ("Can I book for tomorrow?", "Yes. You can book online tonight for tomorrow, up to 2 hours before your departure. Your ticket with the pickup point and time arrives by email as soon as you pay."),
                   ("What if I do not know which point is closest?", "Send us your address or a location pin on WhatsApp and we tell you the point and the time.")]
            wa = f"https://wa.me/{whatsapp}?text=" + f"Hi, I am staying in an Airbnb in {z if key != 'cancun' else 'Cancún'} and want the Isla Mujeres catamaran. Where do you pick me up?".replace(" ", "%20").replace(",", "%2C").replace("?", "%3F")
            final = ("Staying in an Airbnb?", "You see your pickup point, time and total before paying. Free cancellation up to 24 h before.", f"Book Isla Mujeres · ${adult}", wa, "Message us on WhatsApp")
            out.append((fns[0], fns[1], ttl, desc, body, faq, NAME["en"][key], "Isla Mujeres · Airbnb pickup", final))
        else:
            ttl = title(lang, key, zn, t, adult)
            zq = "Cancún" if key == "cancun" else z
            desc = f"¿Te quedas en un Airbnb o condominio en {zq}? Puntos de recogida del catamarán a Isla Mujeres con la hora de cada salida. ${adult} por adulto, muelle incluido, cancelación gratis 24 h."
            where = {"pdc": "un Airbnb o condominio en Playa del Carmen", "playacar": "un Airbnb o condominio en Playacar", "cancun": "un condominio o apartamento en Cancún",
                     "centro": "un Airbnb en el centro de Cancún", "pm": "un Airbnb o condominio en Puerto Morelos", "pa": "un Airbnb, condominio o villa en Puerto Aventuras o Akumal"}[key]
            body = (f"<h1>Catamarán a Isla Mujeres desde {where}: dónde y a qué hora te recogemos</h1><p class=\"hint\">{UPD['es']}</p>"
                    f"<p class=\"lead-d\">Sí, puedes ir en el catamarán a Isla Mujeres si te quedas en {where}. No hace falta estar en un hotel: te recogemos en el punto de recogida más cercano de la ruta. Para el barco de las 8:30 AM, la primera recogida de esta zona es a las <b>{t}</b>. El precio es el mismo que desde un hotel: <b>${adult} por adulto</b> y ${child} por niño de 5 a 11, con transporte de ida y vuelta, barra libre, box lunch, equipo de snorkel e impuesto de muelle incluidos.</p>"
                    "<h2>Cómo es la recogida sin hotel</h2><ol><li>En el formulario de reserva escribes la dirección de tu Airbnb o tocas «Usar mi ubicación».</li>"
                    "<li>Si hay un punto de recogida a menos de 1 km, el formulario te muestra el punto y la hora de recogida de tu salida antes de pagar.</li>"
                    "<li>Si no hay uno tan cerca, igual puedes reservar: te confirmamos el punto y la hora por correo antes del tour. También puedes preguntarnos antes por WhatsApp.</li></ol>")
            if street:
                body += ("<h2>Recogida en la Avenida 10, por calle</h2><p>En el centro de Playa del Carmen la van para a lo largo de la Avenida 10. Espera en la esquina de la Av. 10 con la calle que te quede más cerca.</p>"
                         + tbl(street, lang, deps, "Av. 10 con…"))
            if points:
                body += (f"<h2>{'Puntos de recogida en condominios y apartamentos' if key == 'cancun' else 'Otros puntos de recogida que no son hoteles'}</h2>" + tbl(points, lang, deps, "Punto de recogida"))
            if hotels:
                hh = "Hoteles del centro de Cancún que son punto de recogida" if key == "centro" else f"Hoteles de {z} que son punto de recogida"
                body += (f"<h2>{hh}</h2><p>Si alguno te queda cerca, puedes esperar la van en su lobby.</p>" + tbl(hotels, lang, deps, "Hotel", link))
            body += (f'<p>La lista completa, con todos los hoteles y las cinco salidas, está en <a href="{pick_page}#{anchor}">hora de recogida por hotel</a>.</p>'
                     f"<h2>Precio desde un Airbnb</h2><div class=\"tbl kv\"><table><tr><td>Adulto (12 años o más)</td><td><b>${adult}</b></td></tr><tr><td>Niños de 5 a 11 años</td><td><b>${child}</b></td></tr><tr><td>Niños de 0 a 4 años</td><td><b>Gratis</b></td></tr></table></div>"
                     "<p>Incluye: transporte de ida y vuelta desde tu punto de recogida, catamarán con barra libre, box lunch, 25 minutos de snorkel con equipo, 2.5 horas libres en Isla Mujeres e impuesto de muelle. No incluye: entrada al club de playa IXI ($5, opcional), fotos ni propinas. Pagas una sola vez en línea con tarjeta; no pagas nada al subir.</p>"
                     f"<h2>Otras zonas</h2><ul class=\"art-links\">{others}</ul>")
            faq = [(f"¿Recogen en Airbnbs de {zq}?", f"Te recogemos en el punto de recogida más cercano de la ruta, no en la puerta de cada Airbnb. Escribe tu dirección en el formulario de reserva y te muestra el punto y la hora si hay uno a menos de 1 km; si no, te confirmamos el punto y la hora por correo antes del tour. Para el barco de las 8:30 AM, la primera recogida de esta zona es a las {t}."),
                   ("¿El precio cambia si estoy en un Airbnb?", f"No. Son ${adult} por adulto y ${child} por niño de 5 a 11 (0 a 4 gratis), igual que desde un hotel, con transporte de ida y vuelta e impuesto de muelle incluidos."),
                   ("¿Puedo reservar para mañana?", "Sí. Puedes reservar en línea esta noche para mañana, hasta 2 horas antes de tu salida. El ticket con el punto y la hora de recogida llega por correo al pagar."),
                   ("¿Y si no sé cuál punto me queda más cerca?", "Mándanos tu dirección o tu ubicación por WhatsApp y te decimos el punto y la hora.")]
            wa = f"https://wa.me/{whatsapp}?text=" + f"Hola, me quedo en un Airbnb en {zq} y quiero el catamarán a Isla Mujeres. ¿Dónde me recogen?".replace(" ", "%20").replace(",", "%2C").replace("?", "%3F").replace("¿", "%C2%BF")
            final = ("¿Te quedas en un Airbnb?", "Ves tu punto de recogida, la hora y el total antes de pagar. Cancelación gratis hasta 24 h antes.", f"Reservar Isla Mujeres · ${adult}", wa, "Escríbenos por WhatsApp")
            out.append((fns[1], fns[0], ttl, desc, body, faq, NAME["es"][key], "Isla Mujeres · recogida en Airbnb", final))
    return out


def hub(lang, hs):
    i = 0 if lang == "en" else 1
    D = data(hs)
    return f'<h2 id="airbnb">{HUB_H[lang]}</h2><ul class="art-links">' + "".join(f'<li><a href="{f[i]}">{NAME[lang][k]}</a></li>' for k, f, *_ in ZONES if first_time(D[k])) + "</ul>"


def check():
    src = {}  # nombre del operador -> horas de las 5 salidas, directo de pickups.json (no de hotels-web.json)
    for r in json.load(open(os.path.join(ROOT, "data", "pickups.json"), encoding="utf-8")):
        tm = r.get("times", {})
        src.setdefault(re.sub(r"\s+", " ", r["name"]).strip().lower(), [tm.get(k) for k in ("08:30", "10:00", "11:30", "13:00", "14:30")])

    def ampm(t):
        if not t:
            return "—"
        h, m = map(int, t.split(":"))
        return f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}"
    valid = {tuple(ampm(x) for x in v) for v in src.values()}
    hs = json.load(open(os.path.join(ROOT, "data", "hotels-web.json"), encoding="utf-8"))
    D = data(hs)
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
    bad, n, rows_n = [], 0, 0
    for key, fns, zn, *_ in ZONES:
        t = first_time(D[key])
        if not t:
            bad.append(f"zona {key}: sin puntos en los datos del operador (quitarla de ZONES o revisar pickups.json)"); continue
        # cada fila sale de pickups.json
        for part in D[key]:
            for en, es, tm, api in part:
                rows_n += 1
                if tuple(x or "—" for x in tm) not in valid:
                    bad.append(f"{key}: horas de {en!r} no están en pickups.json")
                if api and src.get(api.lower()) and tuple(ampm(x) for x in src[api.lower()]) != tuple(x or "—" for x in tm):
                    bad.append(f"{key}: horas de {api} ≠ pickups.json")
        for d, fn, lang in (("", fns[0], "en"), ("es/", fns[1], "es")):
            f = os.path.join(ROOT, d + fn)
            if not os.path.exists(f):
                bad.append(f"{d}{fn}: falta la página"); continue
            page = open(f, encoding="utf-8").read()
            n += 1
            tt = html.unescape(re.search(r"<title>([^<]*)</title>", page).group(1))
            if t not in tt or "$99" not in tt or "Airbnb" not in tt:
                bad.append(f"{d}{fn}: título sin Airbnb + hora ({t}) + $99: {tt!r}")
            if len(tt) > 78:
                bad.append(f"{d}{fn}: título de {len(tt)} caracteres")
            for w in ("noindex", 'alt=""'):
                if w in page:
                    bad.append(f"{d}{fn}: {w}")
            if '"FAQPage"' not in page:
                bad.append(f"{d}{fn}: falta FAQPage")
            if re.search(r"\b\d+ ?(min|minutos|minutes|metros|meters)\b(?! snorkel| de snorkel|-minute)", re.sub(r"25[- ](minute|minutos)", "", re.search(r"<main.*?</main>", page, re.S).group(0))):
                bad.append(f"{d}{fn}: distancia o minutos (no están en los datos del operador)")
            for bw in ("se llena", "fill up", "sell out", "plazas limitadas", "limited spots", "descuento", "discount"):
                if bw in page.lower():
                    bad.append(f"{d}{fn}: '{bw}'")
            # todas las horas de las tablas del artículo son filas completas de pickups.json
            for row in re.findall(r"<tr><th scope=\"row\">.*?</tr>", re.search(r"<main.*?</main>", page, re.S).group(0), re.S):
                tds = tuple(re.findall(r'<td class="tm">([^<]*)</td>', row))
                if tds and tds not in valid:
                    bad.append(f"{d}{fn}: fila con horas que no están en pickups.json: {tds}")
            if f"https://excursionscancun.net/{d}{fn}<" not in sm:
                bad.append(f"{d}{fn}: fuera del sitemap")
            if f"/{d}{fn})" not in llms:
                bad.append(f"{d}{fn}: falta en llms.txt")
        import build as B
        for d, lang, i in (("", "en", 0), ("es/", "es", 1)):
            pk = open(os.path.join(ROOT, d + B.H[lang]["pick_page"]), encoding="utf-8").read()
            if f'href="{fns[i]}"' not in pk:
                bad.append(f"{d}página de recogida no enlaza a {fns[i]}")
    if bad:
        print(f"FALLA ({len(bad)}):", *bad[:40], sep="\n  ")
        sys.exit(1)
    print(f"OK zonas Airbnb: {len(ZONES)} zonas × 2 idiomas = {n} páginas, {rows_n} filas con horas de data/pickups.json; sin distancias; sitemap, llms.txt y recogida enlazan a todas")


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    if "--check" in sys.argv:
        check()
    else:
        hs = json.load(open(os.path.join(ROOT, "data", "hotels-web.json"), encoding="utf-8"))
        for k, (a, b, c) in data(hs).items():
            print(k, first_time((a, b, c)), len(a), len(b), len(c))
            for r in a + b:
                print("   ", r[0], r[2])
