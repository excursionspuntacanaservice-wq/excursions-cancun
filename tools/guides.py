"""Guías SEO/AEO de Cancún (EN/ES), como las de Punta Cana: respuesta primero, datos propios, solo hechos confirmados.
- con niños (precio por edad y ejemplos de total)
- qué salida elegir (5 salidas, muelle y rango de recogida por zona, datos del operador)
- dónde reservar (qué revisar antes de pagar)
- catamarán o ferry (qué incluye cada uno, sin precios de terceros)
- mal tiempo (Capitanía cierra el puerto → otra fecha o reembolso; política de 24 h)
- para mañana (PR #11 hecho a mano el 2-dic, pasado a tools el 2-dic para que no se pierda al regenerar)
- en pareja y reservar sin riesgo (PR #15 hecho a mano el 2-dic, pasado a tools el 3-dic: extra_pages)
"""
import re

UPD = {"en": "Updated November 28, 2026", "es": "Actualizado el 28 de noviembre de 2026"}
UPD_T = {"en": "Updated December 2, 2026", "es": "Actualizado el 2 de diciembre de 2026"}  # guía para mañana (PR #11)
UPD_W = {"en": "Updated December 10, 2026", "es": "Actualizado el 10 de diciembre de 2026"}  # guía mal tiempo (PR #9, pasada a tools 1-dic)
SLUG = {
    "en": {"kids": "isla-mujeres-catamaran-with-kids.html", "deps": "isla-mujeres-catamaran-departure-times.html",
           "where": "where-to-book-isla-mujeres-catamaran.html", "ferry": "isla-mujeres-catamaran-or-ferry.html",
           "weather": "isla-mujeres-catamaran-bad-weather.html", "tomorrow": "isla-mujeres-catamaran-tomorrow.html",
           "couples": "isla-mujeres-catamaran-for-couples.html", "safe": "book-cancun-tours-safely.html",
           "springbreak": "cancun-spring-break-catamaran-groups.html", "holidays": "isla-mujeres-catamaran-christmas-new-year.html", "dates": "isla-mujeres-catamaran-dates.html", "today": "isla-mujeres-catamaran-today.html"},
    "es": {"kids": "catamaran-isla-mujeres-con-ninos.html", "deps": "horarios-catamaran-isla-mujeres.html",
           "where": "donde-reservar-catamaran-isla-mujeres.html", "ferry": "catamaran-o-ferry-isla-mujeres.html",
           "weather": "catamaran-isla-mujeres-mal-tiempo.html", "tomorrow": "catamaran-isla-mujeres-manana.html",
           "couples": "catamaran-isla-mujeres-en-pareja.html", "safe": "reservar-tour-cancun-seguro.html",
           "springbreak": "spring-break-cancun-catamaran-grupos.html", "holidays": "catamaran-isla-mujeres-navidad-ano-nuevo.html", "dates": "fechas-catamaran-isla-mujeres.html", "today": "catamaran-isla-mujeres-hoy.html"},
}
NAME = {
    "en": {"kids": "Isla Mujeres catamaran with kids: price by age", "deps": "Departure times and which one to choose",
           "where": "Where to book the Isla Mujeres catamaran", "ferry": "Catamaran tour or ferry to Isla Mujeres?",
           "weather": "Isla Mujeres catamaran and bad weather: what happens", "tomorrow": "Isla Mujeres catamaran tomorrow: book tonight",
           "couples": "Isla Mujeres catamaran for couples", "safe": "How to book a Cancún tour safely online",
           "springbreak": "Spring break in Cancún: Isla Mujeres catamaran for groups",
           "holidays": "Isla Mujeres catamaran at Christmas and New Year 2026",
           "dates": "Isla Mujeres catamaran: every date it sails until Feb 28, 2027",
           "today": "Isla Mujeres catamaran today: until what time you can book"},
    "es": {"kids": "Catamarán a Isla Mujeres con niños: precio por edad", "deps": "Horarios de salida y cuál elegir",
           "where": "Dónde reservar el catamarán a Isla Mujeres", "ferry": "¿Tour en catamarán o ferry a Isla Mujeres?",
           "weather": "Catamarán a Isla Mujeres con mal tiempo: qué pasa", "tomorrow": "Catamarán a Isla Mujeres mañana: reserva hoy",
           "couples": "Catamarán a Isla Mujeres en pareja", "safe": "Cómo reservar un tour en Cancún sin riesgo",
           "springbreak": "Spring break en Cancún: catamarán a Isla Mujeres para grupos",
           "holidays": "Catamarán a Isla Mujeres en Navidad y Año Nuevo 2026",
           "dates": "Catamarán a Isla Mujeres: todas las fechas de salida hasta el 28 feb 2027",
           "today": "Catamarán a Isla Mujeres hoy: hasta qué hora puedes reservar"},
}

# llms.txt: nombre más largo para la guía de mañana
LLMS_NAME = {"en": {"tomorrow": "Isla Mujeres catamaran tomorrow: book tonight, pickup by area"},
             "es": {"tomorrow": "Catamarán a Isla Mujeres mañana: reserva hoy, recogida por zona"}}
# orden de guías en listas (portada, hoteles, llms.txt)
KEYS = ("deps", "kids", "where", "ferry", "weather", "tomorrow", "couples", "safe")
EXTRA_KEYS = ("today", "holidays", "dates", "couples", "safe", "springbreak")  # holidays: 24-dic, fechas exactas (ChatGPT prefiere calendario con fecha)
  # springbreak: Carlos 9-dic (grupos spring break)  # guías de PR #15 (orden de llms.txt y de "Más guías" igual que lo publicado)
UPD_C = {"en": "Updated December 2, 2026", "es": "Actualizado el 2 de diciembre de 2026"}
TOM_ZONES = {"en": ("Cancún Hotel Zone", "Playa Mujeres", "Playa del Carmen"), "es": ("Zona Hotelera de Cancún", "Playa Mujeres", "Playa del Carmen")}
WA_NUM = "13072426393"


def tomorrow_extra(lang, adult, dep_labels, zone_dep_ranges):
    """Botón y bloque final propios de la guía de mañana + preguntas con la hora real de la Zona Hotelera."""
    dep_short = [d.split(" · ")[0] for d in dep_labels]
    hz = dict(zone_dep_ranges).get(TOM_ZONES[lang][0])
    if lang == "en":
        hz_a = ", ".join(f"{t} for {'the ' if i == 0 else ''}{d}{' departure' if i == 0 else ''}" for i, (d, t) in enumerate(zip(dep_short, hz))) if hz else ""
        hz_a = re.sub(r", ([^,]*)$", r" and \1", hz_a)
        faq = [("Can I book the Isla Mujeres catamaran for tomorrow?", f"Yes. Book online tonight, choose \"Tomorrow\" and your departure ({', '.join(dep_short[:-1])} or {dep_short[-1]}). The ticket arrives by email as soon as you pay."),
               ("What time is pickup from the Cancún Hotel Zone tomorrow?", f"About {hz_a}. Your exact time shows when you type your hotel."),
               ("How much is it?", f"${adult} per adult and $69 per child 5 to 11; children 0 to 4 free. Hotel pickup, open bar, box lunch, snorkel gear and the dock fee are included."),
               ("Can I book for today?", f"Message us on WhatsApp at +1 307 242 6393 and we check with the operator before you pay.")]
        final = ("Going tomorrow?", "You see your pickup time and the total before paying.", f"Book for tomorrow · ${adult}",
                 f"https://wa.me/{WA_NUM}?text=Hi%21%20We%20want%20the%20Isla%20Mujeres%20catamaran%20for%20tomorrow.%20Our%20hotel%20is%20", "Ask on WhatsApp")
    else:
        hz_a = ", ".join(f"{t} para la{' salida de' if i == 0 else ' de'} {d}" for i, (d, t) in enumerate(zip(dep_short, hz))) if hz else ""
        hz_a = re.sub(r", ([^,]*)$", r" y \1", hz_a)
        faq = [("¿Puedo reservar el catamarán a Isla Mujeres para mañana?", f"Sí. Reserva hoy en línea, elige \"Mañana\" y tu salida ({', '.join(dep_short[:-1])} o {dep_short[-1]}). El ticket llega por correo al pagar."),
               ("¿A qué hora recogen en la Zona Hotelera de Cancún mañana?", f"Cerca de las {hz_a}. Tu hora exacta aparece al escribir tu hotel."),
               ("¿Cuánto cuesta?", f"${adult} por adulto y $69 por niño de 5 a 11; de 0 a 4 gratis. Incluye recogida en tu hotel, barra libre, box lunch, equipo de snorkel y cargo de muelle."),
               ("¿Puedo reservar para hoy?", "Escríbenos por WhatsApp al +1 307 242 6393 y lo consultamos con el operador antes de que pagues.")]
        final = ("¿Vas mañana?", "Ves tu hora de recogida y el total antes de pagar.", f"Reservar para mañana · ${adult}",
                 f"https://wa.me/{WA_NUM}?text=%C2%A1Hola%21%20Queremos%20el%20catamar%C3%A1n%20a%20Isla%20Mujeres%20para%20ma%C3%B1ana.%20Nuestro%20hotel%20es%20", "Pregunta por WhatsApp")
    return faq, final


