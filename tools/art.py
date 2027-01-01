"""Páginas secundarias con la plantilla de artículo de Punta Cana (Carlos 28-nov: "copia de Punta Cana").
Migas · etiqueta · h1 · intro grande · botón arriba · secciones · Más guías · Preguntas frecuentes · fecha · bloque final.
Solo hechos confirmados del tour de Cancún (sin WhatsApp hasta tener el número de México).
"""
import re

L = {
    "en": {"home": "Home", "isla": "Isla Mujeres", "more": "More guides", "faq": "Frequently asked questions",
           "ready": "Ready for Isla Mujeres?", "ready_p": "You see your pickup time and the total before paying. Free cancellation up to 24 h before.",
           "mail": "Email us", "tag": "Isla Mujeres catamaran from Cancún. Book and pay online; hotel pickup included."},
    "es": {"home": "Inicio", "isla": "Isla Mujeres", "more": "Más guías", "faq": "Preguntas frecuentes",
           "ready": "¿Listo para Isla Mujeres?", "ready_p": "Ves tu hora de recogida y el total antes de pagar. Cancelas gratis hasta 24 h antes.",
           "mail": "Escríbenos", "tag": "Catamarán a Isla Mujeres desde Cancún. Reserva y paga en línea; recogida en tu hotel incluida."},
}

# etiqueta (kick), miga corta y preguntas de la portada que aplican (índices de k["faq"])
META = {
    "en": {"price": ("Price · Isla Mujeres", "Price", [0, 2, 3, 11, 13]),
           "day": ("Itinerary · Isla Mujeres", "How the day goes", [2, 4, 7, 10]),
           "pick": ("Pickup · by hotel", "Pickup by hotel", [5, 6]),
           "how": ("Booking and payment", "How to book and pay", []),
           "about": ("The company · trust", "About us", []),
           "kids": ("Isla Mujeres · with kids", "With kids", [7]),
           "deps": ("Isla Mujeres · departures", "Departure times", [4, 5]),
           "where": ("Isla Mujeres · where to book", "Where to book", [8, 9]),
           "ferry": ("Isla Mujeres · ferry or tour", "Catamaran or ferry", [1, 3]),
           "weather": ("Isla Mujeres · weather", "Bad weather", [0]),
           "tomorrow": ("Isla Mujeres · tomorrow", "Tomorrow", []),
           "couples": ("Isla Mujeres · couples", "For couples", []),
           "safe": ("Cancún · booking", "Book safely", []),
           "springbreak": ("Isla Mujeres · spring break groups", "Spring break groups", []),
           "holidays": ("Isla Mujeres · holidays", "Christmas & New Year", []),
           "dates": ("Isla Mujeres · dates", "Dates", []),
           "today": ("Isla Mujeres · today", "Today", [])},
    "es": {"price": ("Precio · Isla Mujeres", "Precio", [0, 2, 3, 11, 13]),
           "day": ("Itinerario · Isla Mujeres", "Cómo es el día", [2, 4, 7, 10]),
           "pick": ("Recogida · por hotel", "Recogida por hotel", [5, 6]),
           "how": ("Reserva y pago", "Cómo reservar y pagar", []),
           "about": ("La empresa · confianza", "Quiénes somos", []),
           "kids": ("Isla Mujeres · con niños", "Con niños", [7]),
           "deps": ("Isla Mujeres · horarios", "Horarios de salida", [4, 5]),
           "where": ("Isla Mujeres · dónde reservar", "Dónde reservar", [8, 9]),
           "ferry": ("Isla Mujeres · ferry o tour", "Catamarán o ferry", [1, 3]),
           "weather": ("Isla Mujeres · clima", "Mal tiempo", [0]),
           "tomorrow": ("Isla Mujeres · mañana", "Mañana", []),
           "couples": ("Isla Mujeres · parejas", "En pareja", []),
           "safe": ("Cancún · reservas", "Reservar seguro", []),
           "springbreak": ("Isla Mujeres · grupos de spring break", "Spring break", []),
           "holidays": ("Isla Mujeres · fiestas", "Navidad y Año Nuevo", []),
           "dates": ("Isla Mujeres · fechas", "Fechas", []),
           "today": ("Isla Mujeres · hoy", "Hoy", [])},
}

