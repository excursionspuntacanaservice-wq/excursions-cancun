"""Páginas "Catamarán a Isla Mujeres desde <país>" (8-dic-2026), port de Punta Cana PR #254.
En PC, es/isla-saona-desde-argentina.html sale en posición 5,6 en Google sin ningún enlace interno.
Solo hechos de facts.json: $99 adulto (12+), $69 niños 5–11, 0–4 gratis; recogida, barra libre, box lunch,
snorkel e impuesto de muelle incluidos; reserva hasta 2 h antes; cancelación gratis 24 h; Stripe en USD.
Cada país es una página distinta: sin hreflang (se quitan en site.py).
"""

UPD = {"en": "Updated December 8, 2026", "es": "Actualizado el 8 de diciembre de 2026"}

# (archivo, país, moneda de la tarjeta; None = dólar, sin conversión)
ES = [
    ("catamaran-isla-mujeres-desde-mexico.html", "México", "pesos mexicanos"),
    ("catamaran-isla-mujeres-desde-argentina.html", "Argentina", "pesos argentinos"),
    ("catamaran-isla-mujeres-desde-colombia.html", "Colombia", "pesos colombianos"),
    ("catamaran-isla-mujeres-desde-chile.html", "Chile", "pesos chilenos"),
    ("catamaran-isla-mujeres-desde-peru.html", "Perú", "soles"),
    ("catamaran-isla-mujeres-desde-espana.html", "España", "euros"),
]
EN = [
    ("isla-mujeres-catamaran-for-us-travelers.html", "the United States", None),
    ("isla-mujeres-catamaran-for-canadian-travelers.html", "Canada", "Canadian dollars"),
    ("isla-mujeres-catamaran-for-uk-travelers.html", "the UK", "pounds"),
]
HUB_H = {"en": "Book Isla Mujeres from your country", "es": "Reservar Isla Mujeres desde tu país"}


def name(lang, c):
    return (f"Isla Mujeres catamaran for travelers from {c}" if lang == "en" else f"Catamarán a Isla Mujeres desde {c}")


