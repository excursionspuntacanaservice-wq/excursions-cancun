"""Guías SEO/AEO de Cancún (EN/ES), como las de Punta Cana: respuesta primero, datos propios, solo hechos confirmados.
- con niños (precio por edad y ejemplos de total)
- qué salida elegir (5 salidas, muelle y rango de recogida por zona, datos de Wellet)
- dónde reservar (qué revisar antes de pagar)
- catamarán o ferry (qué incluye cada uno, sin precios de terceros)
- mal tiempo (Capitanía cierra el puerto → otra fecha o reembolso; política de 24 h)
"""
UPD = {"en": "Updated November 28, 2026", "es": "Actualizado el 28 de noviembre de 2026"}
UPD_W = {"en": "Updated December 1, 2026", "es": "Actualizado el 1 de diciembre de 2026"}  # guía mal tiempo (PR #9, pasada a tools 1-dic)
SLUG = {
    "en": {"kids": "isla-mujeres-catamaran-with-kids.html", "deps": "isla-mujeres-catamaran-departure-times.html",
           "where": "where-to-book-isla-mujeres-catamaran.html", "ferry": "isla-mujeres-catamaran-or-ferry.html",
           "weather": "isla-mujeres-catamaran-bad-weather.html"},
    "es": {"kids": "catamaran-isla-mujeres-con-ninos.html", "deps": "horarios-catamaran-isla-mujeres.html",
           "where": "donde-reservar-catamaran-isla-mujeres.html", "ferry": "catamaran-o-ferry-isla-mujeres.html",
           "weather": "catamaran-isla-mujeres-mal-tiempo.html"},
}
NAME = {
    "en": {"kids": "Isla Mujeres catamaran with kids: price by age", "deps": "Departure times and which one to choose",
           "where": "Where to book the Isla Mujeres catamaran", "ferry": "Catamaran tour or ferry to Isla Mujeres?",
           "weather": "Isla Mujeres catamaran and bad weather: what happens"},
    "es": {"kids": "Catamarán a Isla Mujeres con niños: precio por edad", "deps": "Horarios de salida y cuál elegir",
           "where": "Dónde reservar el catamarán a Isla Mujeres", "ferry": "¿Tour en catamarán o ferry a Isla Mujeres?",
           "weather": "Catamarán a Isla Mujeres con mal tiempo: qué pasa"},
}