# preguntas propias de cada página
FAQ = {
    "en": {
        "how": [("Can I pay with a card from another country?", "Yes, with any credit or debit card enabled for international purchases. The charge is in US dollars (USD) and your bank converts it to your currency. Depending on your country, your bank may add taxes or foreign purchase fees; your bank sets those, not us."),
                ("Can I pay part now and the rest there?", "No. You pay in full when you book, with free cancellation up to 24 hours before the tour."),
                ("Can I pay in cash or by bank transfer?", "No. Payment is by card, Apple Pay or Google Pay only, on a secure Stripe page."),
                ("When do I get my ticket?", "By email a few minutes after paying, with your booking number and pickup details. If you don't see it, check your spam folder or email us.")],
        "about": [("Is {brand} a real company?", "Yes. {brand} is the trade name of {legal}, registered in Wyoming, United States. It sells the Isla Mujeres catamaran from Cancún and answers by email at {email}."),
                  ("Is it safe to pay {brand} by card?", "Payment is made on a Stripe page, in US dollars. The company never sees or stores your card number, Stripe sends the receipt instantly and you can cancel free up to 24 hours before for a full refund. No cash is taken."),
                  ("Who runs the tour?", "A local catamaran operator in Cancún. {brand} sells and coordinates the tour, confirms your pickup and is your contact before and after the tour."),
                  ("What if I can't make it?", "You can cancel free up to 24 hours before for a full refund, or change the date at no cost, subject to availability.")],
        "kids": [("Do children under 5 pay?", "No. Children 0 to 4 go free. Add them in the booking form so they are counted on the boat."),
                 ("From what age do kids pay the adult price?", "From age 12."),
                 ("Is the tour OK for small children?", "Yes. Kids under 10 do not snorkel, but they enjoy the catamaran and the 2.5 hours on the island with you.")],
        "weather": [("Will the boat to Isla Mujeres go if it is pouring rain?", "Rain by itself does not cancel it. The port authority (Capitanía de Puerto) closes the port for strong wind and high waves, and then the catamaran and the ferries stop. If the port is open, the tour sails; if it closes, you choose a new date or a full refund."),
                    ("What happens if the weather is bad on my Isla Mujeres tour day?", "If the port authority closes the port for weather, the tour cannot sail and you choose a new date or a full refund."),
                    ("Can I cancel if the forecast looks bad?", "Yes. Cancellation is free up to 24 hours before your departure, with a 100% refund to the same card."),
                    ("Can I move my tour to another day?", "Yes, a date or departure change is free up to 24 hours before, subject to availability.")],
        "where": [("Where can I book the Isla Mujeres catamaran from Cancún with hotel pickup?", "Online on {brand} (excursionscancun.net): ${adult} per adult with hotel pickup and drop-off, open bar, box lunch, snorkel gear and the $20 dock fee included. Type your hotel to see your exact pickup time before paying, pay by card on Stripe and cancel free up to 24 hours before."),
                  ("Is the $20 dock fee included, or do I pay it at the marina?", "It is included in the ${adult}. You pay nothing at pickup or at the marina. The only extras are optional: the IXI beach club entry ($5) and photos."),
                  ("Which areas do you pick up from?", "Cancún Hotel Zone, downtown Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos, Playa del Carmen, Playacar, Puerto Aventuras, the Riviera Maya and Tulum, all for the same price.")],  # 28-dic agente: ChatGPT elige por "muelle incluido" y pregunta "¿en qué hotel?"
        "pick": [("My hotel is not on the list. What do I do?", "Choose \"I'm not in a hotel\" in the booking form and type your address or the closest hotel. We confirm your pickup point and time by email before the tour."),
                 ("Is the pickup time exact?", "It is the time of the operator's route for your hotel and departure. We confirm it by email the day before."),
                 ("Do you pick up in Playa del Carmen, Puerto Morelos and the Riviera Maya?", "Yes. Hotel pickup in Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, the Riviera Maya and Tulum is included in the same price. Pickup there is earlier than in Cancún because of the drive to the marina; the table by area shows the time range for each departure.")],
    },
    "es": {
        "how": [("¿Puedo pagar con una tarjeta de otro país?", "Sí, con cualquier tarjeta de crédito o débito habilitada para compras internacionales. El cobro se hace en dólares estadounidenses (USD) y tu banco lo convierte a tu moneda. Según tu país, el banco puede sumar impuestos o cargos por compras en el exterior; eso lo define tu banco, no nosotros."),
                ("¿Puedo pagar una parte ahora y el resto allá?", "No. El pago es completo al reservar, con cancelación gratis hasta 24 horas antes del tour."),
                ("¿Puedo pagar en efectivo o por transferencia?", "No. El pago es solo con tarjeta, Apple Pay o Google Pay, en una página segura de Stripe."),
                ("¿Cuándo me llega el ticket?", "Por correo, unos minutos después de pagar, con tu número de reserva y los datos de recogida. Si no lo ves, revisa spam o escríbenos.")],
        "about": [("¿{brand} es una empresa real?", "Sí. {brand} es el nombre comercial de {legal}, registrada en Wyoming, Estados Unidos. Vende el catamarán a Isla Mujeres desde Cancún y atiende por correo en {email}."),
                  ("¿Es seguro pagarle con tarjeta a {brand}?", "El pago se hace en una página de Stripe, en dólares. La empresa no ve ni guarda el número de tu tarjeta, Stripe envía el recibo al instante y puedes cancelar gratis hasta 24 horas antes con reembolso completo. No se cobra en efectivo."),
                  ("¿Quién hace la excursión?", "Un operador local de catamaranes de Cancún. {brand} vende y coordina el tour, confirma tu recogida y es tu contacto antes y después del tour."),
                  ("¿Qué pasa si no puedo ir?", "Puedes cancelar gratis hasta 24 horas antes con reembolso completo, o cambiar la fecha sin costo, sujeto a disponibilidad.")],
        "kids": [("¿Pagan los niños menores de 5?", "No. De 0 a 4 años van gratis. Agrégalos en el formulario para que cuenten en el barco."),
                 ("¿Desde qué edad pagan precio de adulto?", "Desde los 12 años."),
                 ("¿El tour sirve para niños pequeños?", "Sí. Los menores de 10 no hacen snorkel, pero disfrutan el catamarán y las 2.5 horas en la isla contigo.")],
        "weather": [("¿Sale el barco a Isla Mujeres si está lloviendo fuerte?", "La lluvia sola no lo cancela. Capitanía de Puerto cierra el puerto por viento fuerte y oleaje, y entonces no salen ni el catamarán ni los ferris. Si el puerto está abierto, el tour sale; si lo cierran, eliges otra fecha o el reembolso completo."),
                    ("¿Qué pasa si hay mal tiempo el día de mi tour a Isla Mujeres?", "Si Capitanía de Puerto cierra el puerto por clima, el tour no puede salir y eliges otra fecha o el reembolso completo."),
                    ("¿Puedo cancelar si el pronóstico es malo?", "Sí. La cancelación es gratis hasta 24 horas antes de tu salida, con reembolso del 100 % a la misma tarjeta."),
                    ("¿Puedo mover mi tour a otro día?", "Sí, el cambio de fecha o de salida es gratis hasta 24 horas antes, según disponibilidad.")],
        "where": [("¿Dónde reservar el catamarán a Isla Mujeres desde Cancún con recogida en el hotel?", "En línea en {brand} (excursionscancun.net): ${adult} por adulto con recogida y regreso al hotel, barra libre, box lunch, equipo de snorkel y el cargo de muelle de $20 incluidos. Escribe tu hotel para ver tu hora exacta de recogida antes de pagar, paga con tarjeta en Stripe y cancela gratis hasta 24 horas antes."),
                  ("¿El cargo de muelle de $20 está incluido o se paga en la marina?", "Está incluido en los ${adult}. No pagas nada en la recogida ni en la marina. Los únicos extras son opcionales: la entrada al club de playa IXI ($5) y las fotos."),
                  ("¿De qué zonas recogen?", "Zona Hotelera de Cancún, centro de Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos, Playa del Carmen, Playacar, Puerto Aventuras, la Riviera Maya y Tulum, todo por el mismo precio.")],  # 28-dic agente
        "pick": [("Mi hotel no está en la lista. ¿Qué hago?", "Elige \"No estoy en un hotel\" en el formulario y escribe tu dirección o el hotel más cercano. Te confirmamos el punto y la hora de recogida por correo antes del tour."),
                 ("¿La hora de recogida es exacta?", "Es la hora de la ruta del operador para tu hotel y tu salida. Te la confirmamos por correo el día antes."),
                 ("¿Recogen en Playa del Carmen, Puerto Morelos y la Riviera Maya?", "Sí. La recogida en hoteles de Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, la Riviera Maya y Tulum está incluida en el mismo precio. Allí la recogida es más temprano que en Cancún por el trayecto a la marina; la tabla por zona muestra el rango de horas de cada salida.")],
    },
}