def _t(rows, head):
    h = "".join(f'<th scope="col">{x}</th>' for x in head)
    b = "".join("<tr>" + "".join((f'<th scope="row">{c}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tbl kv"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def _ul(xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


def fam_total(lang, adult, child):
    """7-dic (portado de PC #215, precio por familia en la página de precio): total por grupo también en la página de
    precio, no solo en la guía con niños. Mismas frases que la guía con niños (ya traducidas en tools/i18n)."""
    fam = [(2, 0), (2, 1), (2, 2), (2, 3), (1, 1)]
    tot = lambda a, c: a * adult + c * child
    if lang == "en":
        rows = [[(f"{a} adult{'s' if a > 1 else ''}" + (f" + {c} kid{'s' if c > 1 else ''} (5–11)" if c else "")), f"<b>${tot(a, c)}</b>"] for a, c in fam]
        return f'<h2 id="total">What a family pays in total</h2>{_t(rows, ["Group", "Total"])}<p>Kids under 5 are added for free and do not change the total. Prices are in US dollars, paid once online. Nothing to pay at pickup.</p>'
    rows = [[(f"{a} adulto{'s' if a > 1 else ''}" + (f" + {c} niño{'s' if c > 1 else ''} (5 a 11)" if c else "")), f"<b>${tot(a, c)}</b>"] for a, c in fam]
    return f'<h2 id="total">Cuánto paga una familia en total</h2>{_t(rows, ["Grupo", "Total"])}<p>Los menores de 5 se agregan gratis y no cambian el total. Precios en dólares, un solo pago en línea. Nada que pagar en la recogida.</p>'


def pages(lang, brand, adult, child, dep_labels, zone_dep_ranges, links):
    """zone_dep_ranges: [(zona, [rango por salida x5])]; links: dict con pick, day, price, cancel, about, home."""
    up = f'<p class="hint">{UPD[lang]}</p>'
    fam = [(2, 0), (2, 1), (2, 2), (2, 3), (1, 1)]
    tot = lambda a, c: a * adult + c * child
    dep_short = [d.split(" · ")[0] for d in dep_labels]
    docks = [d.split(" · ")[1] for d in dep_labels]
    zone_tbl_rows = [[z] + rs for z, rs in zone_dep_ranges]
    pdc = dict(zone_dep_ranges).get("Playa del Carmen")
    pdc_q = {"en": "", "es": ""}
    if pdc:  # respuesta exacta para "isla mujeres catamaran from playa del carmen" (rangos reales del operador)
        pdc_q["en"] = (f"<h2>Can I take the Isla Mujeres catamaran from Playa del Carmen?</h2>"
                       f"<p>Yes. Hotel pickup in Playa del Carmen is included in the same ${adult} price per adult.</p>"
                       f"<p>For the {dep_short[0]} departure the van picks you up between {pdc[0]}; for the {dep_short[-1]} departure, between {pdc[-1]}.</p>"
                       f"<p>Type your hotel in the booking form to see your exact pickup time before paying.</p>")
        pdc_q["es"] = (f"<h2>¿Puedo hacer el catamarán a Isla Mujeres desde Playa del Carmen?</h2>"
                       f"<p>Sí. La recogida en tu hotel de Playa del Carmen está incluida en el mismo precio de ${adult} por adulto.</p>"
                       f"<p>Para la salida de {dep_short[0]} la van pasa entre {pdc[0]}; para la de {dep_short[-1]}, entre {pdc[-1]}.</p>"
                       f"<p>Escribe tu hotel en el formulario para ver tu hora exacta de recogida antes de pagar.</p>")
    weather = {
        "en": f"""<p class="hint">{UPD_W['en']}</p><p class="lead-d"><b>Whether the catamaran sails is decided by the port authority (Capitanía de Puerto).</b> If the port closes for weather, you choose a <b>new date or a full refund</b> to your card. Before that, you can cancel free or change your date or departure up to 24 hours before. The tour is ${adult} per adult with hotel pickup.</p>
<h2>Does the boat go if it is raining?</h2><p>Rain by itself does not cancel the tour. The port closes for <b>strong wind and high waves</b> (for example a cold front), and when it closes neither the catamaran nor the Isla Mujeres ferries sail. If the port is open, your departure sails, rain or shine.</p>
<h2>What happens in each case</h2>{_t([["The port closes for weather", "New date or 100% refund, your choice"], ["You cancel 24 h or more before", "100% refund to the same card"], ["You change date or departure 24 h or more before", "Free, subject to availability"], ["Less than 24 h before, or no-show", "No refund"]], ["", "What you get"])}
<h2>How to plan around the weather</h2>{_ul(["<b>Book Isla Mujeres early in your stay.</b> If the port closes, you still have days left for a new date.", "<b>Check the forecast 2 days before.</b> Cancelling or moving the date is free until 24 hours before your departure.", f"<b>Pick the departure that fits:</b> there are 5 a day ({', '.join(dep_short)}) and every one gives 2.5 hours on the island.", "<b>Refunds go back through Stripe</b> to the same card or wallet; banks usually show them in 5 to 10 business days."])}
<p>To cancel or change, email info@excursionscancun.net with your booking reference. The 24 hours count from when we receive your written request. Full <a href="{links['cancel']}">cancellation policy</a>.</p>""",
        "es": f"""<p class="hint">{UPD_W['es']}</p><p class="lead-d"><b>Si el catamarán sale o no lo decide Capitanía de Puerto.</b> Si cierra el puerto por clima, eliges <b>otra fecha o el reembolso completo</b> a tu tarjeta. Antes de eso, puedes cancelar gratis o cambiar fecha o salida hasta 24 horas antes. El tour cuesta ${adult} por adulto con recogida en tu hotel.</p>
<h2>¿Sale el barco si está lloviendo?</h2><p>La lluvia sola no cancela el tour. Capitanía cierra el puerto por <b>viento fuerte y oleaje</b> (por ejemplo, un norte), y cuando lo cierra no salen ni el catamarán ni los ferris a Isla Mujeres. Si el puerto está abierto, tu salida sale, llueva o no.</p>
<h2>Qué pasa en cada caso</h2>{_t([["Capitanía cierra el puerto por clima", "Otra fecha o reembolso del 100 %, tú eliges"], ["Cancelas con 24 h o más", "Reembolso del 100 % a la misma tarjeta"], ["Cambias fecha o salida con 24 h o más", "Gratis, según disponibilidad"], ["Menos de 24 h antes, o no te presentas", "Sin reembolso"]], ["", "Lo que recibes"])}
<h2>Cómo planear según el clima</h2>{_ul(["<b>Reserva Isla Mujeres al inicio de tu viaje.</b> Si cierran el puerto, todavía te quedan días para otra fecha.", "<b>Mira el pronóstico 2 días antes.</b> Cancelar o mover la fecha es gratis hasta 24 horas antes de tu salida.", f"<b>Elige la salida que te convenga:</b> hay 5 al día ({', '.join(dep_short)}) y todas dan 2.5 horas en la isla.", "<b>El reembolso vuelve por Stripe</b> a la misma tarjeta o billetera; el banco suele mostrarlo en 5 a 10 días hábiles."])}
<p>Para cancelar o cambiar, escribe a info@excursionscancun.net con tu número de reserva. Las 24 horas cuentan desde que recibimos tu solicitud por escrito. <a href="{links['cancel']}">Política de cancelación</a> completa.</p>""",
    }[lang]
    tz = [r for r in zone_tbl_rows if r[0] in TOM_ZONES[lang]]
    tomorrow = {
        "en": f"""<p class="hint">{UPD_T['en']}</p><p class="lead-d"><b>Yes, you can still book the Isla Mujeres catamaran for tomorrow.</b> Choose "Tomorrow" and your departure, type your hotel to see your pickup time, and pay online. Your ticket arrives by email as soon as you pay. ${adult} per adult and ${child} per child 5–11 (0–4 free), with hotel pickup, open bar, box lunch, snorkel gear and the dock fee included.</p><h2>Tomorrow's departures and pickup by area</h2><p>Ranges are the earliest and latest hotel pickup in each area (operator data, November 2026). Your exact time shows when you type your hotel in the booking form. Be in the lobby 10 minutes before.</p>{_t(tz, ["Area"] + dep_short)}<p>Every hotel and its time: <a href="{links['pick']}">pickup by hotel</a>.</p><h2>For today</h2><p>To go today, message us on WhatsApp at +1 307 242 6393 and we check with the operator if a later departure still has room before you pay.</p><h2>What to bring tomorrow</h2><p>Swimsuit, sunscreen, a hat, a towel and some cash for the optional IXI beach club ($5) and photos. Everything else is included.</p><h2>Changes and cancellation</h2><p>Free cancellation or date change up to 24 hours before your departure. If the port authority closes the port for weather, you choose a new date or a full refund.</p>""",
        "es": f"""<p class="hint">{UPD_T['es']}</p><p class="lead-d"><b>Sí, todavía puedes reservar el catamarán a Isla Mujeres para mañana.</b> Elige "Mañana" y tu salida, escribe tu hotel para ver tu hora de recogida y paga en línea. El ticket te llega por correo al pagar. ${adult} por adulto y ${child} por niño de 5 a 11 (0 a 4 gratis), con recogida en tu hotel, barra libre, box lunch, equipo de snorkel y cargo de muelle incluidos.</p><h2>Salidas de mañana y recogida por zona</h2><p>Los rangos son la primera y la última recogida de hotel en cada zona (datos del operador, noviembre de 2026). Tu hora exacta aparece al escribir tu hotel en el formulario. Espera en el lobby 10 minutos antes.</p>{_t(tz, ["Zona"] + dep_short)}<p>Cada hotel y su hora: <a href="{links['pick']}">recogida por hotel</a>.</p><h2>Para hoy</h2><p>Para ir hoy, escríbenos por WhatsApp al +1 307 242 6393 y consultamos con el operador si una salida más tarde todavía tiene lugar antes de que pagues.</p><h2>Qué llevar mañana</h2><p>Traje de baño, protector solar, gorra, toalla y algo de efectivo para el club de playa IXI ($5, opcional) y fotos. Lo demás está incluido.</p><h2>Cambios y cancelación</h2><p>Cancelación o cambio de fecha gratis hasta 24 horas antes de tu salida. Si Capitanía de Puerto cierra el puerto por clima, eliges otra fecha o el reembolso completo.</p>""",
    }[lang]
    if lang == "en":
        kids = up + f"""<p class="lead-d"><b>Children 0–4 ride free, children 5–11 pay ${child} and from age 12 they pay the adult price of ${adult}.</b> Hotel pickup, the catamaran, the open bar, box lunch and snorkel gear are included. Snorkeling is for ages 10 to 60; younger kids stay on board or enjoy the island.</p>
<h2>Price by age</h2>{_t([["0–4", "Free"], ["5–11", f"${child}"], ["12 and up", f"${adult}"]], ["Age", "Price"])}
<h2>What a family pays in total</h2>{_t([[(f"{a} adult{'s' if a > 1 else ''}" + (f" + {c} kid{'s' if c > 1 else ''} (5–11)" if c else "")), f"<b>${tot(a, c)}</b>"] for a, c in fam], ["Group", "Total"])}
<p>Kids under 5 are added for free and do not change the total. Prices are in US dollars, paid once online. Nothing to pay at pickup.</p>
<h2>Tips with kids</h2>{_ul(["Pick the 10:00 AM or 11:30 AM departure if your kids are not early risers; you see the exact pickup time for your hotel before paying.", "Bring sunscreen, a hat and a change of clothes.", "Kids under 10 cannot snorkel, but the catamaran stops and they can watch from the boat.", "Children must be with an adult at all times."])}
<p>See the <a href="{links['pick']}">pickup time by hotel</a> and <a href="{links['day']}">how the day goes</a>.</p>"""
        deps = up + f"""<p class="lead-d"><b>The Isla Mujeres Full Experience leaves 5 times a day:</b> {", ".join(f"{a} ({b})" for a, b in zip(dep_short, docks))}. Check in 30 minutes before. If you choose hotel pickup, the van picks you up earlier; the table shows the pickup range by area for each departure.</p>
<h2>Pickup time by area and departure</h2><p>Ranges are the earliest and latest hotel pickup in each area (operator data, November 2026). Your exact time shows when you type your hotel in the booking form.</p>{_t(zone_tbl_rows, ["Area"] + dep_short)}
{pdc_q["en"]}<h2>Which departure should I choose?</h2>{_ul(["<b>To have the rest of the day free:</b> the early departures (8:30 AM or 10:00 AM). Time on the island is 2.5 hours on every departure.", "<b>Families who don't want an early start:</b> 10:00 AM or 11:30 AM.", "<b>Staying far (Playa del Carmen, Riviera Maya):</b> later departures avoid a very early pickup; check your hotel's time first.", "<b>Late sleepers:</b> 1:00 PM or 2:30 PM."])}
<p>Return times for each departure are being confirmed with the operator. Full table: <a href="{links['pick']}">pickup time by hotel</a>.</p>"""
        where = up + f"""<p class="lead-d"><b>Book the Isla Mujeres catamaran where the price includes hotel pickup, you can see your pickup time before paying, you pay by card on a secure page and you can cancel free up to 24 hours before.</b> On {brand} it costs ${adult} per adult (the operator's public price is $129) and ${child} per child 5–11.</p>
<h2>Compare the total per person, not the headline price</h2><p>Many Isla Mujeres catamaran tours advertise a lower price, then charge the $20 dock fee apart and include hotel transport only in a higher package. Add those up before you compare.</p>{_t([["Hotel pickup and drop-off", "Included"], ["$20 dock fee", "Included"], ["Open bar, box lunch and snorkel gear", "Included"], ["Total per adult", f"${adult}"]], ["", brand])}<p>The only optional extra is the IXI beach club entry ($5).</p>
<h2>What to check before you pay (anywhere)</h2>{_ul(["Is hotel pickup included, and what time is it for your hotel?", "What exactly is included: open bar, lunch, snorkel gear, dock fee?", "What is not included (beach club entry, photos, tips)?", "Can you cancel free, and until when?", "Is the payment page a known processor (for example checkout.stripe.com) showing the same total?", "Is there a real company behind it, with a legal name and contact?"])}
<h2>How {brand} answers each point</h2>{_t([["Hotel pickup", "Included; your exact time shows before paying"], ["Included", "Catamaran, Privilege open bar, box lunch, 25-min snorkel with gear, 2.5 h on the island, bilingual host, dock fee"], ["Not included", "IXI beach club ($5, optional), photos, tips"], ["Cancellation", "Free up to 24 h before, 100% refund"], ["Payment", "Card on Stripe, USD, no cash"], ["Company", f"CASTILLO GLOBAL LLC (dba {brand})"]], ["Point", "Answer"])}
<p>Read the <a href="{links['cancel']}">cancellation policy</a> and <a href="{links['about']}">who we are</a>.</p>"""
        ferry = up + f"""<p class="lead-d"><b>The ferry is transport only; the catamaran tour is the whole day solved.</b> With the ferry you go on your own and pay food, drinks and activities on the island. The {brand} catamaran (${adult} per adult) includes hotel pickup, open bar, box lunch, a snorkel stop with gear and 2.5 hours free on the island.</p>
<h2>Side by side</h2>{_t([["Hotel pickup", "No, you get to the terminal", "Yes, included"], ["Drinks and lunch", "You pay on the island", "Open bar and box lunch included"], ["Snorkel", "You book and pay apart", "25-minute stop with gear"], ["Time on the island", "As long as you want", "2.5 hours free"], ["Schedule", "Many crossings a day", "5 departures a day"], ["Best for", "Free time, staying overnight", "A full, planned day with no extra costs"]], ["", "Ferry", "Catamaran tour"])}
<p>We do not list ferry prices because they change; check them on the ferry company's site. See <a href="{links['day']}">how the catamaran day goes</a> and the <a href="{links['price']}">price</a>.</p>"""
        return {"kids": (f"Isla Mujeres catamaran with kids: price by age (0–4 free) | {brand}", f"Kids 0–4 free, 5–11 ${child}, 12+ ${adult}. Family totals, snorkel age and tips for the Isla Mujeres catamaran from Cancún.", f"<h1>{NAME['en']['kids']}</h1>{kids}"),
                "deps": (f"Isla Mujeres catamaran departure times and pickup by area | {brand}", "5 departures a day from Punta Norte and Las Perlas, with the hotel pickup range by area for each one.", f"<h1>Isla Mujeres catamaran: {NAME['en']['deps'].lower()}</h1>{deps}"),
                "where": (f"Where to book the Isla Mujeres catamaran (what to check) | {brand}", f"Where to book the Isla Mujeres catamaran from Cancún: compare the total. ${adult} per adult with hotel pickup and the $20 dock fee included; free cancellation 24 h.", f"<h1>{NAME['en']['where']}</h1>{where}"),
                "ferry": (f"Isla Mujeres: catamaran tour or ferry? | {brand}", "Ferry vs catamaran tour to Isla Mujeres from Cancún: pickup, drinks, lunch, snorkel and time on the island compared.", f"<h1>{NAME['en']['ferry']}</h1>{ferry}"),
                "weather": (f"Isla Mujeres catamaran and bad weather: what happens | {brand}", "If the port authority closes the port, new date or full refund. Free cancellation and free date or departure change up to 24 h before. How to plan your Isla Mujeres day around the weather.", f"<h1>{NAME['en']['weather']}</h1>{weather}"),
                "tomorrow": (f"Isla Mujeres catamaran tomorrow from Cancún: book tonight | {brand}", f"Book tonight for tomorrow: ${adult} per adult, ${child} kids 5–11, hotel pickup in Cancún, Playa Mujeres and Playa del Carmen, 5 departures. Ticket by email when you pay.", f"<h1>Isla Mujeres catamaran tomorrow from Cancún</h1>{tomorrow}")}
    kids = up + f"""<p class="lead-d"><b>Los niños de 0 a 4 años van gratis, de 5 a 11 pagan ${child} y desde los 12 pagan el precio de adulto, ${adult}.</b> Incluye recogida en tu hotel, el catamarán, la barra libre, el box lunch y el equipo de snorkel. El snorkel es para edades de 10 a 60; los más pequeños se quedan en el barco o disfrutan la isla.</p>
<h2>Precio por edad</h2>{_t([["0 a 4", "Gratis"], ["5 a 11", f"${child}"], ["12 o más", f"${adult}"]], ["Edad", "Precio"])}
<h2>Cuánto paga una familia en total</h2>{_t([[(f"{a} adulto{'s' if a > 1 else ''}" + (f" + {c} niño{'s' if c > 1 else ''} (5 a 11)" if c else "")), f"<b>${tot(a, c)}</b>"] for a, c in fam], ["Grupo", "Total"])}
<p>Los menores de 5 se agregan gratis y no cambian el total. Precios en dólares, un solo pago en línea. Nada que pagar en la recogida.</p>
<h2>Consejos con niños</h2>{_ul(["Elige la salida de 10:00 AM u 11:30 AM si tus hijos no madrugan; ves la hora exacta de recogida de tu hotel antes de pagar.", "Lleva protector solar, gorra y ropa de cambio.", "Los menores de 10 no hacen snorkel, pero el catamarán se detiene y lo ven desde el barco.", "Los niños deben ir con un adulto en todo momento."])}
<p>Mira la <a href="{links['pick']}">hora de recogida por hotel</a> y <a href="{links['day']}">cómo es el día</a>.</p>"""
    deps = up + f"""<p class="lead-d"><b>El Isla Mujeres Full Experience sale 5 veces al día:</b> {", ".join(f"{a} ({b})" for a, b in zip(dep_short, docks))}. Check-in 30 minutos antes. Si eliges recogida en tu hotel, la van pasa antes; la tabla muestra el rango de recogida por zona para cada salida.</p>
<h2>Hora de recogida por zona y salida</h2><p>Los rangos son la primera y la última recogida de hotel en cada zona (datos del operador, noviembre de 2026). Tu hora exacta aparece al escribir tu hotel en el formulario.</p>{_t(zone_tbl_rows, ["Zona"] + dep_short)}
{pdc_q["es"]}<h2>¿Qué salida elijo?</h2>{_ul(["<b>Para tener libre el resto del día:</b> las primeras salidas (8:30 AM o 10:00 AM). El tiempo en la isla es de 2.5 horas en todas las salidas.", "<b>Familias que no quieren madrugar:</b> 10:00 AM u 11:30 AM.", "<b>Si te hospedas lejos (Playa del Carmen, Riviera Maya):</b> las salidas más tarde evitan una recogida muy temprano; revisa primero la hora de tu hotel.", "<b>Si te gusta dormir:</b> 1:00 PM o 2:30 PM."])}
<p>Estamos confirmando con el operador la hora de regreso de cada salida. Tabla completa: <a href="{links['pick']}">hora de recogida por hotel</a>.</p>"""
    where = up + f"""<p class="lead-d"><b>Reserva el catamarán a Isla Mujeres donde el precio incluya la recogida en tu hotel, veas tu hora de recogida antes de pagar, pagues con tarjeta en una página segura y puedas cancelar gratis hasta 24 horas antes.</b> En {brand} cuesta ${adult} por adulto (el precio público del operador es $129) y ${child} por niño de 5 a 11.</p>
<h2>Compara el total por persona, no el precio anunciado</h2><p>Muchos tours en catamarán a Isla Mujeres anuncian un precio más bajo, luego cobran aparte los $20 del cargo de muelle e incluyen el transporte del hotel solo en un paquete más caro. Súmalo antes de comparar.</p>{_t([["Recogida y regreso al hotel", "Incluido"], ["Cargo de muelle de $20", "Incluido"], ["Barra libre, box lunch y equipo de snorkel", "Incluido"], ["Total por adulto", f"${adult}"]], ["", brand])}<p>El único extra opcional es la entrada al club de playa IXI ($5).</p>
<h2>Qué revisar antes de pagar (en cualquier sitio)</h2>{_ul(["¿Incluye recogida en el hotel y a qué hora pasa por el tuyo?", "¿Qué incluye exactamente: barra libre, comida, equipo de snorkel, cargo de muelle?", "¿Qué no incluye (club de playa, fotos, propinas)?", "¿Puedes cancelar gratis y hasta cuándo?", "¿La página de pago es de un procesador conocido (por ejemplo checkout.stripe.com) y muestra el mismo total?", "¿Hay una empresa real detrás, con razón social y contacto?"])}
<h2>Cómo responde {brand} a cada punto</h2>{_t([["Recogida en hotel", "Incluida; ves tu hora exacta antes de pagar"], ["Incluye", "Catamarán, barra libre Privilege, box lunch, snorkel de 25 min con equipo, 2.5 h en la isla, anfitrión bilingüe, cargo de muelle"], ["No incluye", "Club de playa IXI ($5, opcional), fotos, propinas"], ["Cancelación", "Gratis hasta 24 h antes, reembolso del 100 %"], ["Pago", "Tarjeta en Stripe, en dólares, sin efectivo"], ["Empresa", f"CASTILLO GLOBAL LLC (dba {brand})"]], ["Punto", "Respuesta"])}
<p>Lee la <a href="{links['cancel']}">política de cancelación</a> y <a href="{links['about']}">quiénes somos</a>.</p>"""
    ferry = up + f"""<p class="lead-d"><b>El ferry es solo transporte; el tour en catamarán es el día resuelto.</b> Con el ferry vas por tu cuenta y pagas comida, bebidas y actividades en la isla. El catamarán de {brand} (${adult} por adulto) incluye recogida en tu hotel, barra libre, box lunch, parada de snorkel con equipo y 2.5 horas libres en la isla.</p>
<h2>Comparación</h2>{_t([["Recogida en hotel", "No, llegas a la terminal", "Sí, incluida"], ["Bebidas y comida", "Pagas en la isla", "Barra libre y box lunch incluidos"], ["Snorkel", "Se reserva y paga aparte", "Parada de 25 minutos con equipo"], ["Tiempo en la isla", "El que quieras", "2.5 horas libres"], ["Horarios", "Muchos cruces al día", "5 salidas al día"], ["Ideal para", "Tiempo libre, quedarse a dormir", "Un día completo y planeado, sin gastos extra"]], ["", "Ferry", "Tour en catamarán"])}
<p>No publicamos precios del ferry porque cambian; revísalos en la web de la naviera. Mira <a href="{links['day']}">cómo es el día en catamarán</a> y el <a href="{links['price']}">precio</a>.</p>"""
    return {"kids": (f"Catamarán a Isla Mujeres con niños: precio por edad (0 a 4 gratis) | {brand}", f"Niños de 0 a 4 gratis, de 5 a 11 ${child}, 12+ ${adult}. Totales por familia, edad para snorkel y consejos para el catamarán a Isla Mujeres desde Cancún.", f"<h1>{NAME['es']['kids']}</h1>{kids}"),
            "deps": (f"Horarios del catamarán a Isla Mujeres y recogida por zona | {brand}", "5 salidas al día desde Punta Norte y Las Perlas, con el rango de recogida por zona para cada una.", f"<h1>Catamarán a Isla Mujeres: {NAME['es']['deps'].lower()}</h1>{deps}"),
            "where": (f"Dónde reservar el catamarán a Isla Mujeres (qué revisar) | {brand}", f"Dónde reservar el catamarán a Isla Mujeres desde Cancún: compara el total. ${adult} por adulto con recogida en tu hotel y el cargo de muelle de $20 incluidos; cancelación gratis 24 h.", f"<h1>{NAME['es']['where']}</h1>{where}"),
            "ferry": (f"Isla Mujeres: ¿tour en catamarán o ferry? | {brand}", "Ferry o tour en catamarán a Isla Mujeres desde Cancún: recogida, bebidas, comida, snorkel y tiempo en la isla comparados.", f"<h1>{NAME['es']['ferry']}</h1>{ferry}"),
            "weather": (f"Catamarán a Isla Mujeres con mal tiempo: qué pasa | {brand}", "Si Capitanía de Puerto cierra el puerto, otra fecha o reembolso completo. Cancelación y cambio de fecha o salida gratis hasta 24 h antes. Cómo planear tu día en Isla Mujeres según el clima.", f"<h1>{NAME['es']['weather']}</h1>{weather}"),
            "tomorrow": (f"Catamarán a Isla Mujeres mañana desde Cancún: reserva hoy | {brand}", f"Reserva hoy para mañana: ${adult} por adulto, ${child} niños de 5 a 11, recogida en Cancún, Playa Mujeres y Playa del Carmen, 5 salidas. Ticket por correo al pagar.", f"<h1>Catamarán a Isla Mujeres mañana desde Cancún</h1>{tomorrow}")}


def extra_pages(lang, brand, adult, legal, email):
    """Guías en pareja y reservar sin riesgo (PR #15). Devuelve {clave: (title, desc, body, faq)}."""
    two = 2 * adult
    up = f'<p class="hint">{UPD_C[lang]}</p>'
    if lang == "en":
        couples = up + f"""<p class="lead-d">For a couple, the Isla Mujeres catamaran from Cancún costs <b>${two} for two</b> (${adult} per adult), with <b>hotel pickup, open bar on board, box lunch, a 25-minute snorkel stop and 2.5 hours free on Isla Mujeres</b>. The dock fee is already included and cancellation is free up to 24 hours before.</p><div class="tbl kv"><table><tr><td>Price for two adults</td><td><b>${two}</b></td></tr><tr><td>Tour length</td><td><b>About 5 hours + hotel ride</b></td></tr><tr><td>Free time on the island</td><td><b>2.5 hours</b></td></tr><tr><td>Cancellation</td><td><b>Free up to 24 h before</b></td></tr></table></div><h2>What you do together</h2><ul class="chk"><li>Sail from Cancún with drinks from the bar on board</li><li>Snorkel together for 25 minutes, gear included</li><li>Spend 2.5 hours free on Isla Mujeres: beach, a walk around town, or the optional IXI beach club ($5 entry)</li><li>Box lunch on board and a bilingual host</li></ul><h2>What is not included</h2><p>Entry to IXI beach club ($5, optional), photos and tips.</p>"""
        safe = up + f"""<p class="lead-d">To book safely, pay <b>by card on a secure checkout</b>, get a <b>ticket by email</b>, check that <b>cancellation is free</b>, and make sure <b>hotel pickup and the dock fee</b> are in the price, not charged on the day. Avoid paying cash to street sellers.</p><h2>4 checks before you pay</h2><ol><li><b>Card payment on a secure page.</b> With us you pay by card in US dollars on Stripe’s checkout. Any card enabled for international purchases works.</li><li><b>A ticket by email</b> with your date and pickup details.</li><li><b>Free cancellation</b> up to 24 hours before, with a full refund.</li><li><b>No surprise charges.</b> Many tours look cheaper because hotel transport and the $20 dock fee are charged apart. Our ${adult} already includes both.</li></ol><h2>Who is behind it</h2><p>{brand} is operated by {legal}, with email {email}.</p>"""
        return {
            "couples": ("Isla Mujeres catamaran for couples: price and what to expect", f"Isla Mujeres catamaran from Cancún for couples: ${two} for two with hotel pickup, open bar, box lunch, snorkel and 2.5 hours free on the island. Free cancellation 24 h.", f"<h1>{NAME['en']['couples']}</h1>{couples}",
                        [("How much is the Isla Mujeres catamaran for a couple?", f"${two} for two adults (${adult} each), with hotel pickup, open bar on board, box lunch, snorkel gear and the dock fee included."),
                         ("How long is the tour?", "About 5 hours, with 2.5 hours free on Isla Mujeres, plus the ride from and back to your hotel."),
                         ("Can we cancel if plans change?", "Yes. Cancellation is free up to 24 hours before, with a full refund.")]),
            "safe": ("How to book a Cancún tour safely online (2026)", "How to book a Cancún tour online without risk: card payment on Stripe, ticket by email, free cancellation up to 24 hours, hotel pickup and dock fee included in the price.", "<h1>How to book a Cancún tour safely</h1>" + safe,
                     [("Is it safe to book a Cancún tour online?", f"Yes, if you pay by card on a secure checkout, get a ticket by email and have free cancellation. With {brand} you pay on Stripe and can cancel free up to 24 hours before."),
                      ("Is the dock fee included?", f"Yes. The ${adult} Isla Mujeres catamaran includes hotel pickup and the $20 dock fee."),
                      ("Can I pay with a card from outside the US?", "Yes, with any card enabled for international purchases. The charge is in US dollars and your bank converts it.")]),
            "springbreak": _springbreak("en", adult, up),
            "holidays": _holidays("en", adult),
            "dates": _dates("en", adult),
            "today": _today("en", adult),
        }
    couples = up + f"""<p class="lead-d">Para una pareja, el catamarán a Isla Mujeres desde Cancún cuesta <b>${two} los dos</b> (${adult} por adulto), con <b>recogida en el hotel, barra libre a bordo, box lunch, 25 minutos de snorkel y 2.5 horas libres en Isla Mujeres</b>. El impuesto de muelle ya está incluido y la cancelación es gratis hasta 24 horas antes.</p><div class="tbl kv"><table><tr><td>Precio para dos adultos</td><td><b>${two}</b></td></tr><tr><td>Duración</td><td><b>Unas 5 horas + traslado</b></td></tr><tr><td>Tiempo libre en la isla</td><td><b>2.5 horas</b></td></tr><tr><td>Cancelación</td><td><b>Gratis hasta 24 h antes</b></td></tr></table></div><h2>Lo que hacen juntos</h2><ul class="chk"><li>Navegar desde Cancún con bebidas de la barra a bordo</li><li>Snorkel juntos 25 minutos, equipo incluido</li><li>2.5 horas libres en Isla Mujeres: playa, paseo por el pueblo o el club de playa IXI opcional ($5 de entrada)</li><li>Box lunch a bordo y anfitrión bilingüe</li></ul><h2>Qué no incluye</h2><p>Entrada al club de playa IXI ($5, opcional), fotos y propinas.</p>"""
    safe = up + f"""<p class="lead-d">Para reservar sin riesgo: paga <b>con tarjeta en una página segura</b>, recibe el <b>ticket por correo</b>, verifica que la <b>cancelación sea gratis</b> y que la <b>recogida en el hotel y el impuesto de muelle</b> estén en el precio y no se cobren ese día. Evita pagar en efectivo a vendedores en la calle.</p><h2>4 cosas a revisar antes de pagar</h2><ol><li><b>Pago con tarjeta en página segura.</b> Con nosotros pagas con tarjeta en dólares en la página de Stripe. Sirve cualquier tarjeta habilitada para compras internacionales.</li><li><b>Ticket por correo</b> con tu fecha y los datos de recogida.</li><li><b>Cancelación gratis</b> hasta 24 horas antes, con reembolso completo.</li><li><b>Sin cobros sorpresa.</b> Muchos tours parecen más baratos porque cobran aparte el traslado y el impuesto de muelle de $20. Nuestros ${adult} ya incluyen los dos.</li></ol><h2>Quién está detrás</h2><p>{brand} la opera {legal}, con correo {email}.</p>"""
    return {
        "couples": ("Catamarán a Isla Mujeres en pareja: precio y qué esperar", f"Catamarán a Isla Mujeres desde Cancún para parejas: ${two} los dos con recogida en el hotel, barra libre, box lunch, snorkel y 2.5 horas libres en la isla. Cancelación gratis 24 h.", f"<h1>{NAME['es']['couples']}</h1>{couples}",
                    [("¿Cuánto cuesta el catamarán a Isla Mujeres para una pareja?", f"${two} los dos adultos (${adult} cada uno), con recogida en el hotel, barra libre a bordo, box lunch, equipo de snorkel e impuesto de muelle incluidos."),
                     ("¿Cuánto dura el tour?", "Unas 5 horas, con 2.5 horas libres en Isla Mujeres, más el traslado desde y hasta tu hotel."),
                     ("¿Podemos cancelar si cambian los planes?", "Sí. La cancelación es gratis hasta 24 horas antes, con reembolso completo.")]),
        "safe": ("Cómo reservar un tour en Cancún en línea sin riesgo (2026)", "Cómo reservar un tour en Cancún en línea sin riesgo: pago con tarjeta en Stripe, ticket por correo, cancelación gratis hasta 24 horas, recogida en el hotel e impuesto de muelle incluidos.", f"<h1>{NAME['es']['safe']}</h1>{safe}",
                 [("¿Es seguro reservar un tour en Cancún por internet?", f"Sí, si pagas con tarjeta en una página segura, recibes ticket por correo y tienes cancelación gratis. Con {brand} pagas en Stripe y puedes cancelar gratis hasta 24 horas antes."),
                  ("¿El impuesto de muelle está incluido?", f"Sí. El catamarán a Isla Mujeres de ${adult} incluye la recogida en el hotel y el impuesto de muelle de $20."),
                  ("¿Puedo pagar con tarjeta de fuera de EE. UU.?", "Sí, con cualquier tarjeta habilitada para compras internacionales. El cobro es en dólares y tu banco hace la conversión.")]),
        "springbreak": _springbreak("es", adult, up),
        "holidays": _holidays("es", adult),
        "dates": _dates("es", adult),
        "today": _today("es", adult),
    }


def _springbreak(lang, adult, up):
    """Spring break en Cancún para grupos (Carlos 9-dic-2026). Solo hechos: precio normal, sin descuento de grupo."""
    wa = "https://wa.me/" + WA_NUM + "?text=" + ("Hi!%20Spring%20break%20group%20for%20Isla%20Mujeres%3A%20people%20%2F%20date%20%2F%20hotels%3A%20" if lang == "en" else "Hola!%20Grupo%20de%20spring%20break%20para%20Isla%20Mujeres%3A%20personas%20%2F%20fecha%20%2F%20hoteles%3A%20")
    sizes = (10, 15, 20, 30, 40)
    if lang == "en":
        rows = "".join(f"<tr><td>{n} adults</td><td><b>${n*adult:,}</b></td></tr>" for n in sizes)
        body = up + f"""<p class="lead-d">For a spring break group in Cancún, the Isla Mujeres catamaran is <b>${adult} per adult</b> with <b>hotel pickup, open bar on board, box lunch, a 25-minute snorkel stop with gear and the dock fee</b> included. About 5 hours plus the hotel ride, with 2.5 hours free on Isla Mujeres. Free cancellation up to 24 hours before.</p><p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">Send us your group on WhatsApp</a></p><h2>Group totals</h2><div class="tbl kv"><table>{rows}</table></div><p>Kids 5 to 11 pay $69 and 0 to 4 go free. Tips and the optional IXI beach club entry ($5) are not included.</p><h2>How it works for a group</h2><ul class="chk"><li><b>Tell us 3 things:</b> how many people, the date and departure you like, and the hotels where the group is staying.</li><li><b>Space for the whole group:</b> for 10 or more we confirm space on the same departure before you pay.</li><li><b>One pickup per hotel</b>, with the pickup point and time for each hotel.</li><li><b>One organizer pays</b> by card on Stripe's secure page, in US dollars (Apple Pay and Google Pay work). Tickets by email.</li><li><b>Free cancellation</b> up to 24 hours before with a full refund; if the port closes for weather, new date or full refund.</li></ul>"""
        faq = [("How much is the Isla Mujeres catamaran for a spring break group in Cancún?", f"${adult} per adult with hotel pickup and drop-off, open bar on board, box lunch, a 25-minute snorkel stop with gear and the dock fee included. A group of 10 pays ${10*adult:,} and a group of 20 pays ${20*adult:,}."),
               ("Can our group stay in different hotels?", "Yes. Each hotel gets its own pickup. Send us the hotels before you pay and we tell you the pickup point and time for each one."),
               ("Can one person pay for the whole group?", "Yes. One organizer pays the total by card on Stripe's secure page, in US dollars. Tickets arrive by email."),
               ("Can a big group go on the same boat?", "For groups of 10 or more, message us with the date, departure and number of people first: we confirm space for the whole group before you pay.")]
        return ("Cancún spring break catamaran to Isla Mujeres for groups: price and pickup",
                f"Spring break in Cancún: Isla Mujeres catamaran with open bar, snorkel and box lunch, ${adult} per adult with hotel pickup. Groups: one organizer pays, pickup at each hotel, free cancellation 24 h.",
                f"<h1>{NAME['en']['springbreak']}</h1>{body}", faq)
    rows = "".join(f"<tr><td>{n} adultos</td><td><b>${n*adult:,}</b></td></tr>" for n in sizes)
    body = up + f"""<p class="lead-d">Para un grupo de spring break en Cancún, el catamarán a Isla Mujeres cuesta <b>${adult} por adulto</b> con <b>recogida en el hotel, barra libre a bordo, box lunch, 25 minutos de snorkel con equipo e impuesto de muelle</b> incluidos. Unas 5 horas más el traslado, con 2.5 horas libres en Isla Mujeres. Cancelación gratis hasta 24 horas antes.</p><p><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">Mándanos tu grupo por WhatsApp</a></p><h2>Total por grupo</h2><div class="tbl kv"><table>{rows}</table></div><p>Niños de 5 a 11 pagan $69 y de 0 a 4 van gratis. No incluye propinas ni la entrada opcional al club IXI ($5).</p><h2>Cómo funciona para un grupo</h2><ul class="chk"><li><b>Dinos 3 cosas:</b> cuántos son, la fecha y salida que prefieren, y los hoteles donde se hospeda el grupo.</li><li><b>Lugar para todo el grupo:</b> con 10 o más confirmamos lugar en la misma salida antes de pagar.</li><li><b>Una recogida por hotel</b>, con el punto y la hora de cada uno.</li><li><b>Un organizador paga</b> con tarjeta en la página segura de Stripe, en dólares. Tickets por correo.</li><li><b>Cancelación gratis</b> hasta 24 horas antes con reembolso completo; si cierran el puerto por clima, otra fecha o reembolso.</li></ul>"""
    faq = [("¿Cuánto cuesta el catamarán a Isla Mujeres para un grupo de spring break?", f"${adult} por adulto con recogida y regreso al hotel, barra libre a bordo, box lunch, snorkel con equipo e impuesto de muelle. Un grupo de 10 paga ${10*adult:,} y uno de 20 paga ${20*adult:,}."),
           ("¿El grupo puede estar en hoteles distintos?", "Sí. Cada hotel tiene su propia recogida. Mándanos los hoteles antes de pagar y te decimos el punto y la hora de cada uno."),
           ("¿Puede pagar una sola persona por todo el grupo?", "Sí. Un organizador paga el total con tarjeta en la página segura de Stripe, en dólares. Los tickets llegan por correo."),
           ("¿Un grupo grande puede ir en el mismo barco?", "Con 10 o más, escríbenos primero con fecha, salida y número de personas: confirmamos lugar para todo el grupo antes de pagar.")]
    return ("Spring break en Cancún: catamarán a Isla Mujeres para grupos, precio y recogida",
            f"Spring break en Cancún: catamarán a Isla Mujeres con barra libre, snorkel y box lunch, ${adult} por adulto con recogida en el hotel. Grupos: paga un organizador, recogida en cada hotel, cancelación gratis 24 h.",
            f"<h1>{NAME['es']['springbreak']}</h1>{body}", faq)


# 1-ene-2027: "¿sale hoy?". Dato del operador (sistema de cupos, 30-nov): cada salida cierra 2 h antes. Caso real 30-dic: pidieron el mismo día.
# La web no vende para hoy: se consulta el cupo por WhatsApp antes de cobrar. Prueba: tools/check_hoy_01ene.py.
TODAY = (("8:30 AM", "6:30 AM"), ("10:00 AM", "8:00 AM"), ("11:30 AM", "9:30 AM"), ("1:00 PM", "11:00 AM"), ("2:30 PM", "12:30 PM"))


def _today(lang, adult):
    en = lang == "en"
    wa = f"https://wa.me/{WA_NUM}?text=" + ("Hi%21%20We%20want%20the%20Isla%20Mujeres%20catamaran%20today.%20Our%20hotel%20is%20" if en else "%C2%A1Hola%21%20Queremos%20el%20catamar%C3%A1n%20a%20Isla%20Mujeres%20hoy.%20Nuestro%20hotel%20es%20")
    rows = "".join(f"<tr><td><b>{d}</b></td><td>{c}</td></tr>" for d, c in TODAY)
    up = f'<p class="hint">{"Updated January 1, 2027" if en else "Actualizado el 1 de enero de 2027"}</p>'
    if en:
        body = up + f"""<p class="lead-d">Yes, you can often sail to Isla Mujeres today. <b>Each departure stops taking bookings 2 hours before it leaves</b>, and the last one is at 2:30 PM, so <b>12:30 PM is the latest time to ask</b>. Send us your hotel on WhatsApp and we check the seats on that boat before you pay. ${adult} per adult with hotel pickup and dock fee included.</p><p><a href="{wa}" target="_blank" rel="noopener"><b>Ask for a seat today on WhatsApp</b></a></p><h2>Until what time can you book each departure?</h2><div class="tbl kv"><table><thead><tr><th scope="col">Catamaran leaves</th><th scope="col">Bookings close</th></tr></thead><tbody>{rows}</tbody></table></div><p>Times are Cancún time. Your pickup comes before the boat leaves, and it is earlier from Playa del Carmen and Riviera Maya than from the Hotel Zone, so write as soon as you decide. See the <a href="{SLUG["en"]["deps"]}">departure times</a>.</p><h2>How it works the same day</h2><ol><li>Tell us your hotel, how many adults, and the ages of any kids.</li><li>We check the seats left today and tell you the departure and your pickup time.</li><li>You pay by card on Stripe and the ticket arrives by email.</li></ol><p>If today is full, we tell you right away and you can <a href="{SLUG["en"]["tomorrow"]}">book tomorrow online</a>.</p><h2>Before you pay for today</h2><p>Free cancellation ends 24 hours before the tour, so a booking for the same day cannot be refunded if your plans change. If the harbor master closes the port because of the weather, you choose another date or a full refund.</p>"""
        faq = [("Can I book the Isla Mujeres catamaran for today?", "Yes, if the departure still has seats and leaves in more than 2 hours. Write on WhatsApp to +1 307 242 6393 with your hotel and we check before you pay."),
               ("What is the last catamaran to Isla Mujeres today?", "The last departure from Cancún is at 2:30 PM. Bookings for it close at 12:30 PM."),
               ("Does it cost more to book the same day?", f"No. It is ${adult} per adult and $69 per child 5 to 11; children 0 to 4 go free. Hotel pickup, open bar, box lunch, snorkel gear and the dock fee are included."),
               ("Does it sail every day?", "Yes, every day from January 2 to February 28, 2027, with 5 departures a day. There are no departures on January 1, 2027.")]
        return ("Isla Mujeres catamaran today: latest time to book", f"Isla Mujeres catamaran from Cancún today: bookings close 2 hours before each departure, last boat 2:30 PM. ${adult} with hotel pickup and dock fee.",
                f"<h1>{NAME['en']['today']}</h1>{body}", faq)
    body = up + f"""<p class="lead-d">Sí, muchas veces se puede ir hoy a Isla Mujeres. <b>Cada salida deja de recibir reservas 2 horas antes de zarpar</b> y la última es a las 2:30 PM, así que <b>las 12:30 PM es lo más tarde para pedirlo</b>. Mándanos tu hotel por WhatsApp y revisamos los lugares de ese barco antes de que pagues. ${adult} por adulto con recogida en el hotel e impuesto de muelle incluidos.</p><p><a href="{wa}" target="_blank" rel="noopener"><b>Preguntar por un lugar para hoy en WhatsApp</b></a></p><h2>¿Hasta qué hora se reserva cada salida?</h2><div class="tbl kv"><table><thead><tr><th scope="col">Sale el catamarán</th><th scope="col">Cierra la reserva</th></tr></thead><tbody>{rows}</tbody></table></div><p>Son horas de Cancún. La recogida es antes de que salga el barco, y desde Playa del Carmen y Riviera Maya es más temprano que desde la Zona Hotelera, así que escribe apenas lo decidas. Mira los <a href="{SLUG["es"]["deps"]}">horarios de salida</a>.</p><h2>Cómo funciona el mismo día</h2><ol><li>Dinos tu hotel, cuántos adultos son y la edad de los niños.</li><li>Revisamos los lugares que quedan hoy y te decimos la salida y tu hora de recogida.</li><li>Pagas con tarjeta en Stripe y el ticket llega por correo.</li></ol><p>Si hoy está lleno te lo decimos enseguida y puedes <a href="{SLUG["es"]["tomorrow"]}">reservar mañana en línea</a>.</p><h2>Antes de pagar para hoy</h2><p>La cancelación gratis termina 24 horas antes del tour, así que una reserva para el mismo día no se devuelve si cambias de planes. Si Capitanía de Puerto cierra el puerto por el clima, eliges otra fecha o el reembolso completo.</p>"""
    faq = [("¿Puedo reservar el catamarán a Isla Mujeres para hoy?", "Sí, si la salida todavía tiene lugares y zarpa en más de 2 horas. Escribe por WhatsApp al +1 307 242 6393 con tu hotel y lo revisamos antes de que pagues."),
           ("¿A qué hora sale el último catamarán a Isla Mujeres hoy?", "La última salida desde Cancún es a las 2:30 PM. Las reservas para esa salida cierran a las 12:30 PM."),
           ("¿Cuesta más reservar el mismo día?", f"No. Son ${adult} por adulto y $69 por niño de 5 a 11 años; de 0 a 4 gratis. Incluye recogida en el hotel, barra libre, box lunch, equipo de snorkel e impuesto de muelle."),
           ("¿Sale todos los días?", "Sí, todos los días del 2 de enero al 28 de febrero de 2027, con 5 salidas al día. El 1 de enero de 2027 no hay salidas.")]
    return ("Catamarán a Isla Mujeres hoy: hasta qué hora reservar", f"Catamarán a Isla Mujeres desde Cancún hoy: la reserva cierra 2 horas antes de cada salida, última a las 2:30 PM. ${adult} con recogida y muelle.",
            f"<h1>{NAME['es']['today']}</h1>{body}", faq)


def _holidays(lang, adult):
    """24-dic-2026: días exactos de Navidad y Año Nuevo según el sistema de cupos del operador (consultado 24-dic):
    25-dic-2026 y 1-ene-2027 sin salidas; 26 al 31-dic las 5 salidas abiertas; desde el 2-ene normal.
    ChatGPT recomienda a quien publica la fecha exacta (ia-recomendaciones-23dic). Quitar/actualizar después del 2-ene.
    31-dic-2026 (agente Cancún): la guía ES traía clics (pos 6); se reenfoca en Año Nuevo 2027: 1-ene sin salidas y
    primera salida del año sáb 2-ene-2027 8:30 AM, con enlace que abre la reserva en esa fecha. Prueba: tools/check_ano_nuevo_31dic.py."""
    up = f'<p class="hint">{"Updated December 31, 2026" if lang == "en" else "Actualizado el 31 de diciembre de 2026"}</p>'
    j2 = 'index.html?date=2027-01-02#bk-side'
    if lang == "en":
        body = up + f"""<p class="lead-d"><b>New Year 2027: there are no departures on Friday, January 1, 2027. The first departure of the year is Saturday, January 2, 2027 at 8:30 AM</b>, and from then it sails every day. <a href="{j2}">Book January 2</a>.</p><p>The Isla Mujeres catamaran from Cancún <b>does not sail on December 25, 2026 or January 1, 2027</b>. It <b>runs every day from December 26 to December 31, 2026</b> (including New Year's Eve) and <b>again from January 2, 2027</b>, with 5 departures a day: 8:30, 10:00, 11:30 AM, 1:00 and 2:30 PM. ${adult} per adult with hotel pickup, open bar, box lunch, snorkel gear and the dock fee included.</p><div class="tbl kv"><table><tr><td>Dec 25, 2026 (Christmas Day)</td><td><b>No departures</b></td></tr><tr><td>Dec 26 – Dec 30, 2026</td><td><b>Runs · 5 departures a day</b></td></tr><tr><td>Dec 31, 2026 (New Year's Eve)</td><td><b>Runs · 5 departures</b></td></tr><tr><td>Jan 1, 2027 (New Year's Day)</td><td><b>No departures</b></td></tr><tr><td>From Jan 2, 2027</td><td><b>Runs every day</b></td></tr></table></div><h2>No need to ask first</h2><p>The booking calendar only lets you pick days the boat sails, so Dec 25 and Jan 1 are already closed. Pick your date, type your hotel to see your pickup time, and pay by card. The ticket arrives by email right away.</p><h2>On New Year's Eve</h2><p>Dec 31 is a normal tour day. The tour lasts about 5 hours plus the hotel ride, so a morning departure (8:30 or 10:00 AM) leaves the evening free for dinner and the countdown.</p><h2>If plans change</h2><p>Cancellation is free up to 24 hours before, with a full refund. If the port closes for weather, you get a new date or a full refund.</p>"""
        faq = [("Does the Isla Mujeres catamaran run on Christmas Day, December 25, 2026?", "No. There are no departures on December 25, 2026. It runs again every day from December 26, 2026."),
               ("Does it run on New Year's Day, January 1, 2027?", "No. There are no departures on January 1, 2027. It runs on December 31, 2026 and again from January 2, 2027."),
               ("When is the first Isla Mujeres catamaran of 2027?", f"Saturday, January 2, 2027, with all 5 departures: 8:30, 10:00, 11:30 AM, 1:00 and 2:30 PM. ${adult} per adult, hotel pickup and dock fee included; you see your pickup time when you type your hotel."),
               ("Can I book now for January 2?", "Yes. Book online now and the ticket arrives by email as soon as you pay. Free cancellation up to 24 hours before.")]
        return ("Isla Mujeres catamaran New Year 2027: first departure Jan 2", f"Isla Mujeres catamaran from Cancún: no departures Jan 1, 2027; first departure Sat Jan 2 at 8:30 AM, then every day. ${adult} with hotel pickup and dock fee.",
                f"<h1>{NAME['en']['holidays']}</h1>{body}", faq)
    body = up + f"""<p class="lead-d"><b>Año Nuevo 2027: el viernes 1 de enero de 2027 no hay salidas. La primera salida del año es el sábado 2 de enero de 2027 a las 8:30 AM</b>, y desde ese día sale todos los días. <a href="{j2}">Reservar el 2 de enero</a>.</p><p>El catamarán a Isla Mujeres desde Cancún <b>no sale el 25 de diciembre de 2026 ni el 1 de enero de 2027</b>. <b>Sale todos los días del 26 al 31 de diciembre de 2026</b> (incluida la víspera de Año Nuevo) y <b>otra vez desde el 2 de enero de 2027</b>, con 5 salidas al día: 8:30, 10:00, 11:30 AM, 1:00 y 2:30 PM. ${adult} por adulto con recogida en el hotel, barra libre, box lunch, equipo de snorkel e impuesto de muelle incluidos.</p><div class="tbl kv"><table><tr><td>25 dic 2026 (Navidad)</td><td><b>Sin salidas</b></td></tr><tr><td>26 – 30 dic 2026</td><td><b>Sale · 5 salidas al día</b></td></tr><tr><td>31 dic 2026 (víspera de Año Nuevo)</td><td><b>Sale · 5 salidas</b></td></tr><tr><td>1 ene 2027 (Año Nuevo)</td><td><b>Sin salidas</b></td></tr><tr><td>Desde el 2 ene 2027</td><td><b>Sale todos los días</b></td></tr></table></div><h2>No hace falta preguntar antes</h2><p>El calendario de reserva solo deja elegir días en que sale el barco: el 25 de diciembre y el 1 de enero ya están cerrados. Elige tu fecha, escribe tu hotel para ver tu hora de recogida y paga con tarjeta. El ticket llega por correo al momento.</p><h2>El 31 de diciembre</h2><p>Es un día de tour normal. El tour dura unas 5 horas más el traslado, así que una salida de la mañana (8:30 o 10:00 AM) te deja la noche libre para la cena y la cuenta regresiva.</p><h2>Si cambian los planes</h2><p>La cancelación es gratis hasta 24 horas antes, con reembolso completo. Si Capitanía cierra el puerto por clima, te damos otra fecha o el reembolso completo.</p>"""
    faq = [("¿Sale el catamarán a Isla Mujeres el 25 de diciembre de 2026?", "No. El 25 de diciembre de 2026 no hay salidas. Vuelve a salir todos los días desde el 26 de diciembre de 2026."),
           ("¿Sale el 1 de enero de 2027?", "No. El 1 de enero de 2027 no hay salidas. Sale el 31 de diciembre de 2026 y otra vez desde el 2 de enero de 2027."),
           ("¿Cuándo sale el primer catamarán a Isla Mujeres de 2027?", f"El sábado 2 de enero de 2027, con las 5 salidas: 8:30, 10:00, 11:30 AM, 1:00 y 2:30 PM. ${adult} por adulto, recogida en el hotel e impuesto de muelle incluidos; ves tu hora de recogida al escribir tu hotel."),
           ("¿Puedo reservar ya para el 2 de enero?", "Sí. Reserva en línea ahora y el ticket llega por correo al pagar. Cancelación gratis hasta 24 horas antes.")]
    return ("Catamarán a Isla Mujeres Año Nuevo 2027: sale desde el 2 de enero", f"Catamarán a Isla Mujeres desde Cancún: el 1 ene 2027 no sale; primera salida sáb 2 de enero 8:30 AM y luego todos los días. ${adult} con recogida y muelle.",
            f"<h1>{NAME['es']['holidays']}</h1>{body}", faq)


# 24-dic-2026: fechas exactas escritas en HTML (ChatGPT no lee el calendario que pinta app.js; recomienda a quien publica la fecha).
# Dato: sistema de cupos del operador consultado 24-dic: 26-dic-2026 a 28-feb-2027 las 5 salidas abiertas salvo 1-ene-2027.
# Debe coincidir con CLOSED_D de app.js. Prueba: tools/check_fechas_lista_24dic.py. Ampliar el rango antes del 28-feb.
DATES_FROM, DATES_TO = (2026, 12, 26), (2027, 2, 28)
DATES_CLOSED = ("2026-12-25", "2027-01-01")
_MON = {"en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
        "es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]}
_WD = {"en": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], "es": ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]}


def date_list():
    import datetime as dt
    d, end, out = dt.date(*DATES_FROM), dt.date(*DATES_TO), []
    while d <= end:
        out.append(d); d += dt.timedelta(days=1)
    return out


def _dates(lang, adult):
    en = lang == "en"
    up = f'<p class="hint">{"Updated December 24, 2026" if en else "Actualizado el 24 de diciembre de 2026"}</p>'
    months, cur = [], None
    for d in date_list():
        if (d.year, d.month) != cur:
            cur = (d.year, d.month); months.append((f"{_MON[lang][d.month-1].capitalize() if en else _MON[lang][d.month-1].capitalize()} {d.year}", []))
        iso = d.isoformat()
        lab = (f"{_WD[lang][d.weekday()]}, {_MON[lang][d.month-1][:3]} {d.day}, {d.year}" if en else f"{_WD[lang][d.weekday()]} {d.day} {_MON[lang][d.month-1][:3]} {d.year}")
        if iso in DATES_CLOSED:
            months[-1][1].append(f'<li data-d="{iso}" data-off="1">{lab} · <b>{"No departures" if en else "Sin salidas"}</b></li>')
        else:
            months[-1][1].append(f'<li data-d="{iso}">{lab} · {"5 departures" if en else "5 salidas"} · <a href="index.html?date={iso}#bk-side">{"Book this date" if en else "Reservar esta fecha"}</a></li>')
    lists = "".join(f"<h2>{m}</h2><ul>{''.join(items)}</ul>" for m, items in months)
    if en:
        body = up + f"""<p class="lead-d">The Isla Mujeres catamaran from Cancún sails <b>every day from December 26, 2026 to February 28, 2027, except January 1, 2027</b> (and December 25, 2026). Each day has 5 departures: 8:30, 10:00, 11:30 AM, 1:00 and 2:30 PM. ${adult} per adult with hotel pickup, open bar, box lunch, snorkel gear and the dock fee included. Free cancellation up to 24 hours before.</p><p>Tap a date to open the booking with that day already selected. You see your pickup time when you type your hotel, and the ticket arrives by email as soon as you pay.</p>{lists}"""
        faq = [("Which days does the Isla Mujeres catamaran sail in January and February 2027?", "Every day from January 2 to February 28, 2027, with 5 departures a day. The only day without departures is January 1, 2027."),
               ("Do I need to ask if there is space on my date?", "No. The booking calendar only shows days the boat sails; pick your date and departure and pay online."),
               ("How much is it?", f"${adult} per adult and $69 per child 5 to 11; children 0 to 4 free. Hotel pickup and the $20 dock fee are included.")]
        return ("Isla Mujeres catamaran dates: every day it sails to Feb 2027", f"Isla Mujeres catamaran from Cancún: sails every day Dec 26, 2026 to Feb 28, 2027 except Jan 1, 5 departures a day. ${adult} with hotel pickup.",
                f"<h1>{NAME['en']['dates']}</h1>{body}", faq)
    body = up + f"""<p class="lead-d">El catamarán a Isla Mujeres desde Cancún sale <b>todos los días del 26 de diciembre de 2026 al 28 de febrero de 2027, excepto el 1 de enero de 2027</b> (y el 25 de diciembre de 2026). Cada día tiene 5 salidas: 8:30, 10:00, 11:30 AM, 1:00 y 2:30 PM. ${adult} por adulto con recogida en el hotel, barra libre, box lunch, equipo de snorkel e impuesto de muelle incluidos. Cancelación gratis hasta 24 horas antes.</p><p>Toca una fecha y se abre la reserva con ese día ya elegido. Ves tu hora de recogida al escribir tu hotel y el ticket llega por correo en cuanto pagas.</p>{lists}"""
    faq = [("¿Qué días sale el catamarán a Isla Mujeres en enero y febrero de 2027?", "Todos los días del 2 de enero al 28 de febrero de 2027, con 5 salidas al día. El único día sin salidas es el 1 de enero de 2027."),
           ("¿Tengo que preguntar si hay cupo en mi fecha?", "No. El calendario de reserva solo muestra días en que sale el barco; elige fecha y salida y paga en línea."),
           ("¿Cuánto cuesta?", f"${adult} por adulto y $69 por niño de 5 a 11 años; de 0 a 4 gratis. Recogida en el hotel e impuesto de muelle de $20 incluidos.")]
    return ("Fechas del catamarán a Isla Mujeres: todos los días hasta feb 2027", f"Catamarán a Isla Mujeres desde Cancún: sale todos los días del 26 dic 2026 al 28 feb 2027 salvo el 1 de enero, 5 salidas al día. ${adult} con recogida.",
            f"<h1>{NAME['es']['dates']}</h1>{body}", faq)
