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
# 5-dic (portado de PC #236/#237): las páginas por hotel también en FR/PT/DE/IT/PL. En PC las de hotel traen el 52 % de los
# clics de Google; en Cancún solo existían en EN/ES. Se generan desde la EN (mismos precios y horas por construcción).
PAGES += sorted(f for f in os.listdir(ROOT) if f.startswith("isla-mujeres-catamaran-from-") and f.endswith(".html")
                and 'hreflang="es"' in open(os.path.join(ROOT, f), encoding="utf-8").read())  # riu-caribe = aviso viejo noindex
TEXT_ATTRS = ("alt", "title", "aria-label", "placeholder")
META_TEXT = re.compile(r'(name|property)="(description|og:title|og:description|twitter:title|twitter:description)"')
URL_ATTRS = ("href", "src", "data-src", "action", "poster")


# 5-dic: frases de las páginas por hotel (llevan el nombre del hotel dentro, no caben en en.json).
H = r"(?P<h>.+?)"
TITLE_MAX = 65
TITLE_TR = {
 "fr": ["Catamaran pour Isla Mujeres depuis {h} : prise en charge {t}, 99 $", "Isla Mujeres depuis {h} : prise en charge {t}, 99 $", "{h} : Isla Mujeres, prise en charge {t}, 99 $", "{h} : Isla Mujeres, ramassage {t}, 99 $"],
 "pt": ["Catamarã a Isla Mujeres saindo do {h}: busca {t}, US$ 99", "Isla Mujeres saindo do {h}: busca {t}, US$ 99", "{h}: Isla Mujeres, busca {t}, US$ 99"],
 "de": ["Katamaran nach Isla Mujeres ab {h}: Abholung {t}, 99 $", "Isla Mujeres ab {h}: Abholung {t}, 99 $", "{h}: Isla Mujeres, Abholung {t}, 99 $"],
 "it": ["Catamarano a Isla Mujeres da {h}: ritiro {t}, 99 $", "Isla Mujeres da {h}: ritiro {t}, 99 $", "{h}: Isla Mujeres, ritiro {t}, 99 $"],
 "pl": ["Katamaran na Isla Mujeres z {h}: odbiór {t}, 99 $", "Isla Mujeres z {h}: odbiór {t}, 99 $", "{h}: Isla Mujeres, odbiór {t}, 99 $"],
}
PAT_SRC = [
# 21-dic: títulos de hotel ≤ 65 caracteres (aviso de Bing "título demasiado largo"). Cada idioma tiene su lista de patrones,
# del más completo al más corto; tr_extra usa el primero que cabe en TITLE_MAX. Hotel + hora + precio van siempre.
] + [(rx, TITLE_TR) for rx in (
 r"{H} Excursions: Isla Mujeres Catamaran, pickup (?P<t>\d{1,2}:\d{2} [AP]M), \$99",
 r"{H} Excursions: Isla Mujeres, pickup (?P<t>\d{1,2}:\d{2} [AP]M), \$99",
 r"{H} Excursions: Isla Mujeres (?P<t>\d{1,2}:\d{2} [AP]M), \$99",
 r"{H}: Isla Mujeres, pickup (?P<t>\d{1,2}:\d{2} [AP]M), \$99")] + [
 (r"{H} Excursions: Isla Mujeres Catamaran \$99 with Pickup at (?P<t>\d{1,2}:\d{2} [AP]M)", {  # 19-dic (PC #340): hora de recogida en el título
   "fr": "Catamaran pour Isla Mujeres depuis {h} – 99 $ avec prise en charge à {t}", "pt": "Catamarã a Isla Mujeres saindo do {h} – US$ 99 com busca às {t}",
   "de": "Katamaran nach Isla Mujeres ab {h} – 99 $ mit Abholung um {t}", "it": "Catamarano a Isla Mujeres da {h} – 99 $ con ritiro alle {t}",
   "pl": "Katamaran na Isla Mujeres z {h} – 99 $ z odbiorem o {t}"}),
 (r"{H} Excursions: Isla Mujeres Catamaran \$99 with Pickup", {  # 14-dic: GSC "<hotel> excursions"
   "fr": "Catamaran pour Isla Mujeres depuis {h} – 99 $ avec prise en charge", "pt": "Catamarã a Isla Mujeres saindo do {h} – US$ 99 com busca",
   "de": "Katamaran nach Isla Mujeres ab {h} – 99 $ mit Abholung", "it": "Catamarano a Isla Mujeres da {h} – 99 $ con ritiro",
   "pl": "Katamaran na Isla Mujeres z {h} – 99 $ z odbiorem"}),
 (r"Isla Mujeres catamaran tour with pickup at {H}: Privilege bar, box lunch, snorkel and 2\.5 hours on the island\. \$99 per adult\.", {
   "fr": "Excursion en catamaran à Isla Mujeres avec prise en charge à {h} : bar Privilege, box lunch, snorkeling et 2,5 heures sur l’île. 99 $ par adulte.",
   "pt": "Passeio de catamarã a Isla Mujeres com busca no {h}: bar Privilege, box lunch, snorkel e 2,5 horas na ilha. US$ 99 por adulto.",
   "de": "Katamaran-Tour nach Isla Mujeres mit Abholung am {h}: Privilege-Bar, Lunchbox, Schnorcheln und 2,5 Stunden auf der Insel. 99 $ pro Erwachsenem.",
   "it": "Tour in catamarano a Isla Mujeres con ritiro al {h}: bar Privilege, box lunch, snorkeling e 2,5 ore sull’isola. 99 $ a adulto.",
   "pl": "Rejs katamaranem na Isla Mujeres z odbiorem z {h}: bar Privilege, lunch box, snorkeling i 2,5 godziny na wyspie. 99 $ za osobę dorosłą."}),
 (r"Pickup at {H} at (?P<t>\d{1,2}:\d{2} [AP]M) for the 8:30 AM boat\. \$99 with open bar, lunch, snorkel and dock fee included\. Free cancellation up to 24 h\.", {  # 9-dic snippet de hotel
   "fr": "Prise en charge à {h} à {t} pour le bateau de 8:30 AM. 99 $ avec open bar, déjeuner, snorkeling et taxe du quai inclus. Annulation gratuite jusqu’à 24 h avant.",
   "pt": "Busca no {h} às {t} para o barco das 8:30 AM. US$ 99 com open bar, almoço, snorkel e taxa do píer incluídos. Cancelamento grátis até 24 h antes.",
   "de": "Abholung am {h} um {t} für das Boot um 8:30 AM. 99 $ inkl. Open Bar, Mittagessen, Schnorcheln und Hafengebühr. Kostenlose Stornierung bis 24 h vorher.",
   "it": "Ritiro al {h} alle {t} per la barca delle 8:30 AM. 99 $ con open bar, pranzo, snorkeling e tassa del molo inclusi. Cancellazione gratuita fino a 24 h prima.",
   "pl": "Odbiór z {h} o {t} na łódź o 8:30 AM. 99 $ z open barem, lunchem, snorkelingiem i opłatą portową w cenie. Bezpłatne anulowanie do 24 h przed."}),
 (r"Isla Mujeres catamaran from {H}", {
   "fr": "Catamaran pour Isla Mujeres depuis {h}", "pt": "Catamarã a Isla Mujeres saindo do {h}", "de": "Katamaran nach Isla Mujeres ab {h}",
   "it": "Catamarano a Isla Mujeres da {h}", "pl": "Katamaran na Isla Mujeres z {h}"}),
 (r"Pickup time at {H} for each departure\.", {
   "fr": "Heure de prise en charge à {h} pour chaque départ.", "pt": "Horário de busca no {h} para cada saída.", "de": "Abholzeit am {h} für jede Abfahrt.",
   "it": "Orario di ritiro al {h} per ogni partenza.", "pl": "Godzina odbioru z {h} dla każdego rejsu."}),
 (r"✓ Pickup at {H}: (?P<t>\d{1,2}:\d{2} [AP]M)", {  # 19-dic: hora de recogida en la 1ª pantalla del hotel
   "fr": "✓ Prise en charge à {h} : {t}", "pt": "✓ Busca no hotel: {h}, {t}", "de": "✓ Abholung am {h}: {t}", "it": "✓ Ritiro al {h}: {t}", "pl": "✓ Odbiór z {h}: {t}"}),
 (r"Pickup · {H}", {"fr": "Prise en charge · {h}", "pt": "Busca · {h}", "de": "Abholung · {h}", "it": "Ritiro · {h}", "pl": "Odbiór · {h}"}),
 (r"What time is pickup from {H}\?", {
   "fr": "À quelle heure est la prise en charge à {h} ?", "pt": "A que horas é a busca no {h}?", "de": "Um wie viel Uhr ist die Abholung am {h}?",
   "it": "A che ora è il ritiro al {h}?", "pl": "O której jest odbiór z {h}?"}),
 (r"Pickup at {H} \((?P<z>[^()]+(?: \([^()]+\))?)\)\. Pick your departure and see your exact pickup time before you pay\.", {
   "fr": "Prise en charge à {h} ({z}). Choisissez votre départ et voyez l’heure exacte de prise en charge avant de payer.",
   "pt": "Busca no {h} ({z}). Escolha a sua saída e veja o horário exato de busca antes de pagar.",
   "de": "Abholung am {h} ({z}). Wählen Sie Ihre Abfahrt und sehen Sie die genaue Abholzeit vor dem Bezahlen.",
   "it": "Ritiro al {h} ({z}). Scegli la partenza e vedi l’orario esatto di ritiro prima di pagare.",
   "pl": "Odbiór z {h} ({z}). Wybierz rejs i zobacz dokładną godzinę odbioru przed płatnością."}),
 (r"Pickup at {H} by departure: (?P<t>.+)\. The time also comes with your ticket\.", {
   "fr": "Prise en charge à {h} selon le départ : {t}. L’heure figure aussi sur votre billet.",
   "pt": "Busca no {h} conforme a saída: {t}. O horário também vem no seu ingresso.",
   "de": "Abholung am {h} je nach Abfahrt: {t}. Die Uhrzeit steht auch auf Ihrem Ticket.",
   "it": "Ritiro al {h} in base alla partenza: {t}. L’orario arriva anche con il biglietto.",
   "pl": "Odbiór z {h} według rejsu: {t}. Godzina jest też na Twoim bilecie."}),
 (r"What excursions can I book from {H}\?", {  # 12-dic consultas "<hotel> excursions"
   "fr": "Quelles excursions puis-je réserver depuis {h} ?", "pt": "Quais passeios posso reservar saindo do {h}?", "de": "Welche Ausflüge kann ich ab {h} buchen?",
   "it": "Quali escursioni posso prenotare dal {h}?", "pl": "Jakie wycieczki mogę zarezerwować z {h}?"}),
 (r"From {H} we offer the Isla Mujeres catamaran excursion \(about 5 hours\): pickup at your hotel at (?P<t>\d{1,2}:\d{2} [AP]M) for the 8:30 AM boat, with open bar, lunch, snorkel and dock fee included\. \$99 per adult, \$69 for kids 5–11, free cancellation up to 24 h\.", {
   "fr": "Depuis {h}, nous proposons l’excursion en catamaran à Isla Mujeres (environ 5 heures) : prise en charge à votre hôtel à {t} pour le bateau de 8:30 AM, avec open bar, déjeuner, snorkeling et taxe du quai inclus. 99 $ par adulte, 69 $ pour les enfants de 5 à 11 ans, annulation gratuite jusqu’à 24 h avant.",
   "pt": "Do {h} oferecemos o passeio de catamarã a Isla Mujeres (cerca de 5 horas): busca no seu hotel às {t} para o barco das 8:30 AM, com open bar, almoço, snorkel e taxa do píer incluídos. US$ 99 por adulto, US$ 69 crianças de 5 a 11 anos, cancelamento grátis até 24 h antes.",
   "de": "Ab {h} bieten wir den Katamaran-Ausflug nach Isla Mujeres an (ca. 5 Stunden): Abholung an Ihrem Hotel um {t} für das Boot um 8:30 AM, inkl. Open Bar, Mittagessen, Schnorcheln und Hafengebühr. 99 $ pro Erwachsenem, 69 $ für Kinder von 5–11, kostenlose Stornierung bis 24 h vorher.",
   "it": "Dal {h} offriamo l’escursione in catamarano a Isla Mujeres (circa 5 ore): ritiro in hotel alle {t} per la barca delle 8:30 AM, con open bar, pranzo, snorkeling e tassa del molo inclusi. 99 $ per adulto, 69 $ per bambini 5–11 anni, cancellazione gratuita fino a 24 h prima.",
   "pl": "Z {h} oferujemy wycieczkę katamaranem na Isla Mujeres (ok. 5 godzin): odbiór z hotelu o {t} na łódź o 8:30 AM, z open barem, lunchem, snorkelingiem i opłatą portową w cenie. 99 $ za osobę dorosłą, 69 $ za dzieci 5–11 lat, bezpłatne anulowanie do 24 h przed."}),
 (r"for the (?P<t>\d{1,2}:\d{2} [AP]M) departure\. Your ticket arrives by email as soon as you pay\.", {
   "fr": "pour le départ de {t}. Votre billet arrive par e-mail dès le paiement.", "pt": "para a saída das {t}. O ingresso chega por e-mail assim que você paga.",
   "de": "für die Abfahrt um {t}. Ihr Ticket kommt per E-Mail, sobald Sie bezahlen.", "it": "per la partenza delle {t}. Il biglietto arriva via e-mail appena paghi.",
   "pl": "na rejs o {t}. Bilet przyjdzie e-mailem zaraz po płatności."}),
 (r"From {H}, pickup is (?P<r>\d+(?:–\d+)?) minutes before the boat leaves, depending on the departure\.", {  # 6-dic bloque único por hotel
   "fr": "Depuis {h}, la prise en charge a lieu {r} minutes avant le départ du bateau, selon le départ.",
   "pt": "Do {h}, a busca é {r} minutos antes de o barco sair, conforme a saída.",
   "de": "Ab {h} ist die Abholung {r} Minuten vor der Abfahrt des Boots, je nach Abfahrt.",
   "it": "Dal {h}, il ritiro è {r} minuti prima della partenza della barca, a seconda della partenza.",
   "pl": "Z {h} odbiór jest {r} minut przed wypłynięciem łodzi, zależnie od rejsu."}),
 (r"Can I book the Isla Mujeres catamaran for tomorrow from {H}\?", {  # 15-dic respuesta exacta "¿mañana desde <hotel>?"
   "fr": "Puis-je réserver le catamaran pour Isla Mujeres pour demain depuis {h} ?", "pt": "Posso reservar o catamarã a Isla Mujeres para amanhã saindo do {h}?",
   "de": "Kann ich den Katamaran nach Isla Mujeres für morgen ab {h} buchen?", "it": "Posso prenotare il catamarano a Isla Mujeres per domani dal {h}?",
   "pl": "Czy mogę zarezerwować katamaran na Isla Mujeres na jutro z {h}?"}),
 (r"Yes\. You can book online for tomorrow until midnight Cancún time: pickup at {H} is at (?P<t>\d{1,2}:\d{2} [AP]M) for the 8:30 AM boat, \$99 per adult, free cancellation up to 24 h, and your ticket arrives by email as soon as you pay\.", {
   "fr": "Oui. Vous pouvez réserver en ligne pour demain jusqu’à minuit, heure de Cancún : prise en charge à {h} à {t} pour le bateau de 8:30 AM, 99 $ par adulte, annulation gratuite jusqu’à 24 h avant, et votre billet arrive par e-mail dès le paiement.",
   "pt": "Sim. Você pode reservar online para amanhã até a meia-noite, horário de Cancún: busca no {h} às {t} para o barco das 8:30 AM, US$ 99 por adulto, cancelamento grátis até 24 h antes, e o ingresso chega por e-mail assim que você paga.",
   "de": "Ja. Sie können online bis Mitternacht (Ortszeit Cancún) für morgen buchen: Abholung am {h} um {t} für das Boot um 8:30 AM, 99 $ pro Erwachsenem, kostenlose Stornierung bis 24 h vorher, und Ihr Ticket kommt per E-Mail, sobald Sie bezahlen.",
   "it": "Sì. Puoi prenotare online per domani fino a mezzanotte, ora di Cancún: ritiro al {h} alle {t} per la barca delle 8:30 AM, 99 $ per adulto, cancellazione gratuita fino a 24 h prima, e il biglietto arriva via e-mail appena paghi.",
   "pl": "Tak. Możesz zarezerwować online na jutro do północy czasu Cancún: odbiór z {h} o {t} na łódź o 8:30 AM, 99 $ za osobę dorosłą, bezpłatne anulowanie do 24 h przed, a bilet przyjdzie e-mailem zaraz po płatności."}),
]
EXACT = {
 "Hotels on the same pickup route (time for the 8:30 AM departure)": {"fr": "Hôtels sur la même route de prise en charge (heure pour le départ de 8:30 AM)", "pt": "Hotéis na mesma rota de busca (horário para a saída das 8:30 AM)", "de": "Hotels auf derselben Abholroute (Zeit für die Abfahrt um 8:30 AM)", "it": "Hotel sullo stesso percorso di ritiro (orario per la partenza delle 8:30 AM)", "pl": "Hotele na tej samej trasie odbioru (godzina dla rejsu o 8:30 AM)"},
 "Find your hotel by area:": {"fr": "Trouvez votre hôtel par zone :", "pt": "Encontre seu hotel por região:", "de": "Finden Sie Ihr Hotel nach Gebiet:", "it": "Trova il tuo hotel per zona:", "pl": "Znajdź swój hotel według rejonu:"},
 "Going tomorrow?": {"fr": "Vous partez demain ?", "pt": "Vai amanhã?", "de": "Sie fahren morgen?", "it": "Parti domani?", "pl": "Jedziesz jutro?"},
 "Book here tonight, even late, and we pick you up at": {"fr": "Réservez ici ce soir, même tard, et nous venons vous chercher à", "pt": "Reserve aqui hoje à noite, mesmo tarde, e buscamos você no", "de": "Buchen Sie heute Abend hier, auch spät, und wir holen Sie ab am", "it": "Prenota qui stasera, anche tardi, e ti veniamo a prendere al", "pl": "Zarezerwuj tu dziś wieczorem, nawet późno, a odbierzemy Cię z"},
 "at": {"fr": "à", "pt": "às", "de": "um", "it": "alle", "pl": "o"},
 "Ask on WhatsApp": {"fr": "Demander sur WhatsApp", "pt": "Perguntar no WhatsApp", "de": "Auf WhatsApp fragen", "it": "Chiedi su WhatsApp", "pl": "Zapytaj na WhatsApp"},
 "Chat on WhatsApp": {"fr": "Écrire sur WhatsApp", "pt": "Conversar no WhatsApp", "de": "Auf WhatsApp chatten", "it": "Scrivici su WhatsApp", "pl": "Napisz na WhatsApp"},
 "Message us on WhatsApp": {"fr": "Écrivez-nous sur WhatsApp", "pt": "Fale com a gente no WhatsApp", "de": "Schreiben Sie uns auf WhatsApp", "it": "Scrivici su WhatsApp", "pl": "Napisz do nas na WhatsApp"},
 "Message us on WhatsApp and we reply right away.": {"fr": "Écrivez-nous sur WhatsApp, nous répondons tout de suite.", "pt": "Fale com a gente no WhatsApp e respondemos na hora.", "de": "Schreiben Sie uns auf WhatsApp, wir antworten sofort.", "it": "Scrivici su WhatsApp e ti rispondiamo subito.", "pl": "Napisz do nas na WhatsApp, odpowiadamy od razu."},
 "Questions first?": {"fr": "Des questions avant ?", "pt": "Dúvidas antes?", "de": "Erst Fragen?", "it": "Domande prima?", "pl": "Najpierw pytania?"},
 "Departure": {"fr": "Départ", "pt": "Saída", "de": "Abfahrt", "it": "Partenza", "pl": "Rejs"},
 "Isla Mujeres catamaran and bad weather: what happens": {"fr": "Catamaran pour Isla Mujeres et mauvais temps : que se passe-t-il", "pt": "Catamarã a Isla Mujeres e mau tempo: o que acontece", "de": "Katamaran nach Isla Mujeres bei schlechtem Wetter: was passiert", "it": "Catamarano a Isla Mujeres e maltempo: cosa succede", "pl": "Katamaran na Isla Mujeres a zła pogoda: co się dzieje"},
 "Isla Mujeres catamaran for couples": {"fr": "Catamaran pour Isla Mujeres en couple", "pt": "Catamarã a Isla Mujeres para casais", "de": "Katamaran nach Isla Mujeres für Paare", "it": "Catamarano a Isla Mujeres per coppie", "pl": "Katamaran na Isla Mujeres dla par"},
 "Isla Mujeres catamaran tomorrow: book tonight": {"fr": "Catamaran pour Isla Mujeres demain : réservez ce soir", "pt": "Catamarã a Isla Mujeres amanhã: reserve hoje à noite", "de": "Katamaran nach Isla Mujeres morgen: heute Abend buchen", "it": "Catamarano a Isla Mujeres domani: prenota stasera", "pl": "Katamaran na Isla Mujeres jutro: zarezerwuj dziś wieczorem"},
 "How to book a Cancún tour safely online": {"fr": "Comment réserver une excursion à Cancún en ligne en toute sécurité", "pt": "Como reservar um passeio em Cancún online com segurança", "de": "So buchen Sie eine Tour in Cancún sicher online", "it": "Come prenotare un tour a Cancún online in sicurezza", "pl": "Jak bezpiecznie zarezerwować wycieczkę w Cancún online"},
 "Cancún downtown": {"fr": "Centre de Cancún", "pt": "Centro de Cancún", "de": "Cancún Zentrum", "it": "Centro di Cancún", "pl": "Centrum Cancún"},
# 19-dic: hora de recogida por zona (página de recogida)
 "Pickup time by area": {"fr": "Heure de prise en charge par zone", "pt": "Horário de busca por região", "de": "Abholzeit nach Gebiet", "it": "Orario di ritiro per zona", "pl": "Godzina odbioru według rejonu"},
 "Earliest to latest hotel pickup time in each area, for each departure. Find your hotel below for its exact time.": {"fr": "De la première à la dernière heure de prise en charge à l'hôtel dans chaque zone, pour chaque départ. Cherchez votre hôtel ci-dessous pour son heure exacte.", "pt": "Do primeiro ao último horário de busca no hotel em cada região, para cada saída. Procure seu hotel abaixo para ver o horário exato.", "de": "Früheste bis späteste Abholzeit am Hotel in jedem Gebiet, für jede Abfahrt. Die genaue Zeit Ihres Hotels finden Sie weiter unten.", "it": "Dal primo all'ultimo orario di ritiro in hotel in ogni zona, per ogni partenza. Cerca il tuo hotel qui sotto per l'orario esatto.", "pl": "Od najwcześniejszej do najpóźniejszej godziny odbioru z hotelu w każdym rejonie, dla każdego rejsu. Dokładną godzinę dla swojego hotelu znajdziesz poniżej."},
 "Area": {"fr": "Zone", "pt": "Região", "de": "Gebiet", "it": "Zona", "pl": "Rejon"},
 "Do you pick up in Playa del Carmen, Puerto Morelos and the Riviera Maya?": {"fr": "Venez-vous chercher à Playa del Carmen, Puerto Morelos et sur la Riviera Maya ?", "pt": "Vocês buscam em Playa del Carmen, Puerto Morelos e na Riviera Maya?", "de": "Holen Sie auch in Playa del Carmen, Puerto Morelos und an der Riviera Maya ab?", "it": "Venite a prendere anche a Playa del Carmen, Puerto Morelos e in Riviera Maya?", "pl": "Czy odbieracie z Playa del Carmen, Puerto Morelos i Riviera Maya?"},
 "Yes. Hotel pickup in Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, the Riviera Maya and Tulum is included in the same price. Pickup there is earlier than in Cancún because of the drive to the marina; the table by area shows the time range for each departure.": {"fr": "Oui. La prise en charge à l'hôtel à Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, sur la Riviera Maya et à Tulum est incluse dans le même prix. Elle a lieu plus tôt qu'à Cancún à cause du trajet jusqu'à la marina ; le tableau par zone indique la plage horaire de chaque départ.", "pt": "Sim. A busca no hotel em Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, na Riviera Maya e em Tulum está incluída no mesmo preço. Lá a busca é mais cedo do que em Cancún por causa do trajeto até a marina; a tabela por região mostra a faixa de horários de cada saída.", "de": "Ja. Die Abholung am Hotel in Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, an der Riviera Maya und in Tulum ist im selben Preis enthalten. Dort ist die Abholung wegen der Fahrt zur Marina früher als in Cancún; die Tabelle nach Gebiet zeigt den Zeitraum für jede Abfahrt.", "it": "Sì. Il ritiro in hotel a Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, in Riviera Maya e a Tulum è incluso nello stesso prezzo. Lì il ritiro è più presto che a Cancún per il tragitto fino alla marina; la tabella per zona mostra la fascia oraria di ogni partenza.", "pl": "Tak. Odbiór z hotelu w Playa del Carmen, Playacar, Puerto Morelos, Puerto Aventuras, na Riviera Maya i w Tulum jest wliczony w tę samą cenę. Odbiór jest tam wcześniej niż w Cancún z powodu dojazdu do mariny; tabela według rejonu pokazuje przedział godzin dla każdego rejsu."},
}
# 21-dic: enlaces a las páginas de Airbnb por zona (EN) desde la página de recogida traducida
EXACT.update({
 "Staying in an Airbnb or condo? Pickup points by area": {"fr": "Vous logez en Airbnb ou en appartement ? Points de prise en charge par zone", "pt": "Está em um Airbnb ou condomínio? Pontos de busca por região", "de": "Unterkunft im Airbnb oder Apartment? Abholpunkte nach Gebiet", "it": "Alloggi in un Airbnb o in un appartamento? Punti di ritiro per zona", "pl": "Mieszkasz w Airbnb lub apartamencie? Punkty odbioru według rejonu"},
 "Airbnb in Playa del Carmen": {"fr": "Airbnb à Playa del Carmen", "pt": "Airbnb em Playa del Carmen", "de": "Airbnb in Playa del Carmen", "it": "Airbnb a Playa del Carmen", "pl": "Airbnb w Playa del Carmen"},
 "Airbnb in Playacar": {"fr": "Airbnb à Playacar", "pt": "Airbnb em Playacar", "de": "Airbnb in Playacar", "it": "Airbnb a Playacar", "pl": "Airbnb w Playacar"},
 "Airbnb or condo in Cancún": {"fr": "Airbnb ou appartement à Cancún", "pt": "Airbnb ou condomínio em Cancún", "de": "Airbnb oder Apartment in Cancún", "it": "Airbnb o appartamento a Cancún", "pl": "Airbnb lub apartament w Cancún"},
 "Airbnb in downtown Cancún": {"fr": "Airbnb au centre de Cancún", "pt": "Airbnb no centro de Cancún", "de": "Airbnb im Zentrum von Cancún", "it": "Airbnb nel centro di Cancún", "pl": "Airbnb w centrum Cancún"},
 "Airbnb in Puerto Morelos": {"fr": "Airbnb à Puerto Morelos", "pt": "Airbnb em Puerto Morelos", "de": "Airbnb in Puerto Morelos", "it": "Airbnb a Puerto Morelos", "pl": "Airbnb w Puerto Morelos"},
 "Airbnb in Puerto Aventuras or Akumal": {"fr": "Airbnb à Puerto Aventuras ou Akumal", "pt": "Airbnb em Puerto Aventuras ou Akumal", "de": "Airbnb in Puerto Aventuras oder Akumal", "it": "Airbnb a Puerto Aventuras o Akumal", "pl": "Airbnb w Puerto Aventuras lub Akumal"},
})
PATTERNS = [(re.compile("^" + r.replace("{H}", H) + "$"), t) for r, t in PAT_SRC]