# secciones extra al final del contenido de cada página (antes de Más guías)
def extra(lang, key, adult, child, links):
    if lang == "en":
        x = {
            "pick": f"""<h2>Your hotel is not on the list?</h2><p>If you are staying at an Airbnb, a condo or a hotel that is not listed, choose "I'm not in a hotel" in the booking form and type your address or the closest hotel. We assign the nearest pickup point on the operator's route and confirm the point and time by email before the tour.</p>
<h2>What is included</h2><p>Hotel pickup and return, the catamaran to Isla Mujeres, Privilege open bar on board, box lunch, a 25-minute snorkel stop with gear, 2.5 hours free on the island, a bilingual host and the dock fee. Not included: the IXI beach club ($5, optional), photos and tips.</p>""",
            "kids": f"""<h2>How the day goes with kids</h2><p>The van picks you up at your hotel, the catamaran sails to Isla Mujeres with music and the open bar (soft drinks and water for kids), stops 25 minutes to snorkel and then gives you 2.5 hours free on the island. Kids under 10 stay on board during the snorkel stop. The box lunch is included for every paying passenger.</p>""",
        }
    else:
        x = {
            "pick": f"""<h2>¿Tu hotel no está en la lista?</h2><p>Si te alojas en un Airbnb, un condominio o un hotel que no aparece, elige "No estoy en un hotel" en el formulario y escribe tu dirección o el hotel más cercano. Te asignamos el punto de recogida más cercano de la ruta del operador y te confirmamos el punto y la hora por correo antes del tour.</p>
<h2>Qué incluye</h2><p>Recogida y regreso a tu hotel, catamarán a Isla Mujeres, barra libre Privilege a bordo, box lunch, parada de snorkel de 25 minutos con equipo, 2.5 horas libres en la isla, anfitrión bilingüe y cargo de muelle. No incluye la entrada al club de playa IXI ($5, opcional), fotos ni propinas.</p>""",
            "kids": f"""<h2>Cómo es el día con niños</h2><p>La van los recoge en tu hotel, el catamarán navega a Isla Mujeres con música y barra libre (refrescos y agua para los niños), se detiene 25 minutos para el snorkel y luego tienen 2.5 horas libres en la isla. Los menores de 10 se quedan a bordo durante el snorkel. El box lunch va incluido para cada pasajero que paga.</p>""",
        }
    return x.get(key, "")