def pages(lang, adult, child, whatsapp):
    """Devuelve [(archivo, title, desc, body, faq, crumb, kick, final)]."""
    fam = 2 * adult + child
    out = []
    if lang == "es":
        for fn, c, cur in ES:
            conv = (f"Tu banco convierte el monto a {cur} y, según tu banco, puede sumar impuestos o comisiones por compras en el exterior."
                    if c != "México" else "Tu banco convierte el monto a pesos y, según tu banco, puede cobrar una comisión por compra en moneda extranjera.")
            title = f"Catamarán a Isla Mujeres desde {c}: precio en dólares, pago con tarjeta y recogida"
            desc = f"¿Viajas desde {c} a Cancún? Catamarán a Isla Mujeres a ${adult} por adulto con recogida en tu hotel, barra libre, box lunch, snorkel e impuesto de muelle incluidos. Pago con tarjeta en dólares y cancelación gratis 24 h."
            body = (f"<h1>Catamarán a Isla Mujeres desde {c}: reserva desde casa y paga en dólares</h1><p class=\"hint\">{UPD['es']}</p>"
                    f"<p class=\"lead-d\">Si viajas desde {c} a Cancún, puedes dejar el catamarán a Isla Mujeres reservado antes de salir. Cuesta <b>${adult} por adulto</b> con recogida en tu hotel, barra libre a bordo, box lunch, 25 minutos de snorkel con equipo e impuesto de muelle incluidos. Pagas en línea con tarjeta, en dólares, y cancelas gratis hasta 24 horas antes.</p>"
                    f"<h2>Cómo reservar desde {c}, en 3 pasos</h2><ol><li>Eliges fecha, hora de salida y cuántos van (adultos y niños).</li><li>Escribes tu hotel o la dirección de tu Airbnb en Cancún y tu correo.</li><li>Pagas con tarjeta, Apple Pay o Google Pay en la página segura de Stripe. El ticket con tu hora de recogida te llega por correo.</li></ol>"
                    f"<h2>Precio en dólares</h2><div class=\"tbl kv\"><table><tr><td>Adulto (12 años o más)</td><td><b>${adult}</b></td></tr><tr><td>Niños de 5 a 11 años</td><td><b>${child}</b></td></tr><tr><td>Niños de 0 a 4 años</td><td><b>Gratis</b></td></tr></table></div>"
                    f"<p>Ejemplo: 2 adultos y un niño de 8 años pagan ${fam} en total, sin cargos extra de nuestra parte. El impuesto de muelle ya está incluido.</p>"
                    f"<h2>Pagar con tarjeta de {c}</h2><p>Funciona cualquier tarjeta de crédito o débito habilitada para compras internacionales. El cobro es en dólares estadounidenses y lo procesa Stripe; nosotros no vemos ni guardamos los datos de tu tarjeta. {conv} Si el pago es rechazado, lo más común es que la tarjeta no tenga habilitadas las compras internacionales: se activan desde la app del banco y vuelves a intentar.</p>"
                    f"<h2>Si cambian tus vuelos</h2><p>Cancelas gratis hasta 24 horas antes del tour y te devolvemos el total. Si la Capitanía de Puerto cierra el puerto por mal tiempo, eliges otra fecha o el reembolso completo.</p>"
                    f"<h2>Qué incluye</h2><ul class=\"chk\"><li>Recogida y regreso a tu hotel</li><li>Catamarán con barra libre</li><li>Box lunch</li><li>25 minutos de snorkel con equipo</li><li>2.5 horas libres en Isla Mujeres</li><li>Anfitrión bilingüe e impuesto de muelle</li></ul><p>No incluye: entrada al club de playa IXI ($5, opcional), fotos ni propinas.</p>")
            faq = [(f"¿Puedo pagar con una tarjeta de {c}?", f"Sí, con cualquier tarjeta de crédito o débito habilitada para compras internacionales, o con Apple Pay o Google Pay. El cobro se hace en dólares estadounidenses (USD) en una página segura de Stripe. {conv}"),
                   (f"¿Puedo reservar desde {c} antes de viajar?", "Sí. Puedes reservar con semanas o meses de anticipación. Eliges fecha y salida, pagas en línea y el ticket te llega por correo."),
                   ("¿Cuánto pagan los niños?", f"De 0 a 4 años no pagan. De 5 a 11 años pagan ${child}. Desde los 12 años pagan precio de adulto (${adult})."),
                   ("¿Hasta cuándo puedo reservar?", "En línea, hasta 2 horas antes de tu salida.")]
            wa = f"https://wa.me/{whatsapp}?text=" + f"Hola, viajo desde {c} y quiero reservar el catamarán a Isla Mujeres.".replace(" ", "%20").replace(",", "%2C")
            final = (f"¿Viajas pronto desde {c}?", "Ves tu hora de recogida y el total antes de pagar. Cancelación gratis hasta 24 h antes.", f"Reservar Isla Mujeres · ${adult}", wa, "Escríbenos por WhatsApp")
            out.append((fn, title, desc, body, faq, f"Desde {c}", f"Isla Mujeres · viajeros de {c}", final))
    else:
        for fn, c, cur in EN:
            conv = ("The charge is in US dollars, so there is no currency conversion." if cur is None
                    else f"Your bank converts it to {cur} and, depending on your card, may add a foreign transaction fee.")
            short = c.replace("the ", "")
            title = f"Isla Mujeres catamaran for travelers from {c}: price, card payment and pickup"
            desc = f"Traveling from {c} to Cancún? The Isla Mujeres catamaran is ${adult} per adult with hotel pickup, open bar, box lunch, snorkel and the dock fee included. Pay by card in USD, free cancellation 24 h."
            body = (f"<h1>Isla Mujeres catamaran from {c}: book from home, pay in US dollars</h1><p class=\"hint\">{UPD['en']}</p>"
                    f"<p class=\"lead-d\">If you are flying from {c} to Cancún, you can have the Isla Mujeres catamaran booked before you leave. It costs <b>${adult} per adult</b> with hotel pickup, open bar on board, box lunch, a 25-minute snorkel stop with gear and the dock fee included. You pay online by card, in US dollars, and cancel free up to 24 hours before.</p>"
                    f"<h2>How to book from {c}, in 3 steps</h2><ol><li>Pick your date, departure time and how many people (adults and kids).</li><li>Enter your hotel or Airbnb address in Cancún and your email.</li><li>Pay by card, Apple Pay or Google Pay on Stripe's secure page. Your ticket with your pickup time arrives by email.</li></ol>"
                    f"<h2>Price in US dollars</h2><div class=\"tbl kv\"><table><tr><td>Adult (12 and older)</td><td><b>${adult}</b></td></tr><tr><td>Kids 5 to 11</td><td><b>${child}</b></td></tr><tr><td>Kids 0 to 4</td><td><b>Free</b></td></tr></table></div>"
                    f"<p>Example: 2 adults and an 8-year-old pay ${fam} in total, with no extra fees from us. The dock fee is already included.</p>"
                    f"<h2>Paying with a card from {short}</h2><p>Any credit or debit card enabled for international purchases works, plus Apple Pay and Google Pay. The charge is processed by Stripe; we never see or store your card details. {conv} If a payment is declined, the usual reason is that the card blocks international purchases: turn them on in your bank app and try again.</p>"
                    f"<h2>If your flights change</h2><p>Cancel free up to 24 hours before the tour for a full refund. If the Port Authority closes the port for weather, you choose a new date or a full refund.</p>"
                    f"<h2>What's included</h2><ul class=\"chk\"><li>Hotel pickup and drop-off</li><li>Catamaran with open bar</li><li>Box lunch</li><li>25-minute snorkel stop with gear</li><li>2.5 hours free on Isla Mujeres</li><li>Bilingual host and dock fee</li></ul><p>Not included: IXI beach club entry ($5, optional), photos and tips.</p>")
            faq = [(f"Can I pay with a card from {short}?", f"Yes, with any credit or debit card enabled for international purchases, or Apple Pay / Google Pay. The charge is in US dollars (USD) on a secure Stripe page. {conv}"),
                   (f"Can I book from {short} before my trip?", "Yes. You can book weeks or months ahead. Pick your date and departure, pay online and your ticket arrives by email."),
                   ("How much do kids pay?", f"Kids 0 to 4 go free. Kids 5 to 11 pay ${child}. From age 12 they pay the adult price (${adult})."),
                   ("How late can I book?", "Online, up to 2 hours before your departure.")]
            wa = f"https://wa.me/{whatsapp}?text=" + f"Hi, I am traveling from {short} and want to book the Isla Mujeres catamaran.".replace(" ", "%20").replace(",", "%2C")
            final = (f"Flying from {short} soon?", "You see your pickup time and the total before paying. Free cancellation up to 24 h before.", f"Book Isla Mujeres · ${adult}", wa, "Message us on WhatsApp")
            out.append((fn, title, desc, body, faq, f"From {short}", f"Isla Mujeres · travelers from {short}", final))
    return out


def hub(lang):
    rows = ES if lang == "es" else EN
    return f'<h2>{HUB_H[lang]}</h2><ul class="art-links">' + "".join(f'<li><a href="{fn}">{name(lang, c)}</a></li>' for fn, c, _ in rows) + "</ul>"