def _t(rows, head):
    h = "".join(f'<th scope="col">{x}</th>' for x in head)
    b = "".join("<tr>" + "".join((f'<th scope="row">{c}</th>' if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tbl kv"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def _ul(xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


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
<h2>What happens in each case</h2>{_t([["The port closes for weather", "New date or 100% refund, your choice"], ["You cancel 24 h or more before", "100% refund to the same card"], ["You change date or departure 24 h or more before", "Free, subject to availability"], ["Less than 24 h before, or no-show", "No refund"]], ["", "What you get"])}
<h2>How to plan around the weather</h2>{_ul(["<b>Book Isla Mujeres early in your stay.</b> If the port closes, you still have days left for a new date.", "<b>Check the forecast 2 days before.</b> Cancelling or moving the date is free until 24 hours before your departure.", f"<b>Pick the departure that fits:</b> there are 5 a day ({', '.join(dep_short)}) and every one gives 2.5 hours on the island.", "<b>Refunds go back through Stripe</b> to the same card or wallet; banks usually show them in 5 to 10 business days."])}
<p>To cancel or change, email info@excursionscancun.net with your booking reference. The 24 hours count from when we receive your written request. Full <a href="{links['cancel']}">cancellation policy</a>.</p>""",
        "es": f"""<p class="hint">{UPD_W['es']}</p><p class="lead-d"><b>Si el catamarán sale o no lo decide Capitanía de Puerto.</b> Si cierra el puerto por clima, eliges <b>otra fecha o el reembolso completo</b> a tu tarjeta. Antes de eso, puedes cancelar gratis o cambiar fecha o salida hasta 24 horas antes. El tour cuesta ${adult} por adulto con recogida en tu hotel.</p>
<h2>Qué pasa en cada caso</h2>{_t([["Capitanía cierra el puerto por clima", "Otra fecha o reembolso del 100 %, tú eliges"], ["Cancelas con 24 h o más", "Reembolso del 100 % a la misma tarjeta"], ["Cambias fecha o salida con 24 h o más", "Gratis, según disponibilidad"], ["Menos de 24 h antes, o no te presentas", "Sin reembolso"]], ["", "Lo que recibes"])}
<h2>Cómo planear según el clima</h2>{_ul(["<b>Reserva Isla Mujeres al inicio de tu viaje.</b> Si cierran el puerto, todavía te quedan días para otra fecha.", "<b>Mira el pronóstico 2 días antes.</b> Cancelar o mover la fecha es gratis hasta 24 horas antes de tu salida.", f"<b>Elige la salida que te convenga:</b> hay 5 al día ({', '.join(dep_short)}) y todas dan 2.5 horas en la isla.", "<b>El reembolso vuelve por Stripe</b> a la misma tarjeta o billetera; el banco suele mostrarlo en 5 a 10 días hábiles."])}
<p>Para cancelar o cambiar, escribe a info@excursionscancun.net con tu número de reserva. Las 24 horas cuentan desde que recibimos tu solicitud por escrito. <a href="{links['cancel']}">Política de cancelación</a> completa.</p>""",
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
<h2>What to check before you pay (anywhere)</h2>{_ul(["Is hotel pickup included, and what time is it for your hotel?", "What exactly is included: open bar, lunch, snorkel gear, dock fee?", "What is not included (beach club entry, photos, tips)?", "Can you cancel free, and until when?", "Is the payment page a known processor (for example checkout.stripe.com) showing the same total?", "Is there a real company behind it, with a legal name and contact?"])}
<h2>How {brand} answers each point</h2>{_t([["Hotel pickup", "Included; your exact time shows before paying"], ["Included", "Catamaran, Privilege open bar, box lunch, 25-min snorkel with gear, 2.5 h on the island, bilingual host, dock fee"], ["Not included", "IXI beach club ($5, optional), photos, tips"], ["Cancellation", "Free up to 24 h before, 100% refund"], ["Payment", "Card on Stripe, USD, no cash"], ["Company", f"CASTILLO GLOBAL LLC (dba {brand})"]], ["Point", "Answer"])}
<p>Read the <a href="{links['cancel']}">cancellation policy</a> and <a href="{links['about']}">who we are</a>.</p>"""
        ferry = up + f"""<p class="lead-d"><b>The ferry is transport only; the catamaran tour is the whole day solved.</b> With the ferry you go on your own and pay food, drinks and activities on the island. The {brand} catamaran (${adult} per adult) includes hotel pickup, open bar, box lunch, a snorkel stop with gear and 2.5 hours free on the island.</p>
<h2>Side by side</h2>{_t([["Hotel pickup", "No, you get to the terminal", "Yes, included"], ["Drinks and lunch", "You pay on the island", "Open bar and box lunch included"], ["Snorkel", "You book and pay apart", "25-minute stop with gear"], ["Time on the island", "As long as you want", "2.5 hours free"], ["Schedule", "Many crossings a day", "5 departures a day"], ["Best for", "Free time, staying overnight", "A full, planned day with no extra costs"]], ["", "Ferry", "Catamaran tour"])}
<p>We do not list ferry prices because they change; check them on the ferry company's site. See <a href="{links['day']}">how the catamaran day goes</a> and the <a href="{links['price']}">price</a>.</p>"""
        return {"kids": (f"Isla Mujeres catamaran with kids: price by age (0–4 free) | {brand}", f"Kids 0–4 free, 5–11 ${child}, 12+ ${adult}. Family totals, snorkel age and tips for the Isla Mujeres catamaran from Cancún.", f"<h1>{NAME['en']['kids']}</h1>{kids}"),
                "deps": (f"Isla Mujeres catamaran departure times and pickup by area | {brand}", "5 departures a day from Punta Norte and Las Perlas, with the hotel pickup range by area for each one.", f"<h1>Isla Mujeres catamaran: {NAME['en']['deps'].lower()}</h1>{deps}"),
                "where": (f"Where to book the Isla Mujeres catamaran (what to check) | {brand}", f"What to check before booking the Isla Mujeres catamaran from Cancún: pickup, what is included, cancellation and payment. ${adult} per adult.", f"<h1>{NAME['en']['where']}</h1>{where}"),
                "ferry": (f"Isla Mujeres: catamaran tour or ferry? | {brand}", "Ferry vs catamaran tour to Isla Mujeres from Cancún: pickup, drinks, lunch, snorkel and time on the island compared.", f"<h1>{NAME['en']['ferry']}</h1>{ferry}"),
                "weather": (f"Isla Mujeres catamaran and bad weather: what happens | {brand}", "If the port authority closes the port, new date or full refund. Free cancellation and free date or departure change up to 24 h before. How to plan your Isla Mujeres day around the weather.", f"<h1>{NAME['en']['weather']}</h1>{weather}")}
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
<h2>Qué revisar antes de pagar (en cualquier sitio)</h2>{_ul(["¿Incluye recogida en el hotel y a qué hora pasa por el tuyo?", "¿Qué incluye exactamente: barra libre, comida, equipo de snorkel, cargo de muelle?", "¿Qué no incluye (club de playa, fotos, propinas)?", "¿Puedes cancelar gratis y hasta cuándo?", "¿La página de pago es de un procesador conocido (por ejemplo checkout.stripe.com) y muestra el mismo total?", "¿Hay una empresa real detrás, con razón social y contacto?"])}
<h2>Cómo responde {brand} a cada punto</h2>{_t([["Recogida en hotel", "Incluida; ves tu hora exacta antes de pagar"], ["Incluye", "Catamarán, barra libre Privilege, box lunch, snorkel de 25 min con equipo, 2.5 h en la isla, anfitrión bilingüe, cargo de muelle"], ["No incluye", "Club de playa IXI ($5, opcional), fotos, propinas"], ["Cancelación", "Gratis hasta 24 h antes, reembolso del 100 %"], ["Pago", "Tarjeta en Stripe, en dólares, sin efectivo"], ["Empresa", f"CASTILLO GLOBAL LLC (dba {brand})"]], ["Punto", "Respuesta"])}
<p>Lee la <a href="{links['cancel']}">política de cancelación</a> y <a href="{links['about']}">quiénes somos</a>.</p>"""
    ferry = up + f"""<p class="lead-d"><b>El ferry es solo transporte; el tour en catamarán es el día resuelto.</b> Con el ferry vas por tu cuenta y pagas comida, bebidas y actividades en la isla. El catamarán de {brand} (${adult} por adulto) incluye recogida en tu hotel, barra libre, box lunch, parada de snorkel con equipo y 2.5 horas libres en la isla.</p>
<h2>Comparación</h2>{_t([["Recogida en hotel", "No, llegas a la terminal", "Sí, incluida"], ["Bebidas y comida", "Pagas en la isla", "Barra libre y box lunch incluidos"], ["Snorkel", "Se reserva y paga aparte", "Parada de 25 minutos con equipo"], ["Tiempo en la isla", "El que quieras", "2.5 horas libres"], ["Horarios", "Muchos cruces al día", "5 salidas al día"], ["Ideal para", "Tiempo libre, quedarse a dormir", "Un día completo y planeado, sin gastos extra"]], ["", "Ferry", "Tour en catamarán"])}
<p>No publicamos precios del ferry porque cambian; revísalos en la web de la naviera. Mira <a href="{links['day']}">cómo es el día en catamarán</a> y el <a href="{links['price']}">precio</a>.</p>"""
    return {"kids": (f"Catamarán a Isla Mujeres con niños: precio por edad (0 a 4 gratis) | {brand}", f"Niños de 0 a 4 gratis, de 5 a 11 ${child}, 12+ ${adult}. Totales por familia, edad para snorkel y consejos para el catamarán a Isla Mujeres desde Cancún.", f"<h1>{NAME['es']['kids']}</h1>{kids}"),
            "deps": (f"Horarios del catamarán a Isla Mujeres y recogida por zona | {brand}", "5 salidas al día desde Punta Norte y Las Perlas, con el rango de recogida por zona para cada una.", f"<h1>Catamarán a Isla Mujeres: {NAME['es']['deps'].lower()}</h1>{deps}"),
            "where": (f"Dónde reservar el catamarán a Isla Mujeres (qué revisar) | {brand}", f"Qué revisar antes de reservar el catamarán a Isla Mujeres desde Cancún: recogida, qué incluye, cancelación y pago. ${adult} por adulto.", f"<h1>{NAME['es']['where']}</h1>{where}"),
            "ferry": (f"Isla Mujeres: ¿tour en catamarán o ferry? | {brand}", "Ferry o tour en catamarán a Isla Mujeres desde Cancún: recogida, bebidas, comida, snorkel y tiempo en la isla comparados.", f"<h1>{NAME['es']['ferry']}</h1>{ferry}"),
            "weather": (f"Catamarán a Isla Mujeres con mal tiempo: qué pasa | {brand}", "Si Capitanía de Puerto cierra el puerto, otra fecha o reembolso completo. Cancelación y cambio de fecha o salida gratis hasta 24 h antes. Cómo planear tu día en Isla Mujeres según el clima.", f"<h1>{NAME['es']['weather']}</h1>{weather}")}
