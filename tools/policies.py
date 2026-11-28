"""Políticas de Excursions Cancún (EN/ES): términos, cancelación y reembolso, privacidad y quiénes somos.
Basadas en las de Excursions Punta Cana, adaptadas a Cancún y solo con hechos confirmados.
"""
ADDR = "30 N Gould St Ste 100, Sheridan, WY 82801, USA"
UPDATED = {"en": "Last updated: November 28, 2026", "es": "Última actualización: 28 de noviembre de 2026"}

SLUG = {
    "en": {"terms": "terms.html", "cancel": "cancellation-and-refunds.html", "privacy": "privacy.html", "about": "about-us.html"},
    "es": {"terms": "terminos.html", "cancel": "cancelacion-y-reembolsos.html", "privacy": "privacidad.html", "about": "quienes-somos.html"},
}
NAME = {
    "en": {"terms": "Terms of service", "cancel": "Cancellation and refund policy", "privacy": "Privacy policy", "about": "About us and contact"},
    "es": {"terms": "Términos de servicio", "cancel": "Política de cancelación y reembolso", "privacy": "Política de privacidad", "about": "Quiénes somos y contacto"},
}


def _sec(items):
    out = ""
    for h, body in items:
        out += f"<h2>{h}</h2>"
        for b in body:
            out += b if b.startswith("<") else f"<p>{b}</p>"
    return out


def _ul(xs):
    # como Punta Cana: viñetas con la etiqueta en negrita ("Datos de contacto: ...")
    def li(x):
        a, sep, b = x.partition(": ")
        return f"<li><b>{a}:</b> {b}</li>" if sep and len(a) < 40 and "<" not in a else f"<li>{x}</li>"
    return "<ul>" + "".join(li(x) for x in xs) + "</ul>"