def tr_extra(core, l, base=None):
    if core in EXACT:
        return EXACT[core][l]
    for rx, t in PATTERNS:
        m = rx.match(core)
        if m:
            g = m.groupdict()
            if base is not None and g.get("z") and dict.__contains__(base, g["z"]):
                g["z"] = dict.__getitem__(base, g["z"])  # zona traducida (Zone hôtelière de Cancún)
            if isinstance(t[l], list):  # título de hotel: el primer patrón que cabe
                opts = [x.format(**g) for x in t[l]]
                return next((x for x in opts if len(x) <= TITLE_MAX), opts[-1])
            return t[l].format(**g)
    return None


class Tr(dict):
    """Diccionario de un idioma que además entiende EXACT y las frases con nombre de hotel (PATTERNS)."""
    def __init__(self, d, l):
        super().__init__(d)
        self.l = l

    def __contains__(self, k):
        return dict.__contains__(self, k) or tr_extra(k, self.l, self) is not None

    def __getitem__(self, k):
        return dict.__getitem__(self, k) if dict.__contains__(self, k) else tr_extra(k, self.l, self)

    def get(self, k, default=None):
        return self[k] if k in self else default


def load():
    en = json.load(open(os.path.join(ROOT, "tools", "i18n", "en.json"), encoding="utf-8"))
    tr = {}
    for l in LANGS:
        d = json.load(open(os.path.join(ROOT, "tools", "i18n", l + ".json"), encoding="utf-8"))
        tr[l] = Tr({en[int(k)]: v for k, v in d.items()}, l)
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
        return {k: (l if k == "inLanguage" else v if ((k.startswith("@") and k != "@graph") or k in KEEP_LD) else tr_ld(v, d, l, miss)) for k, v in obj.items()}  # @graph: se entra (5-dic, FAQ de hotel salía en inglés)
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
            out = translate(re.sub(r"<!--hoy-->.*?<!--/hoy-->", "", src, flags=re.S), tr[l], l, p, miss)  # 2-ene: «hoy» solo en EN y ES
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