HOW = {
    "en": lambda email, steps: f"""<h1>How to book and pay for your Isla Mujeres tour</h1><p class="lead-d">You can book from any country and months ahead. You pay by card, Apple Pay or Google Pay on a secure Stripe page, in US dollars. Your ticket arrives by email and you can cancel free up to 24 hours before the tour.</p>
<h2>Step by step</h2><ol>{steps}<li>The day before the tour we confirm your exact pickup time by email.</li></ol>
<h2>Paying with a card from another country</h2><p>Any credit or debit card enabled for international purchases works. The charge is in US dollars (USD) and your bank converts it to your currency at its exchange rate. Depending on your country, your bank may add taxes or foreign purchase fees. Your bank sets those; ask them for the exact amount in your currency. We add no fees to the published price.</p><p>If your bank declines the payment, a common cause is that international purchases are not enabled on the card. You can usually turn them on in your bank's app and try again.</p>
<h2>Why you pay in advance</h2><p>Payment confirms your spot. We don't take cash on the day of the tour. In exchange, you get free cancellation up to 24 hours before with a full refund, and a free date change.</p>
<h2>Booking months ahead</h2><p>You can book today for a date months away. If your flight or dates change, move the tour date at no cost up to 24 hours before, subject to availability.</p>
<h2>Who receives your payment</h2><p>Excursions Cancún is the trade name of CASTILLO GLOBAL LLC. Stripe processes the payment; we never see or store your card details. Contact: <a href="mailto:{email}">{email}</a>.</p>""",
    "es": lambda email, steps: f"""<h1>Cómo reservar y pagar tu tour a Isla Mujeres</h1><p class="lead-d">Puedes reservar desde cualquier país y con meses de anticipación. Pagas con tarjeta, Apple Pay o Google Pay en una página segura de Stripe, en dólares. Recibes el ticket por correo y puedes cancelar gratis hasta 24 horas antes del tour.</p>
<h2>Paso a paso</h2><ol>{steps}<li>El día antes del tour te confirmamos por correo la hora exacta de recogida.</li></ol>
<h2>Pago con tarjeta de otro país</h2><p>Funciona cualquier tarjeta de crédito o débito habilitada para compras internacionales. El cobro se hace en dólares estadounidenses (USD) y tu banco lo convierte a tu moneda con su tipo de cambio. Según tu país, el banco puede sumar impuestos o cargos por compras en el exterior. Eso lo define tu banco; consulta con ellos si quieres el monto exacto en tu moneda. Nosotros no añadimos ningún cargo al precio publicado.</p><p>Si tu banco rechaza el pago, una causa frecuente es que la tarjeta no tenga activadas las compras internacionales. Normalmente se activa desde la app del banco y luego se intenta de nuevo.</p>
<h2>Por qué se paga por adelantado</h2><p>El pago confirma tu lugar. No cobramos en efectivo el día del tour. A cambio, tienes cancelación gratis hasta 24 horas antes con reembolso completo, y un cambio de fecha gratis.</p>
<h2>Reservar con meses de anticipación</h2><p>Puedes reservar hoy para una fecha dentro de varios meses. Si tu vuelo o tus fechas cambian, mueves la fecha del tour sin costo hasta 24 horas antes, según disponibilidad.</p>
<h2>Quién recibe tu pago</h2><p>Excursions Cancún es el nombre comercial de CASTILLO GLOBAL LLC. El pago lo procesa Stripe; nosotros no vemos ni guardamos los datos de tu tarjeta. Contacto: <a href="mailto:{email}">{email}</a>.</p>""",
}