def pages(lang, brand, legal, email, adult, child, link):
    """link(key) -> href relativo a otra política. Devuelve {key: (title, desc, body_html)}."""
    m = f'<a href="mailto:{email}">{email}</a>'
    L = {k: f'<a href="{link(k)}">{NAME[lang][k].lower() if lang == "en" else NAME[lang][k].lower()}</a>' for k in SLUG[lang]}
    up = f'<p class="hint">{UPDATED[lang]}</p>'
    if lang == "en":
        cancel = up + f"""<p class="lead-d"><b>Summary:</b> every booking is paid in full online. Cancel free up to 24 hours before your departure for a 100% refund to the same card. Less than 24 hours or no-show: no refund. If the tour cannot run (for example, the port authority closes the port for weather), you choose a new date or a full refund.</p>""" + _sec([
            ("1. Payment", ["All tours are 100% prepaid by credit or debit card, Apple Pay or Google Pay on a secure Stripe page, in US dollars. Your spot is confirmed only once payment is received. We never take cash or bank transfers."]),
            ("2. If you cancel", ['<div class="tbl kv"><table><thead><tr><th scope="col">When you cancel</th><th scope="col">Refund</th></tr></thead><tbody><tr><td>24 hours or more before your departure time</td><td><b>100% of what you paid</b></td></tr><tr><td>Less than 24 hours before</td><td>No refund</td></tr><tr><td>No-show or late for pickup / check-in</td><td>No refund</td></tr></tbody></table></div>',
                                  f"To cancel, email {m} with your booking reference. The 24 hours are counted from the time we receive your written request and your departure time on the ticket."]),
            ("3. If the tour cannot run", ["We or the operator may cancel for bad weather or a port closure by the port authority (Capitanía de Puerto), safety reasons or force majeure. In that case you choose: a <b>full refund</b> or a <b>free new date</b>."]),
            ("4. Changing your date or departure", ["Free date or departure change up to 24 hours before, subject to availability. Within 24 hours a change counts as a cancellation and a new booking."]),
            ("5. How refunds are paid", ["Refunds go back to the same card or wallet through Stripe. Your bank usually shows them in 5–10 business days."]),
            ("6. Before a bank dispute", [f"Please email us first at {m}. We reply as soon as possible, usually within 24 hours, and most issues are solved with a refund or a new date without a dispute."]),
            ("7. Contact", [f"{legal} (dba {brand}) · {m} · {ADDR}. See also our {L['terms']}."]),
        ])
        terms = up + f"<p class=\"lead-d\">By booking with {brand} you accept these terms. Please read them before you pay.</p>" + _sec([
            ("1. Who we are", [_ul([f"Legal name: <b>{legal}</b>, a Wyoming (United States) limited liability company", f"Trade name: {brand}", f"Address: {ADDR}", f"Email: {m}"])]),
            ("2. The service", [f"{brand} sells and coordinates the Isla Mujeres catamaran tour from Cancún. The tour is run by a local catamaran operator in Cancún that we work with. Each page lists what is included and what is not. Prices: ${adult} per adult (12+), ${child} per child 5–11, children 0–4 free, in US dollars."]),
            ("3. Bookings and payment", [_ul(["Every booking is 100% prepaid online through Stripe, Inc.", "Your booking is confirmed only when payment is received; we do not hold seats without payment.", "We never see or store your card number.", "You receive your ticket by email with your booking reference and pickup details."])]),
            ("4. Cancellations and refunds", [f"Our {L['cancel']} is part of these terms."]),
            ("5. Your responsibilities", [_ul(["Be at your pickup point at the time on your ticket, or check in 30 minutes before your departure at the dock if you go on your own.", "Tell us about any medical condition that may affect your participation before booking.", "Children must be with a responsible adult at all times. Snorkeling is for ages 10 to 60.", "Alcohol is served only to adults of legal drinking age in Mexico (18+).", "Follow the crew's safety instructions."])]),
            ("6. Our responsibility", ["We coordinate the service with the operator and are your contact before and after the tour. We are not responsible for injuries caused by not following safety instructions, loss of personal items, or delays and changes caused by weather, port closures, traffic or other events outside our control. If a tour is cancelled for these reasons you get a full refund or a new date."]),
            ("7. Privacy", [f"Your data is handled as described in our {L['privacy']}."]),
            ("8. Changes to these terms", ["We may update these terms. Confirmed bookings follow the terms in force on the day you booked."]),
            ("9. Governing law", ["These terms are governed by the laws of the State of Wyoming, United States, without prejudice to any consumer rights you have under the laws of your country of residence or of Mexico."]),
            ("10. Contact", [f"{m} · {ADDR}"]),
        ])
        privacy = up + f"<p class=\"lead-d\">{brand}, operated by {legal}, protects your personal data. This policy explains what we collect, why, and your rights.</p>" + _sec([
            ("1. Who is responsible", [f"{legal} (dba {brand}), {ADDR}. Contact: {m}."]),
            ("2. What we collect", [_ul(["Contact data: name, email and, if you give it, phone or WhatsApp.", "Booking data: tour date, departure, number of people, hotel or pickup point, notes you add.", "Payment data: processed only by Stripe, Inc. We never see or store card numbers.", "Technical data: IP address and browser type when you visit the site."])]),
            ("3. Why we use it", [_ul(["To confirm and manage your booking and send your ticket.", "To send you messages about your tour (pickup time, changes, day-of information).", "To handle refunds, disputes and legal obligations."])]),
            ("4. Legal basis", ["Performance of the contract (your booking), legal obligations and, where needed, your consent."]),
            ("5. Who we share it with", [_ul(["Stripe, Inc., to process the payment.", "The tour operator, only what is needed to run your tour (name, number of people, pickup point and time).", "Authorities, when the law requires it."]), "We never sell or rent your data."]),
            ("6. How long we keep it", ["As long as needed to provide the service and meet legal and accounting obligations (usually 5 years for payment records)."]),
            ("7. Your rights", [f"You can ask to access, correct, delete or limit the use of your data, or get a copy. Email {m}; we answer within 30 days. Residents of Mexico can also exercise their ARCO rights this way."]),
            ("8. Security", ["Payments run on Stripe (PCI DSS). The site uses HTTPS. Access to booking data is limited to the people who manage your booking."]),
            ("9. Cookies", ["We do not use advertising cookies. If we add analytics tools to improve the site, we will list them here first."]),
            ("10. Changes", ["We may update this policy; the date at the top shows the last change."]),
        ])
        about = up + f"<p class=\"lead-d\"><b>{brand}</b> is the trade name of <b>{legal}</b>, a company registered in Wyoming, United States. We sell the Isla Mujeres catamaran tour from Cancún directly on this website, charge by card only through Stripe, and you can cancel free up to 24 hours before for a full refund.</p>" + _sec([
            ("Company details", ['<div class="tbl kv"><table><tbody>' + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in [
                ("Legal name", f"{legal} (Wyoming, United States)"), ("Trade name", brand), ("Address", ADDR), ("Email", m),
                ("Where we operate", "Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos, Playa del Carmen and Riviera Maya (Quintana Roo, Mexico)"),
                ("Payments", "Card, Apple Pay or Google Pay on Stripe, in US dollars")]) + "</tbody></table></div>"]),
            ("What we do and who runs the tour", ["We sell and coordinate the Isla Mujeres catamaran tour from Cancún. A local catamaran operator in Cancún runs the tour. We are your contact before, during and after: we confirm your pickup, answer your questions and handle any change."]),
            ("How you pay", [_ul(["Only by credit or debit card, Apple Pay or Google Pay, in US dollars, on a secure Stripe page. We never see or store your card number.", "We do not take cash or bank transfers, before or on the day of the tour.", "Stripe emails you the receipt instantly.", "Paying by card keeps your bank's purchase protection."])]),
            ("What happens after you pay", ["<ol><li>You get your ticket by email from " + m + ", with your booking number and pickup details.</li><li>The day before, we confirm your exact pickup time by email.</li><li>On the day of the tour the van picks you up at your hotel or your pickup point.</li></ol>"]),
            ("If you cancel or change the date", [_ul(["Free cancellation up to 24 hours before the tour, with a full refund to the same card.", "Free date or departure change up to 24 hours before, subject to availability.", "If the tour cannot sail (for example, the port is closed for weather), you choose a new date or a full refund."]), f"The full policy is in the {L['cancel']} and the {L['terms']}."]),
            ("How to check us before you pay", [_ul([f"Email {m} and ask anything: your pickup time, what is included, what is not. If the answer does not convince you, do not pay.",
                                                       "Check the payment page: it must be Stripe (checkout.stripe.com) and show the same total you saw here.",
                                                       f"Read the {L['cancel']} and the {L['terms']}."])]),
            ("What we will not promise", ["Tips, photos and the IXI beach club entry ($5) are not included. We do not hold seats without payment."]),
        ])
        return {"cancel": ("Cancellation and refund policy | " + brand, "Free cancellation up to 24 hours before with a 100% refund. Weather or port closure: new date or full refund.", f"<h1>Cancellation and refund policy</h1>{cancel}"),
                "terms": ("Terms of service | " + brand, f"Terms of service of {brand} ({legal}): bookings, payment, responsibilities and governing law.", f"<h1>Terms of service</h1>{terms}"),
                "privacy": ("Privacy policy | " + brand, f"What personal data {brand} collects, why, who we share it with and your rights.", f"<h1>Privacy policy</h1>{privacy}"),
                "about": (f"Is {brand} legit? About us and contact", f"{brand} is a trade name of {legal}. Company details, address, payment by Stripe and how to check us before you pay.", f"<h1>Is {brand} legit? Who we are</h1>{about}")}
    # ---------------- ES ----------------
    cancel = up + f"""<p class="lead-d"><b>Resumen:</b> toda reserva se paga completa en línea. Cancela gratis hasta 24 horas antes de tu salida y te devolvemos el 100 % a la misma tarjeta. Con menos de 24 horas o si no te presentas: sin reembolso. Si el tour no puede salir (por ejemplo, capitanía de puerto cierra el puerto por clima), eliges otra fecha o el reembolso completo.</p>""" + _sec([
        ("1. Pago", ["Todos los tours se pagan 100 % por adelantado con tarjeta de crédito o débito, Apple Pay o Google Pay en una página segura de Stripe, en dólares. Tu lugar se confirma solo al recibir el pago. Nunca aceptamos efectivo ni transferencias."]),
        ("2. Si cancelas tú", ['<div class="tbl kv"><table><thead><tr><th scope="col">Cuándo cancelas</th><th scope="col">Reembolso</th></tr></thead><tbody><tr><td>24 horas o más antes de tu salida</td><td><b>100 % de lo pagado</b></td></tr><tr><td>Menos de 24 horas antes</td><td>Sin reembolso</td></tr><tr><td>No te presentas o llegas tarde a la recogida / check-in</td><td>Sin reembolso</td></tr></tbody></table></div>',
                               f"Para cancelar, escribe a {m} con tu número de reserva. Las 24 horas se cuentan desde que recibimos tu solicitud por escrito hasta la hora de salida de tu ticket."]),
        ("3. Si el tour no puede salir", ["Nosotros o el operador podemos cancelar por mal clima o cierre del puerto por capitanía de puerto, por seguridad o por fuerza mayor. En ese caso tú eliges: <b>reembolso completo</b> o <b>nueva fecha sin costo</b>."]),
        ("4. Cambio de fecha o de salida", ["Cambio gratis de fecha o de salida hasta 24 horas antes, según disponibilidad. Dentro de las 24 horas, el cambio cuenta como cancelación y nueva reserva."]),
        ("5. Cómo se paga el reembolso", ["Los reembolsos vuelven a la misma tarjeta o billetera por Stripe. Tu banco suele reflejarlos en 5 a 10 días hábiles."]),
        ("6. Antes de una disputa bancaria", [f"Escríbenos primero a {m}. Respondemos lo antes posible, normalmente en menos de 24 horas, y casi todo se resuelve con reembolso o nueva fecha sin disputa."]),
        ("7. Contacto", [f"{legal} (dba {brand}) · {m} · {ADDR}. Ver también nuestros {L['terms']}."]),
    ])
    terms = up + f"<p class=\"lead-d\">Al reservar con {brand} aceptas estos términos. Léelos antes de pagar.</p>" + _sec([
        ("1. Quiénes somos", [_ul([f"Razón social: <b>{legal}</b>, sociedad de responsabilidad limitada de Wyoming (Estados Unidos)", f"Nombre comercial: {brand}", f"Dirección: {ADDR}", f"Correo: {m}"])]),
        ("2. El servicio", [f"{brand} vende y coordina el tour en catamarán a Isla Mujeres desde Cancún. El tour lo opera un operador local de catamaranes de Cancún con el que trabajamos. Cada página indica qué incluye y qué no. Precios: ${adult} por adulto (12+), ${child} por niño de 5 a 11, niños de 0 a 4 gratis, en dólares (USD)."]),
        ("3. Reservas y pagos", [_ul(["Toda reserva se paga 100 % por adelantado en línea con Stripe, Inc.", "La reserva se confirma solo al recibir el pago; no apartamos lugares sin pago.", "Nunca vemos ni guardamos el número de tu tarjeta.", "Recibes tu ticket por correo con tu número de reserva y los datos de recogida."])]),
        ("4. Cancelaciones y reembolsos", [f"Nuestra {L['cancel']} forma parte de estos términos."]),
        ("5. Tus responsabilidades", [_ul(["Estar en tu punto de recogida a la hora de tu ticket, o hacer check-in 30 minutos antes de tu salida en el muelle si llegas por tu cuenta.", "Avisarnos antes de reservar de cualquier condición médica que pueda afectar tu participación.", "Los menores deben ir con un adulto responsable en todo momento. El snorkel es para edades de 10 a 60 años.", "El alcohol se sirve solo a mayores de edad según la ley de México (18+).", "Seguir las instrucciones de seguridad de la tripulación."])]),
        ("6. Nuestra responsabilidad", ["Coordinamos el servicio con el operador y somos tu contacto antes y después del tour. No somos responsables de lesiones por no seguir las instrucciones de seguridad, de la pérdida de objetos personales, ni de retrasos o cambios por clima, cierre de puerto, tráfico u otras causas fuera de nuestro control. Si el tour se cancela por estas causas, recibes reembolso completo o nueva fecha."]),
        ("7. Privacidad", [f"Tus datos se tratan como explica nuestra {L['privacy']}."]),
        ("8. Cambios en estos términos", ["Podemos actualizar estos términos. Las reservas confirmadas se rigen por los términos vigentes el día en que reservaste."]),
        ("9. Ley aplicable", ["Estos términos se rigen por las leyes del Estado de Wyoming, Estados Unidos, sin perjuicio de los derechos que como consumidor te reconozcan las leyes de tu país de residencia o de México."]),
        ("10. Contacto", [f"{m} · {ADDR}"]),
    ])
    privacy = up + f"<p class=\"lead-d\">{brand}, operado por {legal}, protege tus datos personales. Esta política explica qué datos recopilamos, para qué y cuáles son tus derechos.</p>" + _sec([
        ("1. Responsable", [f"{legal} (dba {brand}), {ADDR}. Contacto: {m}."]),
        ("2. Qué datos recopilamos", [_ul(["Datos de contacto: nombre, correo y, si nos lo das, teléfono o WhatsApp.", "Datos de la reserva: fecha, salida, número de personas, hotel o punto de recogida y notas que agregues.", "Datos de pago: los procesa solo Stripe, Inc. Nunca vemos ni guardamos números de tarjeta.", "Datos técnicos: dirección IP y tipo de navegador al visitar el sitio."])]),
        ("3. Para qué los usamos", [_ul(["Confirmar y gestionar tu reserva y enviarte tu ticket.", "Enviarte mensajes sobre tu tour (hora de recogida, cambios, información del día).", "Gestionar reembolsos, disputas y obligaciones legales."])]),
        ("4. Base legal", ["La ejecución del contrato (tu reserva), obligaciones legales y, cuando haga falta, tu consentimiento."]),
        ("5. Con quién los compartimos", [_ul(["Stripe, Inc., para procesar el pago.", "El operador del tour, solo lo necesario para hacerlo (nombre, número de personas, punto y hora de recogida).", "Autoridades, cuando la ley lo exija."]), "Nunca vendemos ni alquilamos tus datos."]),
        ("6. Cuánto tiempo los guardamos", ["El tiempo necesario para dar el servicio y cumplir obligaciones legales y contables (normalmente 5 años para registros de pago)."]),
        ("7. Tus derechos", [f"Puedes pedir acceso, rectificación, cancelación u oposición al uso de tus datos (derechos ARCO), o una copia. Escribe a {m}; respondemos en un máximo de 30 días."]),
        ("8. Seguridad", ["Los pagos van por Stripe (PCI DSS). El sitio usa HTTPS. Solo las personas que gestionan tu reserva tienen acceso a sus datos."]),
        ("9. Cookies", ["No usamos cookies de publicidad. Si agregamos herramientas de analítica para mejorar el sitio, primero las listaremos aquí."]),
        ("10. Cambios", ["Podemos actualizar esta política; la fecha de arriba indica el último cambio."]),
    ])
    about = up + f"<p class=\"lead-d\"><b>{brand}</b> es el nombre comercial de <b>{legal}</b>, empresa registrada en Wyoming, Estados Unidos. Vendemos el tour en catamarán a Isla Mujeres desde Cancún directo en esta web, cobramos solo con tarjeta por Stripe y puedes cancelar gratis hasta 24 horas antes con reembolso completo.</p>" + _sec([
        ("Datos de la empresa", ['<div class="tbl kv"><table><tbody>' + "".join(f"<tr><th scope=\"row\">{a}</th><td>{b}</td></tr>" for a, b in [
            ("Razón social", f"{legal} (Wyoming, Estados Unidos)"), ("Nombre comercial", brand), ("Dirección", ADDR), ("Correo", m),
            ("Dónde operamos", "Cancún, Playa Mujeres, Costa Mujeres, Puerto Morelos, Playa del Carmen y Riviera Maya (Quintana Roo, México)"),
            ("Pagos", "Tarjeta, Apple Pay o Google Pay en Stripe, en dólares")]) + "</tbody></table></div>"]),
        ("Qué hacemos y quién hace el tour", ["Vendemos y coordinamos el tour en catamarán a Isla Mujeres desde Cancún. El tour lo hace un operador local de catamaranes de Cancún. Nosotros somos tu contacto antes, durante y después: te confirmamos la recogida, respondemos tus preguntas y gestionamos cualquier cambio."]),
        ("Cómo se paga", [_ul(["Solo con tarjeta de crédito o débito, Apple Pay o Google Pay, en dólares, en una página segura de Stripe. Nosotros no vemos ni guardamos el número de tu tarjeta.", "No cobramos en efectivo ni pedimos transferencias, ni antes ni el día del tour.", "Stripe te envía el recibo por correo al instante.", "Al pagar con tarjeta conservas la protección de tu banco sobre la compra."])]),
        ("Qué pasa después de pagar", ["<ol><li>Recibes tu ticket por correo desde " + m + ", con tu número de reserva y los datos de recogida.</li><li>El día antes te confirmamos por correo la hora exacta de recogida.</li><li>El día del tour la van te recoge en tu hotel o en tu punto de recogida.</li></ol>"]),
        ("Si cancelas o cambias la fecha", [_ul(["Cancelación gratis hasta 24 horas antes del tour, con reembolso completo a la misma tarjeta.", "Cambio de fecha o de salida gratis hasta 24 horas antes, según disponibilidad.", "Si el tour no puede salir (por ejemplo, porque cierran el puerto por clima), eliges nueva fecha o reembolso completo."]), f"La política completa está en la {L['cancel']} y en los {L['terms']}."]),
        ("Cómo comprobarnos antes de pagar", [_ul([f"Escribe a {m} y pregunta lo que quieras: tu hora de recogida, qué incluye y qué no. Si la respuesta no te convence, no pagues.",
                                                    "Revisa la página de pago: debe ser Stripe (checkout.stripe.com) y mostrar el mismo total que viste aquí.",
                                                    f"Lee la {L['cancel']} y los {L['terms']}."])]),
        ("Lo que no prometemos", ["Propinas, fotos y la entrada al club de playa IXI ($5) no están incluidas. No apartamos lugares sin pago."]),
    ])
    return {"cancel": ("Política de cancelación y reembolso | " + brand, "Cancelación gratis hasta 24 horas antes con reembolso del 100 %. Clima o cierre de puerto: nueva fecha o reembolso completo.", f"<h1>Política de cancelación y reembolso</h1>{cancel}"),
            "terms": ("Términos de servicio | " + brand, f"Términos de servicio de {brand} ({legal}): reservas, pago, responsabilidades y ley aplicable.", f"<h1>Términos de servicio</h1>{terms}"),
            "privacy": ("Política de privacidad | " + brand, f"Qué datos personales recopila {brand}, para qué, con quién se comparten y tus derechos.", f"<h1>Política de privacidad</h1>{privacy}"),
            "about": (f"¿{brand} es confiable? Quiénes somos y contacto", f"{brand} es nombre comercial de {legal}. Datos de la empresa, dirección, pago con Stripe y cómo comprobarnos antes de pagar.", f"<h1>¿{brand} es confiable? Quiénes somos</h1>{about}")}