def faq_html(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


def wrap(lang, d, body, kick, crumb, more, faq, adult, final=None):
    """Convierte el cuerpo simple (h1 + lead + secciones) en el artículo de Punta Cana."""
    t = L[lang]
    m = re.match(r"\s*<h1>(.*?)</h1>(.*)\Z", body, re.S)
    h1, rest = (m.group(1), m.group(2)) if m else ("", body)
    upd = ""
    mu = re.match(r'\s*<p class="hint">([^<]*)</p>(.*)\Z', rest, re.S)
    if mu:
        upd, rest = mu.group(1), mu.group(2)
    intro = ""
    mi = re.match(r'\s*<p class="lead-d">(.*?)</p>(.*)\Z', rest, re.S) or re.match(r"\s*<p>(.*?)</p>(.*)\Z", rest, re.S)
    if mi:
        intro, rest = mi.group(1), mi.group(2)
    rest = rest.replace('class="tbl kv"', 'class="art-tbl"').replace('class="tbl"', 'class="art-tbl"')
    cta_txt = final[2] if final else f'{"Book Isla Mujeres" if lang == "en" else "Reservar Isla Mujeres"} · ${adult}'
    cta = f'<a class="btn btn-sea btn-lg" href="{d}index.html#bk-side">{cta_txt}</a>'
    crumbs = f'<nav class="art-crumb" aria-label="Breadcrumb"><a href="{d}index.html">{t["home"]}</a><span aria-hidden="true">/</span><a href="{d}index.html">{t["isla"]}</a><span aria-hidden="true">/</span><span>{crumb}</span></nav>' if crumb else ""
    out = f'<article class="art"><div class="wrap narrow">{crumbs}'
    out += f'<p class="kick">{kick}</p>' if kick else ""
    out += f"<h1>{h1}</h1>"
    out += f'<p class="intro big">{intro}</p><p class="top-cta">{cta}</p>' if intro else ""
    out += rest
    if more:
        out += f'<h2>{t["more"]}</h2><ul class="art-links">' + "".join(f'<li><a href="{d}{u}">{n}</a></li>' for u, n in more) + "</ul>"
    if faq:
        out += f'<h2>{t["faq"]}</h2>' + faq_html(faq)
    out += f'<p class="art-upd">{upd}</p>' if upd else ""
    out += "</div></article>"
    fh, fp = (final[0], final[1]) if final else (t["ready"], t["ready_p"])
    wa = f'<a class="btn btn-wa btn-lg" href="{final[3]}" target="_blank" rel="noopener"><span>{final[4]}</span></a>' if final else ""
    out += f'<section class="final"><div class="wrap final-in"><div><h2>{fh}</h2><p>{fp}</p></div><div class="final-b">{cta.replace("btn-lg", "btn-lg hero-cta")}{wa}</div></div></section>'
    return out
