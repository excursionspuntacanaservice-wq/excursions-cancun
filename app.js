/* Excursions Cancún — lógica de reserva portada de Punta Cana con tools/port_app.py. No editar a mano. */
/* Excursions Punta Cana — booking logic. No secrets here: prices are recomputed on the server (Make). */
(function () {
  'use strict';
  // Edad de los niños en el mensaje prellenado (caso Sunscape Coco 12-dic y Grand Sirenis 19-nov): el formulario ya dice
  // "Niños 5–8"; si el mensaje solo dice "1 niño", Sofía pregunta la edad y el visitante de la web se va sin contestar.
  var KR_W = { es: ' de {r} años', en: ' aged {r}', fr: ' de {r} ans', pt: ' de {r} anos', de: ' ({r} Jahre)', it: ' di {r} anni', pl: ' ({r} lat)' };
  function KR(el) {
    try {
      var x = el && el.nodeType ? el : null; if (!x) return '';
      var fld = x.closest && x.closest('.fld'), s = '';
      var ids = (x.getAttribute('aria-labelledby') || '').split(/\s+/);
      ids.forEach(function (i) { var n = i && document.getElementById(i); if (n) s += ' ' + n.textContent; });
      if (x.id) { var lb = document.querySelector('label[for="' + x.id + '"]'); if (lb) s += ' ' + lb.textContent; }
      if (fld) s += ' ' + fld.textContent;
      var m = s.match(/(\d{1,2})\s*[\u2013\-]\s*(\d{1,2})/); if (!m) return '';
      var L2 = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
      return (KR_W[L2] || KR_W.en).replace('{r}', m[1] + '\u2013' + m[2]);
    } catch (e) { return ''; }
  }
  window.epcKR = KR;
  if (!(window.EIM_CFG || {}).whatsapp) document.documentElement.classList.add('no-wa');
  var CFG = window.EIM_CFG || {}, HOOK = CFG.checkout || '', LEAD_HOOK = CFG.lead || '', WA = CFG.whatsapp || '', S = {"en": {"book": "Book now", "book_total": "Book & pay securely · {t}", "opening": "Opening secure payment…", "err_pay": "We couldn't open the payment page. Email us at info@excursionscancun.net and we'll send you a secure payment link right away.", "err_fields": "Please fill in the highlighted fields.", "wa_msg": "Hi! I'd like to book {tour}", "wa_on": " on {d}", "wa_for": " for {a} adult(s)", "wa_kids": " and {c} child(ren)", "date_ph": "Choose a date", "pk_val_near": "Entrance of a hotel near: ", "pk_val_meet": "Meeting point: por confirmar", "avail": "Check availability", "brk": "{p} = {t} · no extra fees", "brk_veh": "Total {t} · no extra fees", "child": " child", "children": " children", "avail_ok": "Available on {d}", "step1": "Step 1 of 2 · Date and people", "step2": "Step 2 of 2 · Pickup and contact", "pick_date": "Choose a date to check availability.", "change": "Change", "adult": " adult", "adults": " adults", "kids": " kids", "lead_ok": "Sent! Check your inbox (and the spam folder, just in case). We’ll also remind you before your trip.", "lead_err": "We couldn’t send it right now. Try again in a minute or email info@excursionscancun.net.", "lead_email": "Enter a valid email.", "save_t": "Not booking today? Save this tour", "save_p": "We email you your hotel’s pickup time, the price and the link to book. No payment.", "save_b": "Send", "close": "Close"}, "es": {"book": "Reservar", "book_total": "Reservar y pagar seguro · {t}", "opening": "Abriendo el pago seguro…", "err_pay": "No pudimos abrir la página de pago. Escríbenos a info@excursionscancun.net y te enviamos el link de pago seguro al momento.", "err_fields": "Completa los campos marcados.", "wa_msg": "¡Hola! Quiero reservar {tour}", "wa_on": " para el {d}", "wa_for": " para {a} adulto(s)", "wa_kids": " y {c} niño(s)", "date_ph": "Elige una fecha", "pk_val_near": "Entrada de hotel cerca de: ", "pk_val_meet": "Punto de encuentro: por confirmar", "avail": "Ver disponibilidad", "brk": "{p} = {t} · sin cargos extra", "brk_veh": "Total {t} · sin cargos extra", "child": " niño", "children": " niños", "avail_ok": "Disponible el {d}", "step1": "Paso 1 de 2 · Fecha y personas", "step2": "Paso 2 de 2 · Recogida y contacto", "pick_date": "Elige una fecha para ver disponibilidad.", "change": "Cambiar", "adult": " adulto", "adults": " adultos", "kids": " niños", "lead_ok": "¡Enviado! Revisa tu correo (y la carpeta de spam, por si acaso). También te recordamos antes de tu viaje.", "lead_err": "No pudimos enviarlo ahora. Inténtalo en un minuto o escríbenos a info@excursionscancun.net.", "lead_email": "Escribe un correo válido.", "save_t": "¿Hoy no reservas? Guarda este tour", "save_p": "Te mandamos por correo la hora de recogida de tu hotel, el precio y el link para reservar. Sin pago.", "save_b": "Enviar", "close": "Cerrar"}};
  S.fr = {"book": "Réserver", "book_total": "Réserver et payer en sécurité · {t}", "opening": "Ouverture du paiement sécurisé…", "err_pay": "Nous n’avons pas pu ouvrir la page de paiement. Touchez « Demander d’abord sur WhatsApp » et nous vous envoyons tout de suite un lien de paiement sécurisé.", "err_fields": "Remplissez les champs signalés.", "wa_msg": "Bonjour ! Je voudrais réserver {tour}", "wa_on": " le {d}", "wa_for": " pour {a} adulte(s)", "wa_kids": " et {c} enfant(s)", "date_ph": "Choisir une date", "pk_val_near": "Entrée d’un hôtel près de : ", "pk_val_meet": "Point de rendez-vous : por confirmar", "avail": "Voir les disponibilités", "brk": "{p} = {t} · sans frais supplémentaires", "brk_veh": "Total {t} · sans frais supplémentaires", "child": " enfant", "children": " enfants", "avail_ok": "Disponible le {d}", "step1": "Étape 1 sur 2 · Date et personnes", "step2": "Étape 2 sur 2 · Prise en charge et contact", "pick_date": "Choisissez une date pour voir les disponibilités.", "change": "Modifier", "adult": " adulte", "adults": " adultes", "kids": " enfants", "lead_ok": "Envoyé ! Vérifiez votre boîte mail (et les spams, au cas où). Nous vous ferons aussi un rappel avant votre voyage.", "lead_err": "Envoi impossible pour le moment. Réessayez dans une minute ou écrivez-nous sur WhatsApp.", "lead_email": "Saisissez un e-mail valide.", "save_t": "Vous ne réservez pas aujourd’hui ? Gardez cette excursion", "save_p": "Nous vous envoyons par e-mail l’heure de prise en charge à votre hôtel, le prix et le lien pour réserver. Sans paiement.", "save_b": "Envoyer", "close": "Fermer"}; S.pt = {"book": "Reservar", "book_total": "Reservar e pagar com segurança · {t}", "opening": "Abrindo o pagamento seguro…", "err_pay": "Não conseguimos abrir a página de pagamento. Toque em \"Perguntar antes no WhatsApp\" e enviamos na hora um link de pagamento seguro.", "err_fields": "Preencha os campos destacados.", "wa_msg": "Olá! Quero reservar {tour}", "wa_on": " para o dia {d}", "wa_for": " para {a} adulto(s)", "wa_kids": " e {c} criança(s)", "date_ph": "Escolha uma data", "pk_val_near": "Entrada de um hotel perto de: ", "pk_val_meet": "Ponto de encontro: por confirmar", "avail": "Ver disponibilidade", "brk": "{p} = {t} · sem taxas extras", "brk_veh": "Total {t} · sem taxas extras", "child": " criança", "children": " crianças", "avail_ok": "Disponível em {d}", "step1": "Passo 1 de 2 · Data e pessoas", "step2": "Passo 2 de 2 · Busca no hotel e contato", "pick_date": "Escolha uma data para ver a disponibilidade.", "change": "Alterar", "adult": " adulto", "adults": " adultos", "kids": " crianças", "lead_ok": "Enviado! Confira seu e-mail (e a pasta de spam, por via das dúvidas). Também lembramos você antes da viagem.", "lead_err": "Não conseguimos enviar agora. Tente de novo em um minuto ou fale conosco no WhatsApp.", "lead_email": "Digite um e-mail válido.", "save_t": "Não vai reservar hoje? Salve este passeio", "save_p": "Enviamos por e-mail o horário de busca no seu hotel, o preço e o link para reservar. Sem pagamento.", "save_b": "Enviar", "close": "Fechar"}; S.de = {"book": "Jetzt buchen", "book_total": "Buchen & sicher bezahlen · {t}", "opening": "Sichere Zahlung wird geöffnet…", "err_pay": "Wir konnten die Zahlungsseite nicht öffnen. Tippen Sie auf „Vorher auf WhatsApp fragen“ und wir senden Ihnen sofort einen sicheren Zahlungslink.", "err_fields": "Bitte füllen Sie die markierten Felder aus.", "wa_msg": "Hallo! Ich möchte {tour} buchen", "wa_on": " am {d}", "wa_for": " für {a} Erwachsene(n)", "wa_kids": " und {c} Kind(er)", "date_ph": "Datum wählen", "pk_val_near": "Eingang eines Hotels in der Nähe von: ", "pk_val_meet": "Treffpunkt: por confirmar", "avail": "Verfügbarkeit prüfen", "brk": "{p} = {t} · keine Zusatzkosten", "brk_veh": "Gesamt {t} · keine Zusatzkosten", "child": " Kind", "children": " Kinder", "avail_ok": "Verfügbar am {d}", "step1": "Schritt 1 von 2 · Datum und Personen", "step2": "Schritt 2 von 2 · Abholung und Kontakt", "pick_date": "Wählen Sie ein Datum, um die Verfügbarkeit zu sehen.", "change": "Ändern", "adult": " Erwachsener", "adults": " Erwachsene", "kids": " Kinder", "lead_ok": "Gesendet! Schauen Sie in Ihr Postfach (und sicherheitshalber in den Spam-Ordner). Vor Ihrer Reise erinnern wir Sie noch einmal.", "lead_err": "Das Senden hat gerade nicht geklappt. Versuchen Sie es in einer Minute erneut oder schreiben Sie uns auf WhatsApp.", "lead_email": "Geben Sie eine gültige E-Mail ein.", "save_t": "Heute nicht buchen? Ausflug merken", "save_p": "Wir senden Ihnen per E-Mail die Abholzeit an Ihrem Hotel, den Preis und den Buchungslink. Ohne Zahlung.", "save_b": "Senden", "close": "Schließen"}; S.it = {"book": "Prenota ora", "book_total": "Prenota e paga in sicurezza · {t}", "opening": "Apertura del pagamento sicuro…", "err_pay": "Non siamo riusciti ad aprire la pagina di pagamento. Tocca «Chiedi prima su WhatsApp» e ti inviamo subito un link di pagamento sicuro.", "err_fields": "Compila i campi evidenziati.", "wa_msg": "Ciao! Vorrei prenotare {tour}", "wa_on": " per il {d}", "wa_for": " per {a} adulto/i", "wa_kids": " e {c} bambino/i", "date_ph": "Scegli una data", "pk_val_near": "Ingresso di un hotel vicino a: ", "pk_val_meet": "Punto d’incontro: por confirmar", "avail": "Verifica disponibilità", "brk": "{p} = {t} · nessun costo extra", "brk_veh": "Totale {t} · nessun costo extra", "child": " bambino", "children": " bambini", "avail_ok": "Disponibile il {d}", "step1": "Passo 1 di 2 · Data e persone", "step2": "Passo 2 di 2 · Prelievo e contatto", "pick_date": "Scegli una data per vedere la disponibilità.", "change": "Modifica", "adult": " adulto", "adults": " adulti", "kids": " bambini", "lead_ok": "Inviato! Controlla la tua casella (e lo spam, per sicurezza). Ti mandiamo anche un promemoria prima del viaggio.", "lead_err": "Non siamo riusciti a inviarlo ora. Riprova tra un minuto o scrivici su WhatsApp.", "lead_email": "Inserisci un’email valida.", "save_t": "Non prenoti oggi? Salva questa escursione", "save_p": "Ti inviamo via email l’orario di prelievo al tuo hotel, il prezzo e il link per prenotare. Nessun pagamento.", "save_b": "Invia", "close": "Chiudi"}; S.pl = {"book": "Zarezerwuj", "book_total": "Zarezerwuj i zapłać bezpiecznie · {t}", "opening": "Otwieramy bezpieczną płatność…", "err_pay": "Nie udało się otworzyć strony płatności. Dotknij „Zapytaj najpierw na WhatsAppie”, a od razu wyślemy Ci bezpieczny link do płatności.", "err_fields": "Uzupełnij zaznaczone pola.", "wa_msg": "Dzień dobry! Chcę zarezerwować: {tour}", "wa_on": " na {d}", "wa_for": " dla {a} dorosłych", "wa_kids": " i {c} dzieci", "date_ph": "Wybierz datę", "pk_val_near": "Wejście do hotelu w pobliżu: ", "pk_val_meet": "Punkt zbiórki: por confirmar", "avail": "Sprawdź dostępność", "brk": "{p} = {t} · bez dodatkowych opłat", "brk_veh": "Razem {t} · bez dodatkowych opłat", "child": " dziecko", "children": " dzieci", "avail_ok": "Dostępne {d}", "step1": "Krok 1 z 2 · Data i osoby", "step2": "Krok 2 z 2 · Odbiór i kontakt", "pick_date": "Wybierz datę, aby sprawdzić dostępność.", "change": "Zmień", "adult": " dorosły", "adults": " dorosłych", "kids": " dzieci", "lead_ok": "Wysłane! Sprawdź skrzynkę (i na wszelki wypadek folder spam). Przypomnimy Ci też przed podróżą.", "lead_err": "Nie udało się teraz wysłać. Spróbuj za minutę albo napisz do nas na WhatsAppie.", "lead_email": "Wpisz poprawny e-mail.", "save_t": "Nie rezerwujesz dziś? Zapisz tę wycieczkę", "save_p": "Wyślemy Ci e-mailem godzinę odbioru z Twojego hotelu, cenę i link do rezerwacji. Bez płatności.", "save_b": "Wyślij", "close": "Zamknij"};
  var XT = {"Pickup time to be confirmed: we send it by email and WhatsApp the day before.": {"fr": "Heure de prise en charge à confirmer : nous vous l’envoyons par e-mail et WhatsApp la veille.", "pt": "Horário de busca a confirmar: enviamos por e-mail e WhatsApp no dia anterior.", "de": "Abholzeit wird noch bestätigt: Wir senden sie Ihnen am Vortag per E-Mail und WhatsApp.", "it": "Orario di ritiro da confermare: te lo inviamo via e-mail e WhatsApp il giorno prima.", "pl": "Godzina odbioru do potwierdzenia: wyślemy ją e-mailem i przez WhatsApp dzień wcześniej."}, "Type your hotel to see your pickup time.": {"fr": "Indiquez votre hôtel pour voir votre heure de prise en charge.", "pt": "Digite seu hotel e veja seu horário de busca.", "de": "Geben Sie Ihr Hotel ein und sehen Sie Ihre Abholzeit.", "it": "Scrivi il tuo hotel e vedi il tuo orario di ritiro.", "pl": "Wpisz swój hotel, a zobaczysz godzinę odbioru."}, "That date has passed. Pick another one.": {"fr": "Cette date est passée. Choisissez-en une autre.", "pt": "Essa data já passou. Escolha outra.", "de": "Dieses Datum ist vorbei. Wählen Sie ein anderes.", "it": "Questa data è passata. Scegline un’altra.", "pl": "Ten termin już minął. Wybierz inny."}, "That date can’t be booked online.": {"fr": "Cette date ne peut pas être réservée en ligne.", "pt": "Essa data não pode ser reservada online.", "de": "Dieses Datum kann nicht online gebucht werden.", "it": "Questa data non si può prenotare online.", "pl": "Tego terminu nie można zarezerwować online."}, "Message us on WhatsApp and we’ll check": {"fr": "Écrivez-nous sur WhatsApp et nous vérifions", "pt": "Fale conosco no WhatsApp e consultamos", "de": "Schreiben Sie uns auf WhatsApp, wir prüfen das", "it": "Scrivici su WhatsApp e verifichiamo", "pl": "Napisz do nas na WhatsAppie, sprawdzimy"}, "Hi, is there space for ": {"fr": "Bonjour, y a-t-il de la place pour ", "pt": "Olá, tem vaga para ", "de": "Hallo, gibt es noch Platz für ", "it": "Ciao, c’è posto per ", "pl": "Dzień dobry, czy są miejsca na "}, "Tomorrow": {"fr": "Demain", "pt": "Amanhã", "de": "Morgen", "it": "Domani", "pl": "Jutro"}, "Day after": {"fr": "Après-demain", "pt": "Depois de amanhã", "de": "Übermorgen", "it": "Dopodomani", "pl": "Pojutrze"}, "For tomorrow? You can still book tonight, even late.": {"fr": "Pour demain ? Vous pouvez encore réserver ce soir, même tard.", "pt": "Para amanhã? Ainda pode reservar hoje à noite, mesmo tarde.", "de": "Für morgen? Sie können heute Abend noch buchen, auch spät.", "it": "Per domani? Puoi ancora prenotare stasera, anche tardi.", "pl": "Na jutro? Możesz jeszcze zarezerwować dziś wieczorem, nawet późno."}, "Min. 4 people from your hotel · Book on WhatsApp": {"fr": "Min. 4 personnes depuis votre hôtel · Réserver sur WhatsApp", "pt": "Mín. 4 pessoas do seu hotel · Reservar pelo WhatsApp", "de": "Min. 4 Personen ab Ihrem Hotel · Über WhatsApp buchen", "it": "Min. 4 persone dal tuo hotel · Prenota su WhatsApp", "pl": "Min. 4 osoby z Twojego hotelu · Zarezerwuj przez WhatsApp"}, "Hi, is there space for tomorrow?": {"fr": "Bonjour, y a-t-il de la place pour demain ?", "pt": "Olá, tem vaga para amanhã?", "de": "Hallo, gibt es für morgen noch Platz?", "it": "Ciao, c’è posto per domani?", "pl": "Dzień dobry, czy są miejsca na jutro?"}, "Choose an option": {"fr": "Choisissez une option", "pt": "Escolha uma opção", "de": "Option wählen", "it": "Scegli un’opzione", "pl": "Wybierz opcję"}, "Remove ": {"fr": "Retirer ", "pt": "Remover ", "de": "Entfernen: ", "it": "Rimuovi ", "pl": "Usuń "}, "Add ": {"fr": "Ajouter ", "pt": "Adicionar ", "de": "Hinzufügen: ", "it": "Aggiungi ", "pl": "Dodaj "}, ". Departure ": {"fr": ". Départ ", "pt": ". Saída ", "de": ". Abfahrt ", "it": ". Partenza ", "pl": ". Wyjazd "}, " (pickup ": {"fr": " (prise en charge ", "pt": " (busca ", "de": " (Abholung ", "it": " (prelievo ", "pl": " (odbiór "}, "Uvero Alto and Cap Cana hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, minimum 4 people.": {"fr": "Hôtels d’Uvero Alto et de Cap Cana : 85 $ par adulte / 42,50 $ par enfant, prise en charge directe à votre hôtel, minimum 4 personnes.", "pt": "Hotéis de Uvero Alto e Cap Cana: US$ 85 por adulto / US$ 42,50 por criança, busca direto no seu hotel, mínimo 4 pessoas.", "de": "Hotels in Uvero Alto und Cap Cana: $85 pro Erwachsenem / $42.50 pro Kind, Abholung direkt an Ihrem Hotel, mindestens 4 Personen.", "it": "Hotel di Uvero Alto e Cap Cana: $85 per adulto / $42.50 per bambino, prelievo diretto al tuo hotel, minimo 4 persone.", "pl": "Hotele w Uvero Alto i Cap Cana: $85 za dorosłego / $42.50 za dziecko, odbiór bezpośrednio z Twojego hotelu, minimum 4 osoby."}, "Departure": {"fr": "Départ", "pt": "Saída", "de": "Abfahrt", "it": "Partenza", "pl": "Wyjazd"}, "Pickup time at your hotel: ": {"fr": "Heure de prise en charge à votre hôtel : ", "pt": "Horário de busca no seu hotel: ", "de": "Abholzeit an Ihrem Hotel: ", "it": "Orario di prelievo al tuo hotel: ", "pl": "Godzina odbioru z Twojego hotelu: "}, "Sunset ride from 4:00 to 6:00 PM. We confirm your hotel pickup time on WhatsApp.": {"fr": "Balade au coucher du soleil de 16 h à 18 h. Nous confirmons l’heure de prise en charge sur WhatsApp.", "pt": "Passeio ao pôr do sol das 16h às 18h. Confirmamos o horário de busca no WhatsApp.", "de": "Ausritt zum Sonnenuntergang von 16 bis 18 Uhr. Die Abholzeit bestätigen wir auf WhatsApp.", "it": "Passeggiata al tramonto dalle 16:00 alle 18:00. Confermiamo l’orario di prelievo su WhatsApp.", "pl": "Przejażdżka o zachodzie słońca od 16:00 do 18:00. Godzinę odbioru potwierdzamy na WhatsAppie."}, "We confirm your pickup time on WhatsApp.": {"fr": "Nous confirmons votre heure de prise en charge sur WhatsApp.", "pt": "Confirmamos seu horário de busca no WhatsApp.", "de": "Wir bestätigen Ihre Abholzeit auf WhatsApp.", "it": "Confermiamo l’orario di prelievo su WhatsApp.", "pl": "Godzinę odbioru potwierdzamy na WhatsAppie."}, "The 3:00 PM boat is adults only (18+). With children, choose the 12:00 PM family boat.": {"fr": "Le bateau de 15 h est réservé aux adultes (18+). Avec des enfants, choisissez le bateau familial de 12 h.", "pt": "O barco das 15h é só para adultos (18+). Com crianças, escolha o barco familiar das 12h.", "de": "Das Boot um 15 Uhr ist nur für Erwachsene (18+). Mit Kindern wählen Sie das Familienboot um 12 Uhr.", "it": "La barca delle 15:00 è solo per adulti (18+). Con bambini scegli la barca per famiglie delle 12:00.", "pl": "Łódź o 15:00 jest tylko dla dorosłych (18+). Z dziećmi wybierz rodzinną łódź o 12:00."}, "From Uvero Alto and Cap Cana hotels this tour runs with 4 people or more. Message us on WhatsApp and we will help you.": {"fr": "Depuis les hôtels d’Uvero Alto et de Cap Cana, cette excursion part à partir de 4 personnes. Écrivez-nous sur WhatsApp et nous vous aidons.", "pt": "Dos hotéis de Uvero Alto e Cap Cana este passeio sai a partir de 4 pessoas. Fale conosco no WhatsApp e ajudamos você.", "de": "Ab Hotels in Uvero Alto und Cap Cana findet dieser Ausflug ab 4 Personen statt. Schreiben Sie uns auf WhatsApp, wir helfen Ihnen.", "it": "Dagli hotel di Uvero Alto e Cap Cana questa escursione parte con almeno 4 persone. Scrivici su WhatsApp e ti aiutiamo.", "pl": "Z hoteli w Uvero Alto i Cap Cana ta wycieczka odbywa się od 4 osób. Napisz do nas na WhatsAppie, pomożemy."}, " · $85 per adult, min. 4 people": {"fr": " · 85 $ par adulte, min. 4 personnes", "pt": " · US$ 85 por adulto, mín. 4 pessoas", "de": " · $85 pro Erwachsenem, mind. 4 Personen", "it": " · $85 per adulto, min. 4 persone", "pl": " · $85 za dorosłego, min. 4 osoby"}, "Photo": {"fr": "Photo", "pt": "Foto", "de": "Foto", "it": "Foto", "pl": "Zdjęcie"}, "Close": {"fr": "Fermer", "pt": "Fechar", "de": "Schließen", "it": "Chiudi", "pl": "Zamknij"}, "Previous": {"fr": "Précédente", "pt": "Anterior", "de": "Zurück", "it": "Precedente", "pl": "Poprzednie"}, "Next": {"fr": "Suivante", "pt": "Próxima", "de": "Weiter", "it": "Successiva", "pl": "Następne"}, "Pick a date · $": {"fr": "Choisir une date · $", "pt": "Escolha a data · US$ ", "de": "Datum wählen · $", "it": "Scegli una data · $", "pl": "Wybierz datę · $"}, " per adult": {"fr": " par adulte", "pt": " por adulto", "de": " pro Erwachsenem", "it": " a persona adulta", "pl": " za osobę dorosłą"}, "Your payment wasn’t completed, so the tour isn’t booked yet. You can try again or message us.": {"fr": "Le paiement n’a pas abouti, l’excursion n’est donc pas encore réservée. Vous pouvez réessayer ou nous écrire.", "pt": "O pagamento não foi concluído, então o passeio ainda não está reservado. Você pode tentar de novo ou falar conosco.", "de": "Ihre Zahlung wurde nicht abgeschlossen, der Ausflug ist also noch nicht gebucht. Versuchen Sie es erneut oder schreiben Sie uns.", "it": "Il pagamento non è stato completato, quindi l’escursione non è ancora prenotata. Puoi riprovare o scriverci.", "pl": "Płatność nie została zakończona, więc wycieczka nie jest jeszcze zarezerwowana. Możesz spróbować ponownie albo do nas napisać."}, "Need it for tomorrow?": {"fr": "Besoin pour demain ?", "pt": "Precisa para amanhã?", "de": "Für morgen?", "it": "Ti serve per domani?", "pl": "Potrzebujesz na jutro?"}, "Message us and we’ll check with the operator": {"fr": "Écrivez-nous et nous vérifions avec l’opérateur", "pt": "Fale conosco e consultamos o operador", "de": "Schreiben Sie uns, wir fragen beim Veranstalter nach", "it": "Scrivici e verifichiamo con l’operatore", "pl": "Napisz do nas, sprawdzimy u organizatora"}, "Pickup at your hotel: ": {"fr": "Prise en charge à votre hôtel : ", "pt": "Busca no seu hotel: ", "de": "Abholung an Ihrem Hotel: ", "it": "Prelievo al tuo hotel: ", "pl": "Odbiór z Twojego hotelu: "}, " (we confirm on WhatsApp the day before)": {"fr": " (nous la confirmons sur WhatsApp la veille)", "pt": " (confirmamos pelo WhatsApp na véspera)", "de": " (wir bestätigen sie am Vortag auf WhatsApp)", "it": " (te lo confermiamo su WhatsApp il giorno prima)", "pl": " (potwierdzamy na WhatsAppie dzień wcześniej)"}, "Your pickup: ": {"fr": "Votre prise en charge : ", "pt": "Sua busca: ", "de": "Ihre Abholung: ", "it": "Il tuo prelievo: ", "pl": "Twój odbiór: "}, ". We confirm it on WhatsApp the day before.": {"fr": ". Nous la confirmons sur WhatsApp la veille.", "pt": ". Confirmamos pelo WhatsApp na véspera.", "de": ". Wir bestätigen sie am Vortag auf WhatsApp.", "it": ". Te lo confermiamo su WhatsApp il giorno prima.", "pl": ". Potwierdzamy na WhatsAppie dzień wcześniej."}, " From Uvero Alto and Cap Cana hotels: $85 per adult, $42.50 children 5–8, minimum 4 people.": {"fr": " Depuis les hôtels d’Uvero Alto et de Cap Cana : 85 $ par adulte, 42,50 $ enfants de 5 à 8 ans, minimum 4 personnes.", "pt": " Dos hotéis de Uvero Alto e Cap Cana: US$ 85 por adulto, US$ 42,50 crianças de 5 a 8 anos, mínimo 4 pessoas.", "de": " Ab Hotels in Uvero Alto und Cap Cana: $85 pro Erwachsenem, $42.50 Kinder 5–8 Jahre, mindestens 4 Personen.", "it": " Dagli hotel di Uvero Alto e Cap Cana: $85 per adulto, $42.50 bambini 5–8 anni, minimo 4 persone.", "pl": " Z hoteli w Uvero Alto i Cap Cana: $85 za dorosłego, $42.50 dzieci 5–8 lat, minimum 4 osoby."}, ". My date: ": {"fr": ". Ma date : ", "pt": ". Minha data: ", "de": ". Mein Datum: ", "it": ". La mia data: ", "pl": ". Mój termin: "}, " (we confirm it by email the day before)": {"fr": " (nous la confirmons par e-mail la veille)", "pt": " (confirmamos por e-mail na véspera)", "de": " (wir bestätigen sie am Vortag per E-Mail)", "it": " (te lo confermiamo via e-mail il giorno prima)", "pl": " (potwierdzamy e-mailem dzień wcześniej)"}, ". We confirm it by email the day before.": {"fr": ". Nous la confirmons par e-mail la veille.", "pt": ". Confirmamos por e-mail na véspera.", "de": ". Wir bestätigen sie am Vortag per E-Mail.", "it": ". Te lo confermiamo via e-mail il giorno prima.", "pl": ". Potwierdzamy e-mailem dzień wcześniej."}, "We confirm your pickup time by email.": {"fr": "Nous confirmons votre heure de prise en charge par e-mail.", "pt": "Confirmamos seu horário de busca por e-mail.", "de": "Wir bestätigen Ihre Abholzeit per E-Mail.", "it": "Confermiamo l’orario di prelievo via e-mail.", "pl": "Godzinę odbioru potwierdzamy e-mailem."}, "When are you going?": {"fr": "Vous y allez quand ?", "pt": "Quando você vai?", "de": "Wann geht es los?", "it": "Quando ci vai?", "pl": "Kiedy jedziesz?"}, "Other date": {"fr": "Autre date", "pt": "Outra data", "de": "Anderes Datum", "it": "Altra data", "pl": "Inny termin"}, "I booked {t} for {d}. If you are coming, book your spot here for the same date": {"fr": "J'ai réservé {t} pour le {d}. Si tu viens, réserve ta place ici pour la même date", "pt": "Reservei {t} para {d}. Se você vem, reserve seu lugar aqui para a mesma data", "de": "Ich habe {t} für {d} gebucht. Wenn du mitkommst, buche deinen Platz hier für dasselbe Datum", "it": "Ho prenotato {t} per {d}. Se vieni, prenota qui il tuo posto per la stessa data", "pl": "Rezerwacja: {t}, {d}. Jeśli jedziesz, zarezerwuj tutaj swoje miejsce na ten sam dzień"}, "the tour": {"fr": "l'excursion", "pt": "o passeio", "de": "die Tour", "it": "l'escursione", "pl": "wycieczka"}, " and the same hotel": {"fr": " et le même hôtel", "pt": " e o mesmo hotel", "de": " und dasselbe Hotel", "it": " e lo stesso hotel", "pl": " i ten sam hotel"}, "Is anyone else coming with you?": {"fr": "D'autres personnes viennent avec vous ?", "pt": "Mais alguém vai com você?", "de": "Kommt noch jemand mit?", "it": "Viene qualcun altro con te?", "pl": "Czy ktoś jeszcze jedzie z Tobą?"}, "Send them this link: the tour, the date and your hotel are already filled in.": {"fr": "Envoyez-leur ce lien : l'excursion, la date et votre hôtel sont déjà remplis.", "pt": "Envie este link: o passeio, a data e o seu hotel já estão preenchidos.", "de": "Senden Sie diesen Link: Tour, Datum und Ihr Hotel sind schon eingetragen.", "it": "Manda questo link: escursione, data e hotel sono già inseriti.", "pl": "Wyślij ten link: wycieczka, data i Twój hotel są już wpisane."}, "Send them this link: the tour and the date are already filled in.": {"fr": "Envoyez-leur ce lien : l'excursion et la date sont déjà remplies.", "pt": "Envie este link: o passeio e a data já estão preenchidos.", "de": "Senden Sie diesen Link: Tour und Datum sind schon eingetragen.", "it": "Manda questo link: escursione e data sono già inserite.", "pl": "Wyślij ten link: wycieczka i data są już wpisane."}, " Everyone pays for their own spot.": {"fr": " Chacun paie sa place.", "pt": " Cada um paga o seu lugar.", "de": " Jeder zahlt seinen eigenen Platz.", "it": " Ognuno paga il proprio posto.", "pl": " Każdy płaci za swoje miejsce."}, "Send the link": {"fr": "Envoyer le lien", "pt": "Enviar o link", "de": "Link senden", "it": "Manda il link", "pl": "Wyślij link"}, "Copy link": {"fr": "Copier le lien", "pt": "Copiar link", "de": "Link kopieren", "it": "Copia il link", "pl": "Kopiuj link"}, "Copied": {"fr": "Copié", "pt": "Copiado", "de": "Kopiert", "it": "Copiato", "pl": "Skopiowano"}, "There are no catamaran departures that day (holiday). Please pick another date.": {"fr": "Il n’y a pas de départ en catamaran ce jour-là (jour férié). Choisissez une autre date.", "pt": "Não há saídas de catamarã nesse dia (feriado). Escolha outra data.", "de": "An diesem Tag fährt kein Katamaran (Feiertag). Bitte wählen Sie ein anderes Datum.", "it": "Quel giorno non ci sono partenze in catamarano (festivo). Scegli un’altra data.", "pl": "Tego dnia nie ma rejsów katamaranem (święto). Wybierz inny termin."}};
  function lg(x) { x = (x || '').slice(0, 2).toLowerCase(); return /^(es|fr|pt|de|it|pl)$/.test(x) ? x : 'en'; }
  (function (x) { for (var l in x) S[l] = x[l]; })({"fr": {"book": "Réserver", "book_total": "Réserver et payer en sécurité · {t}", "opening": "Ouverture du paiement sécurisé…", "err_pay": "Nous n’avons pas pu ouvrir la page de paiement. Écrivez-nous à info@excursionscancun.net et nous vous envoyons tout de suite un lien de paiement sécurisé.", "err_fields": "Remplissez les champs signalés.", "wa_msg": "Bonjour ! Je voudrais réserver {tour}", "wa_on": " le {d}", "wa_for": " pour {a} adulte(s)", "wa_kids": " et {c} enfant(s)", "date_ph": "Choisissez une date", "pk_val_near": "Entrée d’un hôtel près de : ", "pk_val_meet": "Point de rendez-vous : à confirmer", "avail": "Voir les disponibilités", "brk": "{p} = {t} · sans frais en plus", "brk_veh": "Total {t} · sans frais en plus", "child": " enfant", "children": " enfants", "avail_ok": "Disponible le {d}", "step1": "Étape 1 sur 2 · Date et personnes", "step2": "Étape 2 sur 2 · Prise en charge et contact", "pick_date": "Choisissez une date pour voir les disponibilités.", "change": "Modifier", "adult": " adulte", "adults": " adultes", "kids": " enfants", "lead_ok": "Envoyé ! Vérifiez votre boîte mail (et les spams, au cas où). Nous vous ferons aussi un rappel avant votre voyage.", "lead_err": "Envoi impossible pour le moment. Réessayez dans une minute ou écrivez à info@excursionscancun.net.", "lead_email": "Saisissez un e-mail valide.", "save_t": "Vous ne réservez pas aujourd’hui ? Gardez cette excursion", "save_p": "Nous vous envoyons par e-mail l’heure de prise en charge de votre hôtel, le prix et le lien pour réserver. Sans paiement.", "save_b": "Envoyer", "close": "Fermer"}, "pt": {"book": "Reservar", "book_total": "Reservar e pagar com segurança · {t}", "opening": "Abrindo o pagamento seguro…", "err_pay": "Não conseguimos abrir a página de pagamento. Escreva para info@excursionscancun.net e enviamos um link de pagamento seguro na hora.", "err_fields": "Preencha os campos marcados.", "wa_msg": "Olá! Quero reservar {tour}", "wa_on": " para o dia {d}", "wa_for": " para {a} adulto(s)", "wa_kids": " e {c} criança(s)", "date_ph": "Escolha uma data", "pk_val_near": "Entrada de hotel perto de: ", "pk_val_meet": "Ponto de encontro: a confirmar", "avail": "Ver disponibilidade", "brk": "{p} = {t} · sem taxas extras", "brk_veh": "Total {t} · sem taxas extras", "child": " criança", "children": " crianças", "avail_ok": "Disponível em {d}", "step1": "Passo 1 de 2 · Data e pessoas", "step2": "Passo 2 de 2 · Busca e contato", "pick_date": "Escolha uma data para ver a disponibilidade.", "change": "Alterar", "adult": " adulto", "adults": " adultos", "kids": " crianças", "lead_ok": "Enviado! Confira seu e-mail (e a pasta de spam, por via das dúvidas). Também lembramos você antes da viagem.", "lead_err": "Não conseguimos enviar agora. Tente de novo em um minuto ou escreva para info@excursionscancun.net.", "lead_email": "Digite um e-mail válido.", "save_t": "Não vai reservar hoje? Guarde este passeio", "save_p": "Enviamos por e-mail o horário de busca do seu hotel, o preço e o link para reservar. Sem pagamento.", "save_b": "Enviar", "close": "Fechar"}, "de": {"book": "Jetzt buchen", "book_total": "Sicher buchen und zahlen · {t}", "opening": "Sichere Zahlung wird geöffnet…", "err_pay": "Die Zahlungsseite ließ sich nicht öffnen. Schreiben Sie an info@excursionscancun.net und wir schicken Ihnen sofort einen sicheren Zahlungslink.", "err_fields": "Bitte füllen Sie die markierten Felder aus.", "wa_msg": "Hallo! Ich möchte {tour} buchen", "wa_on": " am {d}", "wa_for": " für {a} Erwachsene(n)", "wa_kids": " und {c} Kind(er)", "date_ph": "Datum wählen", "pk_val_near": "Eingang eines Hotels nahe: ", "pk_val_meet": "Treffpunkt: wird bestätigt", "avail": "Verfügbarkeit prüfen", "brk": "{p} = {t} · keine Zusatzgebühren", "brk_veh": "Gesamt {t} · keine Zusatzgebühren", "child": " Kind", "children": " Kinder", "avail_ok": "Verfügbar am {d}", "step1": "Schritt 1 von 2 · Datum und Personen", "step2": "Schritt 2 von 2 · Abholung und Kontakt", "pick_date": "Wählen Sie ein Datum, um die Verfügbarkeit zu sehen.", "change": "Ändern", "adult": " Erwachsener", "adults": " Erwachsene", "kids": " Kinder", "lead_ok": "Gesendet! Schauen Sie in Ihr Postfach (und sicherheitshalber in den Spam-Ordner). Wir erinnern Sie auch vor Ihrer Reise.", "lead_err": "Senden gerade nicht möglich. Versuchen Sie es in einer Minute erneut oder schreiben Sie an info@excursionscancun.net.", "lead_email": "Geben Sie eine gültige E-Mail ein.", "save_t": "Heute nicht buchen? Tour merken", "save_p": "Wir schicken Ihnen per E-Mail die Abholzeit Ihres Hotels, den Preis und den Buchungslink. Keine Zahlung.", "save_b": "Senden", "close": "Schließen"}, "it": {"book": "Prenota ora", "book_total": "Prenota e paga in sicurezza · {t}", "opening": "Apertura del pagamento sicuro…", "err_pay": "Non siamo riusciti ad aprire la pagina di pagamento. Scrivici a info@excursionscancun.net e ti mandiamo subito un link di pagamento sicuro.", "err_fields": "Compila i campi evidenziati.", "wa_msg": "Ciao! Vorrei prenotare {tour}", "wa_on": " per il {d}", "wa_for": " per {a} adulto/i", "wa_kids": " e {c} bambino/i", "date_ph": "Scegli una data", "pk_val_near": "Ingresso di un hotel vicino a: ", "pk_val_meet": "Punto d’incontro: da confermare", "avail": "Verifica disponibilità", "brk": "{p} = {t} · nessun costo extra", "brk_veh": "Totale {t} · nessun costo extra", "child": " bambino", "children": " bambini", "avail_ok": "Disponibile il {d}", "step1": "Passo 1 di 2 · Data e persone", "step2": "Passo 2 di 2 · Ritiro e contatto", "pick_date": "Scegli una data per vedere la disponibilità.", "change": "Modifica", "adult": " adulto", "adults": " adulti", "kids": " bambini", "lead_ok": "Inviato! Controlla la tua e-mail (e la cartella spam, per sicurezza). Ti ricordiamo anche prima del viaggio.", "lead_err": "Non riusciamo a inviarlo ora. Riprova tra un minuto o scrivi a info@excursionscancun.net.", "lead_email": "Inserisci un’e-mail valida.", "save_t": "Non prenoti oggi? Salva questo tour", "save_p": "Ti mandiamo via e-mail l’orario di ritiro del tuo hotel, il prezzo e il link per prenotare. Nessun pagamento.", "save_b": "Invia", "close": "Chiudi"}, "pl": {"book": "Zarezerwuj", "book_total": "Zarezerwuj i zapłać bezpiecznie · {t}", "opening": "Otwieranie bezpiecznej płatności…", "err_pay": "Nie udało się otworzyć strony płatności. Napisz na info@excursionscancun.net, a od razu wyślemy bezpieczny link do płatności.", "err_fields": "Uzupełnij zaznaczone pola.", "wa_msg": "Dzień dobry! Chcę zarezerwować {tour}", "wa_on": " na {d}", "wa_for": " dla {a} dorosłych", "wa_kids": " i {c} dzieci", "date_ph": "Wybierz datę", "pk_val_near": "Wejście do hotelu w pobliżu: ", "pk_val_meet": "Miejsce spotkania: do potwierdzenia", "avail": "Sprawdź dostępność", "brk": "{p} = {t} · bez dodatkowych opłat", "brk_veh": "Razem {t} · bez dodatkowych opłat", "child": " dziecko", "children": " dzieci", "avail_ok": "Dostępne {d}", "step1": "Krok 1 z 2 · Data i osoby", "step2": "Krok 2 z 2 · Odbiór i kontakt", "pick_date": "Wybierz datę, aby sprawdzić dostępność.", "change": "Zmień", "adult": " dorosły", "adults": " dorosłych", "kids": " dzieci", "lead_ok": "Wysłane! Sprawdź skrzynkę (i na wszelki wypadek folder spam). Przypomnimy Ci też przed wyjazdem.", "lead_err": "Nie udało się teraz wysłać. Spróbuj za minutę lub napisz na info@excursionscancun.net.", "lead_email": "Wpisz poprawny e-mail.", "save_t": "Nie rezerwujesz dziś? Zapisz tę wycieczkę", "save_p": "Wyślemy Ci e-mailem godzinę odbioru z Twojego hotelu, cenę i link do rezerwacji. Bez płatności.", "save_b": "Wyślij", "close": "Zamknij"}});
  var PL = lg(document.documentElement.lang);
  function X(l, es, en) { l = lg(l); if (l === 'es') return es; if (l === 'en') return en; var d = XT[en]; return d && d[l] ? d[l] : en; }

  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  function money(n) { return '$' + (n % 1 ? n.toFixed(2) : String(n)).replace(/\B(?=(\d{3})+(?!\d))/g, ','); }
  // Earliest bookable day, in Cancún time (UTC-4, no DST): tomorrow, or the day after once it's past CUTOFF_H.
  // The operator needs the booking the evening before, so late-night bookings for the next morning are blocked.
  var CUTOFF_H = 24; // el operador cierra 2 h antes de cada salida: mañana se puede reservar toda la noche (30-nov)
  function firstDay() { var rd = new Date(Date.now() - 5 * 3600 * 1000);
    return new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate() + (rd.getUTCHours() >= CUTOFF_H ? 2 : 1)); }
  // 24-dic: días sin salida del operador (API del operador: todas las salidas CLOSED el 25-dic y el 1-ene). Cerrados en calendario,
  // atajos, ?date= y validación. Prueba: tools/check_dias_cerrados_24dic.js. Volver a abrir = quitar la fecha de aquí.
  var CLOSED_D = { '2026-12-25': 1, '2027-01-01': 1 };
  function isClosed(s) { return !!CLOSED_D[s]; }
  function lateCut() { return new Date(Date.now() - 5 * 3600 * 1000).getUTCHours() >= CUTOFF_H; }
  function tomorrow() { var d = firstDay(); var m = d.getMonth() + 1, day = d.getDate();
    return d.getFullYear() + '-' + (m < 10 ? '0' : '') + m + '-' + (day < 10 ? '0' : '') + day; }
  function waLink(text) { return 'https://wa.me/' + WA + '?text=' + encodeURIComponent(text); }
  // 10-dic (port PC #290): en el paso 2 el botón pagar va dentro de .pay-row junto al botón WhatsApp
  function payAnc(b) { return (b && b.parentNode && b.parentNode.classList && b.parentNode.classList.contains('pay-row')) ? b.parentNode : b; }
  // Google Ads secondary counters (observation only, not used for bidding)
  // Origen de la visita (primer toque, 30 días): anuncio, ChatGPT, Google, Instagram o directo.
  var SRC = (function () {
    var cur = '';
    try {
      var u = new URLSearchParams(window.location.search.replace(/&amp;/g, '&')), r = document.referrer, h = ''; // 29-dic: ChatGPT a veces copia el enlace con &amp;utm_source
      try { h = r ? new URL(r).hostname.replace(/^www\./, '') : ''; } catch (e) {}
      if (u.get('gclid') || u.get('gbraid') || u.get('wbraid') || u.get('gad_source')) cur = 'google-ads' + (u.get('gad_campaignid') ? ' ' + u.get('gad_campaignid') : '');
      else if (u.get('fbclid')) cur = 'meta';
      else if (u.get('utm_source')) cur = u.get('utm_source') + (u.get('utm_medium') ? '/' + u.get('utm_medium') : '') + (u.get('utm_campaign') ? '/' + u.get('utm_campaign') : '');
      else if (h && h.indexOf('excursionscancun.net') < 0 && h.indexOf('stripe.com') < 0) cur = 'ref ' + h;
      if (cur) cur += ' > ' + window.location.pathname;
      var old = null; try { old = JSON.parse(localStorage.getItem('epc_src') || 'null'); } catch (e) {}
      var fresh = old && (Date.now() - old.t) < 30 * 864e5;
      if (cur && !fresh) { old = { s: cur, t: Date.now() }; fresh = true; }
      if (!fresh) { old = { s: 'directo > ' + window.location.pathname, t: Date.now() }; }
      localStorage.setItem('epc_src', JSON.stringify(old));
      // ID del clic de Google (último clic, 90 días) para importar a Google Ads las ventas cerradas por WhatsApp.
      var gid = u.get('gclid') || u.get('gbraid') || u.get('wbraid') || '', gk = u.get('gclid') ? 'gclid' : u.get('gbraid') ? 'gbraid' : u.get('wbraid') ? 'wbraid' : '', gc = null;
      if (gid && /^[\w-]{10,200}$/.test(gid)) { gc = { k: gk, g: gid, t: Date.now() }; localStorage.setItem('epc_gclid', JSON.stringify(gc)); }
      else { try { gc = JSON.parse(localStorage.getItem('epc_gclid') || 'null'); } catch (e) {} if (gc && (Date.now() - gc.t) > 90 * 864e5) gc = null; }
      var gs = gc && gc.g ? ' | ' + gc.k + ':' + gc.g : '';
      return (old.s + (cur && cur !== old.s ? ' | ultimo: ' + cur : '')).slice(0, 200) + gs;
    } catch (e) { return (cur || 'directo').slice(0, 200); }
  })();
  function ev(name) { try { if (typeof window.clarity === 'function') window.clarity('event', name); } catch (e) {} }
  function fbev(name) { try { if (typeof window.fbq === 'function') window.fbq('track', name); } catch (e) {} }
  function conv(label) { try { if (typeof window.gtag === 'function') window.gtag('event', 'conversion', { send_to: 'AW-18525941849/' + label }); } catch (e) {} }
  var CV_BOOK = 'JUcZCPfonaUdENng7YFF', CV_WA = 'Qk6_CPronaUdENng7YFF';
  document.addEventListener('click', function (e) {
    var l = e.target && e.target.closest ? e.target.closest('a[href*="wa.me/"]') : null;
    if (l) { waFix(l); conv(CV_WA); ev('whatsapp_click'); waLog(l); waBack.t = Date.now(); waBack.href = l.href; }
  }, true);
  // Mensaje de WhatsApp siempre completo y listo para enviar: sin chat vacío ni frases a medio llenar
  // ("Mi hotel es ", "___"). Agrega tour, fecha y personas si el visitante ya los eligió en la página.
  var WA_END = { es: '¿Me envían el link de pago?', en: 'Can you send me the payment link?', fr: 'Pouvez-vous m’envoyer le lien de paiement ?', pt: 'Podem me enviar o link de pagamento?', de: 'Können Sie mir den Zahlungslink schicken?', it: 'Potete inviarmi il link di pagamento?', pl: 'Czy możecie wysłać mi link do płatności?' };
  var WA_GEN = { es: 'una excursión', en: 'a tour', fr: 'une excursion', pt: 'um passeio', de: 'einen Ausflug', it: 'un’escursione', pl: 'wycieczkę' };
  function waFix(a) {
    try {
      if (a.hasAttribute('data-wa-raw')) return; // texto prellenado a propósito (landing "mañana": "Mi hotel es "), no se reescribe
      var u = new URL(a.href), txt = (u.searchParams.get('text') || '').trim(), L = lg(document.documentElement.lang), T = S[L] || S.en;
      var bad = /(_{2,}|(hotel is|hotel es|hotel:|my date:|mi fecha:|meu hotel é|mon hôtel est|mein hotel ist|il mio hotel è|mój hotel to)\s*:?\s*\.?$)/i;
      if (txt && !bad.test(txt) && (/\?\s*$|\d/.test(txt) || /pregunta|question|dúvida|pergunta|Frage|domanda|pytanie/i.test(txt))) return;
      var f = (a.closest && a.closest('form.bk, .qk')) || document.querySelector('form.bk[data-tour-l], .qk[data-tour-l]');
      var g = function (n) { var x = f ? f.querySelector('[name=' + n + ']') : null; return x && x.value ? String(x.value) : ''; };
      var parts = txt.replace(/([.!?])\s+/g, '$1\n').split('\n').filter(function (p) { return p && !/_{2,}/.test(p) && !bad.test(p); });
      var out = parts.join(' ').replace(/\s*[.,:]\s*$/, '');
      if (!out) out = T.wa_msg.replace('{tour}', (f && f.dataset.tourL) || WA_GEN[L]);
      var d = g('date'), ad = parseInt(g('adults'), 10) || 0, ch = parseInt(g('children'), 10) || 0;
      if (d && out.indexOf(fmtDate(d, L)) < 0) out += T.wa_on.replace('{d}', fmtDate(d, L));
      if (d && ad && !/\d+\s*(adult|adulto|adulte|Erwachsen|dorosł)/i.test(out)) out += T.wa_for.replace('{a}', ad) + (ch ? T.wa_kids.replace('{c}', ch) + KR(f && f.querySelector('[name=children]')) : '');
      out = out.replace(/[.!]?$/, '. ') + WA_END[L];
      u.searchParams.set('text', out); a.href = u.toString();
    } catch (e) {}
  }
  // Si vuelve a la página después de tocar WhatsApp, le ofrecemos reservar aquí mismo (como Brandi: pagó sola en 75 s).
  // Si vuelve a la página después de tocar WhatsApp: muchos abren WhatsApp y no tocan Enviar (17-nov: 3 de 10; 22-nov Dreams Royal Beach).
  // Le recordamos que el mensaje ya está escrito y le damos el mismo enlace otra vez; donde hay formulario, también Reservar aquí.
  // Sofía no escribe primero (regla de Meta): el cliente es quien envía. En todas las páginas, no solo las que tienen formulario.
  var waBack = { t: 0, shown: false, href: '' };
  document.addEventListener('visibilitychange', function () {
    try {
      if (document.visibilityState !== 'visible' || waBack.shown || !waBack.t || Date.now() - waBack.t > 15 * 60e3 || Date.now() - waBack.t < 4000) return;
      var bk = document.getElementById('bk-side');
      waBack.shown = true; ev('wa_back_offer');
      var L = lg(document.documentElement.lang);
      var msg = { es: '¿No llegaste a enviar el mensaje? Ya está escrito: ábrelo y toca Enviar. Te respondemos en segundos.', en: 'Didn’t send the message? It’s already written: open it and tap Send. We reply in seconds.', fr: 'Message pas envoyé ? Il est déjà écrit : ouvrez-le et touchez Envoyer. Nous répondons en quelques secondes.', pt: 'Não chegou a enviar a mensagem? Ela já está escrita: abra e toque em Enviar. Respondemos em segundos.', de: 'Nachricht nicht gesendet? Sie ist schon geschrieben: öffnen und auf Senden tippen. Wir antworten in Sekunden.', it: 'Non hai inviato il messaggio? È già scritto: aprilo e tocca Invia. Rispondiamo in pochi secondi.', pl: 'Nie wysłałeś wiadomości? Jest już napisana: otwórz ją i dotknij Wyślij. Odpowiadamy w kilka sekund.' }[L];
      var wtx = { es: 'Abrir WhatsApp', en: 'Open WhatsApp', fr: 'Ouvrir WhatsApp', pt: 'Abrir WhatsApp', de: 'WhatsApp öffnen', it: 'Apri WhatsApp', pl: 'Otwórz WhatsApp' }[L];
      var bar = document.createElement('div'), p = document.createElement('span'), acts = document.createElement('span'), w = document.createElement('a'), x = document.createElement('button');
      bar.className = 'wa-back'; bar.setAttribute('role', 'status'); p.className = 'wa-back-t'; p.textContent = msg; acts.className = 'wa-back-a';
      w.className = 'btn btn-wa wa-back-w'; w.href = waBack.href || ('https://wa.me/' + WA); w.target = '_blank'; w.rel = 'noopener'; w.textContent = wtx;
      w.addEventListener('click', function () { ev('wa_back_resend'); bar.remove(); });
      acts.appendChild(w);
      if (bk) {
        var b = document.createElement('a'); b.className = 'btn btn-sea'; b.href = '#bk-side'; b.textContent = (S[L] || S.en).book;
        b.addEventListener('click', function () { ev('wa_back_book'); bar.remove(); });
        acts.appendChild(b);
      }
      x.type = 'button'; x.className = 'wa-back-x'; x.setAttribute('aria-label', (S[L] || S.en).close); x.textContent = '×';
      x.addEventListener('click', function () { ev('wa_back_cerrado'); bar.remove(); });
      bar.appendChild(p); bar.appendChild(acts); bar.appendChild(x); document.body.appendChild(bar);
    } catch (e) {}
  });
  // Registro interno del origen de cada clic a WhatsApp (sin datos personales). Si falla, el clic sigue igual.
  var WA_HOOK = CFG.walog || '', waLast = 0;
  function waLog(el, label) {
    try {
      if (Date.now() - waLast < 3000) return; waLast = Date.now();
      var f = (el && el.closest ? el.closest('form.bk') : null), pf = f || document.querySelector('form.bk');
      var g = function (n) { var x = f ? f.querySelector('[name=' + n + ']') : null; return x && x.value ? String(x.value) : ''; };
      var c = el && el.className ? String(el.className) : '';
      var body = new URLSearchParams({
        fuente: SRC, pagina: window.location.pathname, idioma: document.documentElement.lang || '',
        tour: pf && pf.dataset.tour ? pf.dataset.tour : '', fecha: g('date'), adultos: g('adults'), ninos: g('children'),
        boton: label ? label : /chat/.test(c) ? 'formulario' : /wa-fab/.test(c) ? 'flotante' : /mbar-wa/.test(c) ? 'barra movil' : /x-wa/.test(c) ? 'primera pantalla' : 'pagina',
        dispositivo: window.matchMedia && window.matchMedia('(max-width: 760px)').matches ? 'movil' : 'pc'
      });
      // fetch con keepalive: los bloqueadores de anuncios descartan sendBeacon; queda solo como respaldo.
      if (window.fetch && WA_HOOK) fetch(WA_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
      else if (navigator.sendBeacon) navigator.sendBeacon(WA_HOOK, body);
    } catch (e) {}
  }
  function fmtDate(v, lang) { if (!v) return ''; var p = v.split('-'); return lang && lang !== 'en' ? p[2] + '/' + p[1] + '/' + p[0] : p[1] + '/' + p[2] + '/' + p[0]; }

  // ---------- pickup time by hotel (same tables Sofia uses on WhatsApp) ----------
  // isl: Saona / Catalina / Santo Domingo (one morning pickup). pb: Party Boat / Snorkel [12 PM boat, 3 PM boat].
  // hr: Horseback [early morning, morning, afternoon, late afternoon]. null = no fixed time, we confirm on WhatsApp.
  var PK = {
    isl: [
      // Uvero Alto · Macao · Cap Cana (Uvero Alto + Cap Cana: $85 / $42.50, min 4 pax; see ZONE85)
      ['zoetry','6:20'],['sivory','6:35'],['excellence punta cana','6:40'],['excellence pc','6:40'],['sirenis','6:40'],['breathless','6:40'],
      ['excellence el carmen','6:45'],['excellence del carmen','6:45'],['finest','6:45'],
      ['dreams onyx','6:35'],['now onyx','6:35'],['nickelodeon','6:45'],['el faro','6:45'],
      ['live aqua','6:40'],['dreams punta cana','6:45'],['royalton chic','6:45'],['chic punta cana','6:45'],['hard rock','6:45'],['dreams macao','6:50'],
      // Bávaro (new provider)
      ['punta cana princess','7:10','L'],['princess punta cana','7:10','L'],['occidental caribe','7:15','L'],['royalton splash','7:15','B'],['splash punta cana','7:15','B'],
      ['riu republica','7:20','L'],['ocean blue','7:20','L'],['bahia principe','7:20','B'],['riu','7:25','L'],['bavaro princess','7:30','L'],['vista sol','7:30','B'],
      ['iberostar','7:35','L'],['palladium','7:40','L'],['occidental punta cana','7:40','L'],['impressive','7:30','B'],['melia','7:55','B'],['lopesan','7:55','M'],['barcelo','8:00','L'],
      // Bávaro (previous provider)
      ['royalton','7:05'],['majestic','7:05'],['vik arena','7:30'],['caribe deluxe','7:40'],['whala','7:50'],['whalas','7:50'],['dreams royal beach','7:55'],
      // Cabeza de Toro (new provider: Catalonia, Serenade, Sunscape Coco)
      ['catalonia','7:30','B'],['serenade','7:35','B'],['sunscape coco','7:40','B'],
      ['natura park','7:50'],['dreams palm beach','7:50'],['be live','7:50'],['radisson','8:10'],
      // Punta Cana · Cap Cana · Bayahibe · La Romana (previous provider)
      ['club med','7:45'],['four points','7:45'],['westin','8:00'],['tortuga bay','8:00'],
      ['sanctuary','7:30'],['margaritaville','7:30'],['hyatt','7:30'],['secrets cap cana','7:30'],['eden roc','7:30'],['trs cap cana','7:30'],['ancora','7:30'],
      ['cadaques','9:10'],['sunscape dominicus','9:10'],['iberostar hacienda','9:10'],['hacienda dominicus','9:10'],['dreams dominicus','9:10'],['viva dominicus','9:10'],['hilton la romana','9:10'],
      ['bahia la romana','8:30'],['casa de campo','9:00'],['la estancia','9:25']],
    pb: [['sivory','10:20','1:20'],['zoetry','10:20','1:20'],['excellence punta cana','10:20','1:20'],['excellence pc','10:20','1:20'],
      ['sirenis','10:30','1:30'],['excellence el carmen','10:30','1:30'],['excellence del carmen','10:30','1:30'],['breathless','10:30','1:30'],
      ['now onyx','10:40','1:40'],['dreams onyx','10:40','1:40'],['live aqua','10:40','1:40'],['wyndham alltra','10:40','1:40'],
      ['nickelodeon','10:45','1:45'],['royalton chic','10:45','1:45'],['chic punta cana','10:45','1:45'],['el faro','10:45','1:45'],['dreams macao','11:00','2:00'],
      ['hard rock','10:15','1:15'],['riu republica','10:25','1:25'],['occidental caribe','10:25','1:25'],['royalton punta cana','10:25','1:25'],['royalton','10:30','1:30'],['majestic','10:30','1:30'],['bahia principe','10:40','1:40'],['riu','10:55','1:55'],['iberostar','11:15','2:15'],
      ['punta cana princess','10:35','1:35'],['princess punta cana','10:35','1:35'],['vik arena','10:35','1:35'],['ocean blue','10:40','1:40'],['caribe deluxe','10:50','1:50'],['bavaro princess','10:55','1:55'],['occidental punta cana','11:00','2:00'],['palladium','11:10','2:10'],
      ['vista sol','11:20','2:20'],['impressive','11:20','2:20'],['whala','11:25','2:25'],['dreams royal beach','11:30','2:30'],['secrets royal','11:30','2:30'],['melia','11:35','2:35'],['palma real','11:35','2:35'],['lopesan','11:40','2:40'],['barcelo bavaro beach','11:40','2:40'],['barcelo','11:35','2:35'],
      ['dreams flora','11:00','2:00'],['jewel palm','11:00','2:00'],['be live','11:00','2:00'],['radisson','11:10','2:10'],['serenade','11:10','2:10'],['catalonia','11:10','2:10'],
      ['sanctuary','10:30','1:30'],['secrets cap cana','10:30','1:30'],['trs cap cana','10:30','1:30'],['hyatt','10:30','1:30'],['margaritaville','10:30','1:30'],
      ['westin','10:45','1:45'],['tortuga bay','10:45','1:45'],['club med','10:45','1:45'],
      ['hacienda dominicus',null],['dominicus',null],['la romana',null],['casa de campo',null]],
    hr: [['hard rock','7:50','9:00','1:40','3:00'],['riu republica','8:00','9:10','1:50','3:10'],['occidental caribe','8:05','9:15','1:55','3:15'],['royalton','8:05','9:15','1:55','3:15'],['majestic','8:05','9:15','1:55','3:15'],
      ['bahia principe','8:10','9:20','2:00','3:20'],['riu','8:15','9:25','2:05','3:25'],['iberostar','8:15','9:25','2:05','3:25'],['ocean blue','8:20','9:30','2:10','3:30'],['vik arena','8:20','9:30','2:10','3:30'],
      ['punta cana princess','8:20','9:30','2:10','3:30'],['princess punta cana','8:20','9:30','2:10','3:30'],['caribe deluxe','8:25','9:35','2:15','3:35'],['bavaro princess','8:25','9:35','2:15','3:35'],['occidental punta cana','8:25','9:35','2:15','3:35'],['palladium','8:25','9:35','2:15','3:35'],
      ['vista sol','8:30','9:40','2:20','3:40'],['impressive','8:30','9:40','2:20','3:40'],['whala','8:30','9:40','2:20','3:40'],['secrets royal','8:35','9:45','2:25','3:45'],['dreams royal beach','8:35','9:45','2:25','3:45'],['palma real','8:35','9:45','2:25','3:45'],['melia','8:35','9:45','2:25','3:45'],
      ['lopesan','8:40','9:50','2:30','3:50'],['barcelo','8:45','9:55','2:35','3:55'],['dreams flora','8:15','9:25','2:05','3:25'],['be live','8:15','9:25','2:05','3:25'],['radisson','8:20','9:30','2:10','3:30'],['serenade','8:20','9:30','2:10','3:30'],['catalonia','8:25','9:35','2:15','3:35'],
      ['royalton chic',null],['chic punta cana',null],['hacienda dominicus',null],['dominicus',null],['la romana',null],['casa de campo',null]],
    // Buggy / ATV (Adventure Boogies, Macao): 1st tour 9:00 AM, 2nd 12:00 PM (+3 h), 3rd 3:00 PM (+6 h). Cap Cana: confirm on WhatsApp
    bg: [['dreams flora','6:20','9:20','12:20'],['jewel palm','7:10','10:10','1:10'],['sunscape coco','7:15','10:15','1:15'],['be live','7:15','10:15','1:15'],['serenade','7:20','10:20','1:20'],['radisson','7:25','10:25','1:25'],['catalonia','7:30','10:30','1:30'],['plaza san juan','7:30','10:30','1:30'],['marriott','7:35','10:35','1:35'],['barcelo bavaro beach','7:30','10:30','1:30'],['barcelo palace','7:35','10:35','1:35'],['barcelo','7:35','10:35','1:35'],['lopesan','7:40','10:40','1:40'],['palma real','7:40','10:40','1:40'],['melia caribe','7:50','10:50','1:50'],['melia punta cana','7:55','10:55','1:55'],['melia','7:50','10:50','1:50'],['paradisus palma real','8:00','11:00','2:00'],['paradisus','8:00','11:00','2:00'],['garden suites','8:05','11:05','2:05'],['the reserve','8:05','11:05','2:05'],['falcon','8:05','11:05','2:05'],['dreams royal beach','8:10','11:10','2:10'],['secrets royal','8:10','11:10','2:10'],['whala','8:10','11:10','2:10'],['impressive','8:10','11:10','2:10'],['vista sol','8:15','11:15','2:15'],['palladium','8:15','11:15','2:15'],['grand palladium bavaro','8:20','11:20','2:20'],['occidental punta cana','8:25','11:25','2:25'],['bavaro princess','7:30','10:30','1:30'],['caribe deluxe','7:40','10:40','1:40'],['karibo','7:40','10:40','1:40'],['punta cana princess','7:50','10:50','1:50'],['princess punta cana','7:50','10:50','1:50'],['vik arena','7:55','10:55','1:55'],['ocean blue','8:00','11:00','2:00'],['iberostar punta cana','8:10','11:10','2:10'],['iberostar dominicana','8:10','11:10','2:10'],['iberostar grand','8:15','11:15','2:15'],['iberostar bavaro','8:15','11:15','2:15'],['iberostar','8:10','11:10','2:10'],['riu palace punta cana','7:35','10:35','1:35'],['riu bambu','7:40','10:40','1:40'],['riu palace macao','7:45','10:45','1:45'],['riu naiboa','7:50','10:50','1:50'],['riu palace bavaro','7:50','10:50','1:50'],['riu','7:50','10:50','1:50'],['bahia principe punta cana','8:00','11:00','2:00'],['bahia principe','8:05','11:05','2:05'],['royalton punta cana','8:00','11:00','2:00'],['royalton splash','8:05','11:05','2:05'],['royalton bavaro','8:10','11:10','2:10'],['royalton','8:05','11:05','2:05'],['majestic colonial','8:15','11:15','2:15'],['majestic mirage','8:20','11:20','2:20'],['majestic elegance','8:20','11:20','2:20'],['majestic','8:15','11:15','2:15'],['riu republica','8:25','11:25','2:25'],['occidental caribe','8:30','11:30','2:30'],['hard rock','8:30','11:30','2:30'],['zoetry','7:30','10:30','1:30'],['sivory','7:30','10:30','1:30'],['excellence punta cana','7:35','10:35','1:35'],['excellence pc','7:35','10:35','1:35'],['sirenis','7:50','10:50','1:50'],['excellence el carmen','7:55','10:55','1:55'],['excellence del carmen','7:55','10:55','1:55'],['finest','7:55','10:55','1:55'],['secrets tides','8:00','11:00','2:00'],['breathless','8:00','11:00','2:00'],['dreams onyx','8:05','11:05','2:05'],['now onyx','8:05','11:05','2:05'],['live aqua','8:10','11:10','2:10'],['alltra','8:15','11:15','2:15'],['funique','8:15','11:15','2:15'],['nickelodeon','8:20','11:20','2:20'],['royalton chic','8:25','11:25','2:25'],['chic punta cana','8:25','11:25','2:25'],['el faro','8:30','11:30','2:30'],['dreams macao','8:35','11:35','2:35'],['eden roc',null],['sanctuary',null],['dreams cap cana',null],['hyatt',null],['secrets cap cana',null],['trs cap cana',null],['ancora',null],['cap cana',null]]
  };
  var ZONE85 = / (uvero|cap ?cana|zoetry|sivory|excellence|finest|sirenis|breathless|secrets tides|onyx|live aqua|alltra|funique|nickelodeon|chic|el faro|dreams punta cana|eden roc|sanctuary|hyatt|ancora|margaritaville) /;
  PK.im = [["tu mirada al mar", "6:30 AM", "8:00 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["moon palace nizuc", "7:05 AM", "8:05 AM", "9:50 AM", "11:05 AM", "12:50 PM"], ["moon palace grand", "7:05 AM", "8:05 AM", "9:50 AM", "11:05 AM", "12:50 PM"], ["residence by marriot cancun", "7:10 AM", "8:10 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["nizuc resorts spa", "7:20 AM", "8:20 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["the westin cancun", "7:20 AM", "8:20 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["club regina", "7:20 AM", "8:20 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["the westin regina", "7:20 AM", "8:20 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["club med", "7:20 AM", "8:20 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["sun palace", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["bellevue beach paradise", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["bel air collection cancun", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["cancun plaza", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["gr caribe cancun", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["royal solaris cancun", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["solymar", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["gr solaris cancun", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["crown paradise club", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["iberostar cancun", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["seadust great parnassus", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["royal islander", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["now emerald cancun resort y spa", "7:00 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["ocean view aparment", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["suites brisas pluma", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["oleo cancun playa", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["bsea cancun plaza", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["condominios brisas", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"], ["emporio cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["grand oasis cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["fiesta americana condesa", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["paradisus cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["jw marriott", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["hard rock cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["secrets the vine cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["sandos cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["golden parnasus", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["the ritz carlton kempinski hotel cancun", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["royal sands", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["omni cancun wyndham grand", "7:05 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["hilton mar caribe", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["casa turquesa", "7:05 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["villas las cupulas pluma", "7:05 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["occidental tucancun beach", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["marriott cancun resort", "7:35 AM", "8:35 AM", "10:20 AM", "11:35 AM", "1:20 PM"], ["live aqua", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["westin laguna mar", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["park royal cancun golden cancun", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["beach palace", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["nyx cancun", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["hyatt zilara cancun", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["grand park royal cancun caribe", "7:40 AM", "8:45 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["me cancun by melia", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["villas marlin", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["canopy cancun", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["wyndham alltra sunscape cancun", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["flamingo cancun", "7:40 AM", "8:45 AM", "10:25 AM", "11:45 AM", "1:25 PM"], ["le blanc", "7:45 AM", "8:45 AM", "10:30 AM", "11:45 AM", "1:30 PM"], ["bay view grand porto fino", "7:15 AM", "8:45 AM", "10:30 AM", "11:45 AM", "1:30 PM"], ["royal sunset", "7:45 AM", "8:45 AM", "10:30 AM", "11:45 AM", "1:30 PM"], ["ocean dream", "7:45 AM", "8:45 AM", "10:30 AM", "11:45 AM", "1:30 PM"], ["royalton suites cancun", "7:45 AM", "8:45 AM", "10:30 AM", "11:45 AM", "1:30 PM"], ["sunset royal", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["salvia condominios", "7:20 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["hyatt ziva cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["aloft cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["fiesta americana coral beach", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["riu cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["dreams sands cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["senor frogs hostel mayan monkey", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["riu palace las americas", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["mayafair", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["krystal cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["royal lagoon", "7:20 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:05 PM"], ["carisa y palma", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["krystal altitude grand punta cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["fiesta americana villas cancun", "7:50 AM", "8:50 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["presidente intercontinental", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["riu palace peninsula", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["riu caribe", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["melia casa maya", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["dos playas", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["sunset marina", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["beach scape", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["the royal cancun", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["selina cancun hotel zone", "7:55 AM", "8:55 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["oasis grand caribbean", "7:30 AM", "9:00 AM", "10:15 AM", "12:00 PM", "1:15 PM"], ["oasis palm beach", "8:00 AM", "9:00 AM", "10:45 AM", "12:00 PM", "1:45 PM"], ["grand royal lagoon", "7:30 AM", "9:00 AM", "10:15 AM", "12:00 PM", "1:15 PM"], ["real inn cancun", "8:00 AM", "9:00 AM", "10:45 AM", "12:00 PM", "1:45 PM"], ["oasis grand sens", "8:00 AM", "9:00 AM", "10:45 AM", "12:00 PM", "1:45 PM"], ["occidental costa cancun", "8:00 AM", "9:00 AM", "10:45 AM", "12:00 PM", "1:45 PM"], ["amare soul breathless cancun", "7:55 AM", "9:00 AM", "10:40 AM", "12:00 PM", "1:40 PM"], ["aquamarina beach", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["ocean spa", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["temptation resort", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["suites sina", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["laguna suites", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["imperial laguna", "7:50 AM", "9:05 AM", "10:50 AM", "12:05 PM", "1:35 PM"], ["hotel boutique casa maraf", "7:35 AM", "9:05 AM", "10:20 AM", "11:55 AM", "1:20 PM"], ["green 16", "7:50 AM", "9:05 AM", "10:50 AM", "11:55 AM", "1:35 PM"], ["ocean view cancun holiday inn arenas", "7:40 AM", "9:10 AM", "10:25 AM", "12:00 PM", "1:25 PM"], ["cancun bay resorts", "7:55 AM", "9:20 AM", "10:45 AM", "12:10 PM", "1:40 PM"], ["holiday inn", "8:05 AM", "9:20 AM", "10:55 AM", "12:10 PM", "1:50 PM"], ["imperial las perlas", "7:50 AM", "9:20 AM", "10:35 AM", "12:10 PM", "1:35 PM"], ["calypso", "8:05 AM", "9:20 AM", "10:55 AM", "12:10 PM", "1:50 PM"], ["sotavento", "8:05 AM", "9:20 AM", "10:55 AM", "12:10 PM", "1:50 PM"], ["four points by sheraton", "7:30 AM", "9:00 AM", "10:00 AM", "11:30 AM", "1:00 PM"], ["hampton inn by hilton", "7:30 AM", "8:35 AM", "10:00 AM", "11:05 AM", "1:00 PM"], ["krystal urban", "7:40 AM", "9:10 AM", "10:10 AM", "11:40 AM", "1:10 PM"], ["ibis cancun", "7:40 AM", "9:10 AM", "10:10 AM", "11:40 AM", "1:10 PM"], ["city express cancun", "7:50 AM", "9:20 AM", "10:20 AM", "11:50 AM", "1:20 PM"], ["wyndham garden cancun quinta inn", "7:55 AM", "9:25 AM", "10:40 AM", "11:55 AM", "1:40 PM"], ["oasis smart", "7:50 AM", "9:25 AM", "10:20 AM", "11:55 AM", "1:20 PM"], ["oasis urban", "7:50 AM", "9:25 AM", "10:20 AM", "11:55 AM", "1:20 PM"], ["selina centro", "7:50 AM", "9:20 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["riu palace kukulkan", "7:40 AM", "8:40 AM", "10:25 AM", "11:40 AM", "1:25 PM"], ["cyan hotel and spa", "7:30 AM", "8:30 AM", "9:45 AM", "11:30 AM", "1:15 PM"], ["mondrian residence cancun vivid hyatt grand island", "7:25 AM", "8:25 AM", "10:10 AM", "11:25 AM", "1:10 PM"], ["ava resort cancun", "7:15 AM", "8:15 AM", "10:00 AM", "11:15 AM", "1:00 PM"], ["hotel terra caribe", "7:50 AM", "9:20 AM", "10:35 AM", "11:50 AM", "1:35 PM"], ["grand city hotel", "7:15 AM", "8:45 AM", "9:45 AM", "11:25 AM", "12:45 PM"], ["hotel xbalanque", "7:15 AM", "8:45 AM", "9:45 AM", "11:25 AM", "12:45 PM"], ["hotel adhara cancun", "7:20 AM", "8:50 AM", "9:50 AM", "11:35 AM", "12:50 PM"], ["secrets mirabel cancun resort", "", "8:30 AM", "", "", ""], ["majestic mirage costa mujeres", "7:55 AM", "8:55 AM", "10:55 AM", "11:25 AM", "1:55 PM"], ["centro maya starbucks", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["city express pdc", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["city express suites pdc", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["playacar palace", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["plaza antigua", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["wyndham garden pdc", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["av 10 con juarez", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 2", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 4", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 6", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 8 banorte", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 10", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 12", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["coco bongo", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["av 10 con calle 14 bis", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["av 10 con calle 14 norte", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["av 10 con calle 16", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["av 10 con calle 20", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["av 10 con calle 22", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["av 10 con calle 24", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["av 10 con calle 26", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["av 10 con calle 28", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["av 10 con calle 30", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 32", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 34", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["5ta con 34 bodeguita", "6:55 AM", "8:25 AM", "9:40 AM", "10:55 AM", "1:40 PM"], ["av 10 con calle 40", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 42", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con av colosio", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 44", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 46", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con 48", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 50", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 52", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 54", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 56", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 58", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 60", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 62", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 66", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 68", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 70", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 72", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 74", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 76", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 80", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 82", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 86", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 88", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 90", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con 92", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 96", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 100", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 102", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 110", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con calle 112", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["av 10 con ctm", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["the fives downtown hotel residences", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["hilton p d c vivid playa del carmen", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["hotel adventura mexicana", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["one playa del carmen", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["porto real wyndham alltra pdc", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["pueblito escondido", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["the elements condominios", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["the yucatan resort playa del carmen", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["viceroy", "6:45 AM", "8:15 AM", "9:30 AM", "10:45 AM", "12:30 PM"], ["aldea thai", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["fiesta inn playa", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["gran coral residencial", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["grand coral maya", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["holiday inn playa del carmen", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["hotel hm", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["hyatt vivid pdc", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["magic express", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["marea azul pluma", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["scotiabank constituyentes", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["the reef 28", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["mahekal", "6:55 AM", "8:25 AM", "9:40 AM", "10:55 AM", "12:40 PM"], ["fonda argentina pdc", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["reef coco beach reef cocobay", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["riu palace costa mujeres", "7:40 AM", "8:40 AM", "10:40 AM", "11:10 AM", "1:40 PM"], ["riu dunamar", "7:40 AM", "8:40 AM", "10:40 AM", "11:10 AM", "1:40 PM"], ["majestic elegance playa mujeres", "7:50 AM", "8:50 AM", "10:50 AM", "11:20 AM", "1:50 PM"], ["planet hollywood beach resort", "7:50 AM", "8:50 AM", "10:50 AM", "11:20 AM", "1:50 PM"], ["palladium costa g p", "8:00 AM", "8:50 AM", "11:00 AM", "11:30 AM", "2:00 PM"], ["catalonia costa mujeres", "7:50 AM", "8:50 AM", "10:50 AM", "11:20 AM", "1:50 PM"], ["palladium costa travel club", "8:00 AM", "8:50 AM", "10:05 AM", "11:30 AM", "1:05 PM"], ["palladium costa trs", "8:00 AM", "8:50 AM", "11:00 AM", "11:30 AM", "2:00 PM"], ["excellence playa mujeres", "7:45 AM", "9:10 AM", "10:45 AM", "11:35 AM", "1:45 PM"], ["villas del palmar", "8:10 AM", "9:10 AM", "11:10 AM", "11:40 AM", "2:10 PM"], ["beloved amada playa mujeres", "7:40 AM", "9:10 AM", "11:00 AM", "11:35 AM", "1:40 PM"], ["finest playa mujeres", "7:45 AM", "9:15 AM", "10:45 AM", "11:40 AM", "1:45 PM"], ["atelier playa mujeres", "7:50 AM", "9:15 AM", "10:50 AM", "11:40 AM", "1:50 PM"], ["all ritmo pto juarez", "8:10 AM", "9:20 AM", "11:10 AM", "11:45 AM", "2:10 PM"], ["secrets playa mujeres", "7:50 AM", "9:20 AM", "10:50 AM", "11:40 AM", "1:50 PM"], ["dreams playa mujeres", "7:55 AM", "9:20 AM", "10:55 AM", "11:40 AM", "1:55 PM"], ["dreams vista hyatt vivid cancun", "8:00 AM", "9:20 AM", "11:00 AM", "11:40 AM", "2:00 PM"], ["riu latino costa", "7:55 AM", "8:55 AM", "10:55 AM", "11:25 AM", "1:55 PM"], ["hotel garza blanca", "8:10 AM", "9:40 AM", "11:10 AM", "11:40 AM", "2:10 PM"], ["sls playa mujeres", "7:40 AM", "9:10 AM", "10:40 AM", "11:30 AM", "1:40 PM"], ["excellence coral playa mujeres", "7:55 AM", "9:15 AM", "10:55 AM", "11:40 AM", "1:55 PM"], ["riu lupita", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["hacienda vista real eurostar", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["sandos playacar", "6:05 AM", "7:35 AM", "8:50 AM", "10:05 AM", "11:50 AM"], ["iberostar tucan", "6:05 AM", "7:35 AM", "8:50 AM", "10:05 AM", "11:50 AM"], ["iberostar quetzal", "6:05 AM", "7:35 AM", "8:50 AM", "10:05 AM", "11:50 AM"], ["riu yucatan", "6:10 AM", "7:40 AM", "8:55 AM", "10:10 AM", "11:55 AM"], ["riu palace mexico", "6:15 AM", "7:45 AM", "9:00 AM", "10:15 AM", "12:00 PM"], ["riu tequila", "6:15 AM", "7:45 AM", "9:00 AM", "10:15 AM", "12:00 PM"], ["plaza playacar", "6:20 AM", "7:50 AM", "9:05 AM", "10:20 AM", "12:05 PM"], ["viva wyndham maya", "6:20 AM", "7:50 AM", "9:05 AM", "10:20 AM", "12:05 PM"], ["riu playacar", "6:20 AM", "7:50 AM", "9:05 AM", "10:20 AM", "12:05 PM"], ["royal hideaway", "6:25 AM", "7:55 AM", "9:10 AM", "10:25 AM", "12:10 PM"], ["viva azteca", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["allegro playacar", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["riu palace riviera maya", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["reef playacar", "6:30 AM", "8:00 AM", "9:15 AM", "10:30 AM", "12:15 PM"], ["grand residence riviera cancun", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["dreams jade now jade", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["marina el cid", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["ventus at marina el cid", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["hacienda morelos", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["hotel gota del sal", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["the fives oceanfront pto morelos", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["desire riviera maya pearl pto morelos", "7:30 AM", "9:00 AM", "10:15 AM", "11:20 AM", "1:15 PM"], ["dreams sapphire now sapphire", "7:20 AM", "8:50 AM", "10:05 AM", "11:10 AM", "1:05 PM"], ["excellence riviera", "7:20 AM", "8:50 AM", "10:05 AM", "11:10 AM", "1:05 PM"], ["dreams riviera", "7:20 AM", "8:50 AM", "10:05 AM", "11:10 AM", "1:05 PM"], ["ocean coral turquesa", "7:30 AM", "9:00 AM", "10:15 AM", "11:20 AM", "1:15 PM"], ["haven riviera cancun", "7:30 AM", "9:00 AM", "10:15 AM", "11:20 AM", "1:15 PM"], ["dreams natura resort and spa", "7:20 AM", "8:50 AM", "10:05 AM", "11:10 AM", "1:05 PM"], ["royalton riviera", "7:30 AM", "9:00 AM", "10:15 AM", "11:20 AM", "1:15 PM"], ["hilton cancun riv", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["hotel sensira", "7:35 AM", "9:05 AM", "10:20 AM", "11:25 AM", "1:20 PM"], ["zoetry paraiso de la bonita", "7:35 AM", "9:05 AM", "10:20 AM", "11:25 AM", "1:20 PM"], ["azul sensatori bahia petempich", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["desire resorts petempich", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["breathless riviera secrets riviera", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["dreams pto morelos antes hyatt ziva riviera", "7:40 AM", "9:00 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["ammaris beach club", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["the beach residence mia bahia petempich", "7:40 AM", "9:10 AM", "10:25 AM", "11:30 AM", "1:25 PM"], ["catalonia royal tulum", "5:50 AM", "7:20 AM", "8:35 AM", "9:50 AM", "11:35 AM"], ["serenity eco luxury", "5:50 AM", "7:20 AM", "8:35 AM", "9:50 AM", "11:35 AM"], ["barcelo maya beach", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["barcelo maya palace", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["barcelo maya tropical", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["barcelo maya colonial", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["barcelo maya caribe", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["barcelo maya riviera adultos", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["subway puerto aventuras", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["dreams puerto aventuras", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["catalonia riviera maya", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["catalonia yucatan", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["hard rock aventuras palace", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["hard rock riviera maya hacienda rojo", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["hard rock riviera lobby heaven azul", "6:00 AM", "7:30 AM", "8:45 AM", "10:00 AM", "11:45 AM"], ["omni pto aventuras", "6:10 AM", "7:40 AM", "8:55 AM", "10:10 AM", "11:55 AM"], ["flamenco xcaret occidental xcaret", "6:10 AM", "7:40 AM", "8:55 AM", "10:10 AM", "11:55 AM"], ["hotel xcaret arte", "6:20 AM", "7:50 AM", "9:05 AM", "10:20 AM", "12:05 PM"], ["hotel xcaret mexico", "6:20 AM", "7:50 AM", "9:05 AM", "10:20 AM", "12:05 PM"], ["bahia principe glorieta del caballito", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["bahia principe sian kaan", "5:30 AM", "7:00 AM", "8:15 AM", "9:30 AM", "11:15 AM"], ["oasis riviera maya tulum", "5:40 AM", "7:10 AM", "8:25 AM", "9:40 AM", "11:25 AM"], ["secrets akumal", "5:40 AM", "7:10 AM", "8:25 AM", "9:40 AM", "11:25 AM"], ["bahia principe akumal", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["bahia principe coba", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["bahia principe tulum", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["akumal bay beach resort", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["sirenis", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["sunscape akumal", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["oasis tulum", "5:45 AM", "7:15 AM", "8:30 AM", "9:45 AM", "11:30 AM"], ["palladium colonial", "5:50 AM", "7:20 AM", "8:35 AM", "9:50 AM", "11:35 AM"], ["unico riviera maya", "5:50 AM", "7:20 AM", "8:35 AM", "9:50 AM", "11:35 AM"], ["hotel mvngata", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["princess yucatan", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["paradisus esmeralda", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["royal haciendas", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["sandos caracol nature resort", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["princess sunset", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["princess riviera", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["princess pluma", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["paradisus la perla", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["ocean riviera paradise pluma", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["petite laffite", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["maya coba banyan tree", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["rosewood mayacoba", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["le reve", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["ocean riviera paradise", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["fairmont mayakoba", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["the fives beach coca cola", "6:50 AM", "8:20 AM", "9:35 AM", "10:50 AM", "12:35 PM"], ["gran velas", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["secrets capri hyatt zilara riviera maya", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["haciendas tres rios", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["ocean maya royal h10", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["blue bay grand esmeralda", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["secrets capri pluma", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["h10 ocean maya royal pluma", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["blue diamond", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["mayakoba andaz", "7:00 AM", "8:30 AM", "9:45 AM", "11:00 AM", "12:45 PM"], ["iberostar paraiso maya", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["catalonia playa maroma", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["iberostar paraiso del mar", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["secrets maroma beach", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["iberostar paraiso lindo", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["iberostar paraiso beach", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["iberostar paraiso grand joia", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["senses riviera maya by artisan", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["mayan palace lobby central", "7:10 AM", "8:40 AM", "9:55 AM", "11:10 AM", "12:55 PM"], ["nickelodeon hotel", "7:20 AM", "8:50 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["valentin imperial", "7:20 AM", "8:50 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["generation riviera", "7:20 AM", "8:50 AM", "10:05 AM", "11:20 AM", "1:05 PM"], ["secrets moxche corasol", "6:40 AM", "8:10 AM", "9:25 AM", "10:40 AM", "12:25 PM"], ["dreams tulum", "5:30 AM", "7:00 AM", "8:15 AM", "9:30 AM", "11:15 AM"], ["vr club pavo real", "5:30 AM", "7:00 AM", "8:15 AM", "9:30 AM", "11:15 AM"], ["hotel conrad tulum", "5:30 AM", "7:00 AM", "8:15 AM", "9:30 AM", "11:15 AM"], ["riu ventura", "7:30 AM", "8:30 AM", "10:15 AM", "11:30 AM", "1:15 PM"]];
  // 28-dic: como lo escribe el cliente → nombre del operador. Secrets Mirabel solo tiene hora para la salida de 10:00; las demás, por confirmar
  [["casa maya", "melia casa maya"], ["secrets mirabel", "secrets mirabel cancun resort"]].forEach(function (x) { PK.im.push([x[0]].concat(PK.im.filter(function (r) { return r[0] === x[1]; })[0].slice(1))); });
  // 31-dic: nombre de la página de hotel → nombre en la tabla (lo escribe tools/hora_pagina_hotel_31dic.py)
  var PK_ALIAS = [["hard rock hotel cancun", "hard rock cancun"], ["riu palace kukulcan", "riu palace kukulkan"], ["iberostar selection cancun", "iberostar cancun"], ["oasis palm", "oasis palm beach"], ["moon palace the grand cancun", "moon palace grand"], ["moon palace cancun", "moon palace nizuc"], ["westin lagunamar", "westin laguna mar"], ["breathless cancun soul", "amare soul breathless cancun"], ["temptation cancun resort", "temptation resort"], ["nizuc resort spa", "nizuc resorts spa"], ["wyndham alltra cancun", "wyndham alltra sunscape cancun"], ["grand park royal cancun", "grand park royal cancun caribe"], ["planet hollywood cancun", "planet hollywood beach resort"], ["majestic elegance costa mujeres", "majestic elegance playa mujeres"], ["grand palladium costa mujeres", "palladium costa g p"], ["residence inn by marriott cancun", "residence by marriot cancun"], ["the westin resort spa cancun", "the westin cancun"], ["seadust cancun", "seadust great parnassus"], ["now emerald cancun", "now emerald cancun resort y spa"], ["golden parnassus cancun", "golden parnasus"], ["kempinski hotel cancun", "the ritz carlton kempinski hotel cancun"], ["wyndham grand cancun", "omni cancun wyndham grand"], ["hilton cancun mar caribe", "hilton mar caribe"], ["occidental tucancun", "occidental tucancun beach"], ["park royal beach cancun", "park royal cancun golden cancun"], ["bay view grand portofino cancun", "bay view grand porto fino"], ["mayan monkey cancun", "senor frogs hostel mayan monkey"], ["krystal grand cancun", "krystal altitude grand punta cancun"], ["beachscape kin ha cancun", "beach scape"], ["grand oasis sens cancun", "oasis grand sens"], ["casa maraf hotel boutique cancun", "hotel boutique casa maraf"], ["ocean view cancun arenas", "ocean view cancun holiday inn arenas"], ["cancun bay resort", "cancun bay resorts"], ["wyndham garden cancun", "wyndham garden cancun quinta inn"], ["selina cancun downtown", "selina centro"], ["cyan cancun resort spa", "cyan hotel and spa"], ["grand island cancun", "mondrian residence cancun vivid hyatt grand island"], ["terra caribe cancun", "hotel terra caribe"], ["xbalamque cancun", "hotel xbalanque"], ["adhara cancun", "hotel adhara cancun"], ["city express playa del carmen", "city express pdc"], ["city express suites playa del carmen", "city express suites pdc"], ["wyndham garden playa del carmen", "wyndham garden pdc"], ["the fives downtown playa del carmen", "the fives downtown hotel residences"], ["hilton playa del carmen", "hilton p d c vivid playa del carmen"], ["aventura mexicana playa del carmen", "hotel adventura mexicana"], ["wyndham alltra playa del carmen", "porto real wyndham alltra pdc"], ["hyatt vivid playa del carmen", "hyatt vivid pdc"], ["the reef coco beach", "reef coco beach reef cocobay"], ["trs coral hotel costa mujeres", "palladium costa trs"], ["villa del palmar cancun", "villas del palmar"], ["beloved playa mujeres", "beloved amada playa mujeres"], ["all ritmo cancun", "all ritmo pto juarez"], ["dreams vista cancun", "dreams vista hyatt vivid cancun"], ["garza blanca resort cancun", "hotel garza blanca"], ["hacienda vista real playacar", "hacienda vista real eurostar"], ["viva maya by wyndham", "viva wyndham maya"], ["grand residences riviera cancun", "grand residence riviera cancun"], ["dreams jade riviera cancun", "dreams jade now jade"], ["el cid marina beach puerto morelos", "marina el cid"], ["gota de sal puerto morelos", "hotel gota del sal"], ["the fives oceanfront puerto morelos", "the fives oceanfront pto morelos"], ["desire riviera maya pearl", "desire riviera maya pearl pto morelos"], ["dreams sapphire riviera cancun", "dreams sapphire now sapphire"], ["dreams natura resort spa", "dreams natura resort and spa"], ["hilton cancun all inclusive", "hilton cancun riv"], ["sensira resort spa riviera maya", "hotel sensira"], ["azul beach resort riviera cancun", "azul sensatori bahia petempich"], ["desire riviera maya resort", "desire resorts petempich"], ["breathless riviera cancun", "breathless riviera secrets riviera"], ["dreams puerto morelos", "dreams pto morelos antes hyatt ziva riviera"], ["barcelo maya riviera", "barcelo maya riviera adultos"], ["hard rock hotel riviera maya", "hard rock riviera maya hacienda rojo"], ["heaven at hard rock riviera maya", "hard rock riviera lobby heaven azul"], ["omni puerto aventuras", "omni pto aventuras"], ["occidental at xcaret destination", "flamenco xcaret occidental xcaret"], ["bahia principe sian ka an", "bahia principe sian kaan"], ["unico 20 87 riviera maya", "unico riviera maya"], ["platinum yucatan princess", "princess yucatan"], ["paradisus playa del carmen esmeralda", "paradisus esmeralda"], ["sandos caracol eco resort", "sandos caracol nature resort"], ["grand sunset princess", "princess sunset"], ["grand riviera princess", "princess riviera"], ["paradisus playa del carmen la perla", "paradisus la perla"], ["petit lafitte", "petite laffite"], ["banyan tree mayakoba", "maya coba banyan tree"], ["rosewood mayakoba", "rosewood mayacoba"], ["the fives beach hotel", "the fives beach coca cola"], ["grand velas riviera maya", "gran velas"], ["hyatt zilara riviera maya", "secrets capri hyatt zilara riviera maya"], ["hacienda tres rios", "haciendas tres rios"], ["ocean maya royale", "ocean maya royal h10"], ["andaz mayakoba", "mayakoba andaz"], ["iberostar grand paraiso", "iberostar paraiso grand joia"], ["mayan palace riviera maya", "mayan palace lobby central"], ["nickelodeon hotels resorts riviera maya", "nickelodeon hotel"], ["generations riviera maya", "generation riviera"], ["secrets moxche playa del carmen", "secrets moxche corasol"], ["conrad tulum riviera maya", "hotel conrad tulum"]];
  PK_ALIAS.forEach(function (x) { PK.im.push([x[0]].concat(PK.im.filter(function (r) { return r[0] === x[1]; })[0].slice(1))); });
  var PK_GROUP = { 'isla-mujeres': 'im',  'saona-island': 'isl', 'catalina-island': 'isl', 'santo-domingo': 'isl', 'party-boat': 'pb', 'snorkeling-punta-cana': 'snk', 'horseback-riding': 'hr', 'buggy': 'bg', 'atv': 'bg' };
  PK.snk = PK.pb;
  var PK_SHIFTS = {
    im: { en: ["8:30 AM \u00b7 Punta Norte", "10:00 AM \u00b7 Las Perlas", "11:30 AM \u00b7 Punta Norte", "1:00 PM \u00b7 Las Perlas", "2:30 PM \u00b7 Punta Norte"], es: ["8:30 AM \u00b7 Punta Norte", "10:00 AM \u00b7 Las Perlas", "11:30 AM \u00b7 Punta Norte", "1:00 PM \u00b7 Las Perlas", "2:30 PM \u00b7 Punta Norte"], pm: [false, false, false, true, true] },
    pb: { en: ['12:00 PM boat', '3:00 PM boat'], es: ['Barco 12:00 PM', 'Barco 3:00 PM'], pm: [false, true] },
    hr: { en: ['Early morning', 'Morning', 'Afternoon', 'Late afternoon'], es: ['Temprano', 'Mañana', 'Tarde', 'Tarde (2do)'], pm: [false, false, true, true] },
    bg: { en: ['9:00 AM', '12:00 PM', '3:00 PM'], es: ['9:00 AM', '12:00 PM', '3:00 PM'], pm: [false, false, true] },
    snk: { en: ['12:00 PM · family', '3:00 PM · adults only'], es: ['12:00 PM · familiar', '3:00 PM · solo adultos'], pm: [false, true] }
  };
  (function (x) { for (var g in x) for (var l in x[g]) PK_SHIFTS[g][l] = x[g][l]; })({"pb": {"fr": ["Bateau de 12 h", "Bateau de 15 h"], "pt": ["Barco das 12h", "Barco das 15h"], "de": ["Boot um 12 Uhr", "Boot um 15 Uhr"], "it": ["Barca delle 12:00", "Barca delle 15:00"], "pl": ["Łódź o 12:00", "Łódź o 15:00"]}, "hr": {"fr": ["Tôt le matin", "Matin", "Après-midi", "Fin d’après-midi"], "pt": ["Bem cedo", "Manhã", "Tarde", "Fim de tarde"], "de": ["Früher Morgen", "Vormittag", "Nachmittag", "Später Nachmittag"], "it": ["Mattina presto", "Mattina", "Pomeriggio", "Tardo pomeriggio"], "pl": ["Wczesny ranek", "Rano", "Po południu", "Późne popołudnie"]}, "bg": {"fr": ["9:00 AM", "12:00 PM", "3:00 PM"], "pt": ["9:00 AM", "12:00 PM", "3:00 PM"], "de": ["9:00 AM", "12:00 PM", "3:00 PM"], "it": ["9:00 AM", "12:00 PM", "3:00 PM"], "pl": ["9:00 AM", "12:00 PM", "3:00 PM"]}, "snk": {"fr": ["12 h · familial", "15 h · adultes uniquement"], "pt": ["12h · familiar", "15h · só adultos"], "de": ["12 Uhr · Familie", "15 Uhr · nur Erwachsene"], "it": ["12:00 · famiglie", "15:00 · solo adulti"], "pl": ["12:00 · rodzinna", "15:00 · tylko dorośli"]}});
  ['fr', 'pt', 'de', 'it', 'pl'].forEach(function (l) { if (!PK_SHIFTS.im[l]) PK_SHIFTS.im[l] = PK_SHIFTS.im.en; }); // horas y muelles: iguales en todos los idiomas (4-dic)
  function shLabs(g, l) { return PK_SHIFTS[g][lg(l)] || PK_SHIFTS[g].en; }
  function normH(s) { return ' ' + String(s || '').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' '; }
  // 28-dic (Cancún): hoteles que el operador recoge pero sin hora en su lista (data/pickups.json, times vacío). [nombre, zona, clave].
  // Se venden igual: salen en la lista de hoteles y se dice "hora por confirmar". Prueba: tools/check_hora_por_confirmar_28dic.js
  var HOTELS_NT = [["Moon Palace Sunrise", "Cancún", "moon palace sunrise"], ["Fairfield Inn & Suites Cancun", "Cancún", "fairfield"], ["One Cancun Centro", "Cancún", "one cancun centro"], ["Renaissance Cancun Resort & Marina", "Cancún", "renaissance"], ["Avani Cancun Airport", "Cancún", "avani"], ["SLS Puerto Cancun", "Cancún", "sls puerto"], ["City Express Grand Outlet Cancun", "Cancún", "grand outlet"], ["Akuazul Cancun", "Cancún", "akuazul"], ["Ocean Allure Costa Mujeres", "Costa Mujeres", "ocean allure"], ["St. Regis Costa Mujeres", "Costa Mujeres", "regis costa mujeres"], ["Bahia Principe Hacienda Isabel", "Playa del Carmen", "hacienda isabel"], ["Devossion by Live Aqua Playa del Carmen", "Playa del Carmen", "devossion"], ["St. Regis Kanai Resort", "Playa del Carmen", "kanai"], ["Residence Inn Marriott Playa del Carmen", "Playa del Carmen", "residence inn marriott playa"], ["Amara Cancun", "Playa Mujeres", "amara cancun"], ["Secrets Playa Blanca", "Playa Mujeres", "secrets playa blanca"], ["Palmar Beach Resort", "Puerto Morelos", "palmar beach"], ["Margaritaville Island Reserve Riviera Cancun", "Puerto Morelos", "margaritaville"], ["Waldorf Astoria Cancun", "Cancún", "waldorf"], ["Royalton Splash Riviera Cancun", "Puerto Morelos", "royalton splash"], ["Iberostar Selection Riviera Cancun", "Puerto Morelos", "iberostar selection riviera"], ["Hotel Siente Tulum", "Tulum", "siente tulum"], ["Hilton Tulum", "Tulum", "hilton tulum"], ["Secrets Tulum", "Tulum", "secrets tulum"], ["Bahia Principe Tequila", "Riviera Maya", "principe tequila"], ["Blue Bay Esmeralda Pluma", "Puerto Aventuras", "esmeralda pluma"]];
  function noTime(h) { h = normH(h); return HOTELS_NT.some(function (r) { return h.indexOf(' ' + r[2] + ' ') >= 0; }); }
  // "Secrets-Mirabel-Cancun,Blvd.-Kukulcan-Km-19.5,Cancun,Room-912" → "Secrets Mirabel Cancun, Room 912". Solo se quita la dirección si lo de
  // antes de la coma es un hotel conocido; una dirección de casa o Airbnb se manda entera, solo sin guiones pegados.
  function cleanHotel(v) {
    v = String(v || '').trim();
    if (!/\s/.test(v)) v = v.replace(/[-_+]+/g, ' ');
    v = v.replace(/\s*,\s*/g, ', ').replace(/\s+/g, ' ').replace(/[ ,]+$/, '').trim();
    var head = v.split(', ')[0], room = v.slice(head.length).match(/(?:^|[ ,])((?:room|rm|hab(?:itaci[oó]n)?|suite|villa)\.?\s*#?\s*\d[\w-]{0,6})/i);
    if (head === v || !(noTime(head) || [0, 1, 2, 3, 4].some(function (i) { return pickupTime('isla-mujeres', head, i); }))) return v;
    return head + (room ? ', ' + room[1].trim() : '');
  }
  // returns "6:45 AM", or '' when the hotel is not in the table (we confirm the time on WhatsApp)
  function pickupTime(slug, hotel, shift) {
    var g = PK_GROUP[slug], rows = g && PK[g], h = normH(hotel), best = null;
    if (!rows || h.length < 4 || (g === 'im' && noTime(hotel))) return ''; // "Devossion by Live Aqua" (Playa) no hereda la hora de Live Aqua Cancún
    rows.forEach(function (r) { if (h.indexOf(' ' + r[0] + ' ') >= 0 && (!best || r[0].length > best[0].length)) best = r; });
    if (!best) return '';
    var i = g === 'isl' ? 0 : (shift | 0), t = best[1 + i];
    if (!t) return '';
    var pm = g === 'isl' ? false : PK_SHIFTS[g].pm[i];
    var out = g === 'im' ? t : t + (pm ? ' PM' : ' AM');
    // isl rows may carry the pickup spot: L = lobby, B = barrier/gate, M = hotel's excursion meeting point
    if (g === 'isl' && best[2]) {
      var SPOT = { es: { L: 'lobby del hotel', B: 'barrera (entrada) del hotel', M: 'meeting point de excursiones del hotel' }, fr: { L: 'hall de l’hôtel', B: 'barrière (entrée) de l’hôtel', M: 'point de rendez-vous des excursions de l’hôtel' }, pt: { L: 'lobby do hotel', B: 'cancela (entrada) do hotel', M: 'ponto de encontro de passeios do hotel' }, de: { L: 'Hotellobby', B: 'Schranke (Einfahrt) des Hotels', M: 'Ausflugs-Treffpunkt des Hotels' }, it: { L: 'lobby dell’hotel', B: 'sbarra (ingresso) dell’hotel', M: 'punto d’incontro escursioni dell’hotel' }, pl: { L: 'lobby hotelu', B: 'szlaban (wjazd) hotelu', M: 'punkt zbiórki wycieczek w hotelu' } }[PL]
                    || { L: 'hotel lobby', B: 'hotel barrier gate (entrance)', M: "hotel's excursion meeting point" };
      if (SPOT[best[2]]) out += ' · ' + SPOT[best[2]];
    }
    return out;
  }


  // ---------- calendar (replaces the browser date field) ----------
  // 24-dic: los n primeros días con salida desde d0 (k = días desde d0: 0 = "Mañana", 1 = "Pasado mañana", más = solo la fecha)
  function openDays(d0, n) { var out = []; for (var k = 0; out.length < n && k < 10; k++) { var d = new Date(d0.getFullYear(), d0.getMonth(), d0.getDate() + k); if (!isClosed(iso(d))) out.push({ k: k, d: d }); } return out; }
  function iso(d) { var m = d.getMonth() + 1, x = d.getDate(); return d.getFullYear() + '-' + (m < 10 ? '0' : '') + m + '-' + (x < 10 ? '0' : '') + x; }
  function picker(root, L, onPick) {
    var btn = $('.dp-btn', root), val = $('.dp-v', root), input = $('input[name=date]', root), pop = $('.dp-pop', root);
    var loc = { es: 'es-MX', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[lg(L)] || 'en-US', weekStart = lg(L) === 'en' ? 0 : 1;
    var min = firstDay();
    var max = new Date(min); max.setFullYear(max.getFullYear() + 1);
    var view = new Date(min.getFullYear(), min.getMonth(), 1), sel = null, focusDay = new Date(min);
    var fMonth = new Intl.DateTimeFormat(loc, { month: 'long', year: 'numeric' });
    var fLong = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short', year: 'numeric' });
    var fFull = new Intl.DateTimeFormat(loc, { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    // Días de operación (Carlos 27-nov): Samaná no sale en domingo; Santo Domingo el lunes es la versión panorámica.
    var slugEl = root.closest('[data-slug]'), slug = slugEl ? slugEl.dataset.slug : (location.pathname.split('/').pop() || '');
    var isSam = /saman/i.test(slug), isSD = /santo-domingo/i.test(slug);
    var PAN = { es: 'Los lunes el tour de Santo Domingo es panorámico.', fr: 'Le lundi, le tour de Saint-Domingue est panoramique.', pt: 'Às segundas, o tour de Santo Domingo é panorâmico.',
      de: 'Montags ist die Santo-Domingo-Tour eine Panoramatour.', it: 'Il lunedì il tour di Santo Domingo è panoramico.', pl: 'W poniedziałki wycieczka do Santo Domingo jest panoramiczna.' }[lg(L)] || 'On Mondays the Santo Domingo tour is the panoramic version.';
    var panEl = null;
    function dayNote(d) {
      if (!isSD || !btn) return;
      if (!panEl) { panEl = document.createElement('p'); panEl.className = 'dp-cut dp-pan'; btn.parentNode.insertBefore(panEl, btn.nextSibling); }
      panEl.textContent = d && d.getDay() === 1 ? PAN : ''; panEl.hidden = !(d && d.getDay() === 1);
    }
    var fWd = new Intl.DateTimeFormat(loc, { weekday: 'narrow' });
    function same(a, b) { return a && b && a.getFullYear() === b.getFullYear() && a.getMonth() === b.getMonth() && a.getDate() === b.getDate(); }
    function render() {
      var y = view.getFullYear(), m = view.getMonth();
      var canPrev = new Date(y, m, 1) > new Date(min.getFullYear(), min.getMonth(), 1);
      var canNext = new Date(y, m + 1, 1) <= max;
      var h = '<div class="dp-h"><button type="button" class="dp-nav" data-nav="-1" aria-label="' + pop.dataset.prev + '"' + (canPrev ? '' : ' disabled') + '>‹</button>' +
        '<b class="dp-m" aria-live="polite">' + (function (t) { t = t.replace(' de ', ' '); return t.charAt(0).toUpperCase() + t.slice(1); })(fMonth.format(view)) + '</b><button type="button" class="dp-nav" data-nav="1" aria-label="' + pop.dataset.next + '"' + (canNext ? '' : ' disabled') + '>›</button></div><div class="dp-g" role="grid">';
      for (var i = 0; i < 7; i++) { var wd = new Date(2024, 0, 7 + ((i + weekStart) % 7)); h += '<span class="dp-wd" aria-hidden="true">' + fWd.format(wd) + '</span>'; }
      var first = new Date(y, m, 1), lead = (first.getDay() - weekStart + 7) % 7, days = new Date(y, m + 1, 0).getDate();
      for (i = 0; i < lead; i++) h += '<span></span>';
      for (var d = 1; d <= days; d++) {
        var dt = new Date(y, m, d), off = dt < min || dt > max || (isSam && dt.getDay() === 0) || isClosed(iso(dt));
        h += '<button type="button" class="dp-d' + (same(dt, sel) ? ' on' : '') + (off ? ' dp-x' : '') + '" data-d="' + iso(dt) + '" tabindex="' + (same(dt, focusDay) ? '0' : '-1') + '"' +
          (off ? ' aria-disabled="true"' : '') + (same(dt, sel) ? ' aria-pressed="true"' : '') + ' aria-label="' + fFull.format(dt) + '">' + d + '</button>';
      }
      var late = '';
      if (lateCut()) {
        var lt = [X(L, '¿Lo necesitas para mañana?', 'Need it for tomorrow?'), X(L, 'Escríbenos y lo consultamos con el operador', 'Message us and we\u2019ll check with the operator')];
        late = '<p class="dp-late">' + lt[0] + ' <a href="' + waLink(X(L, 'Hola, quiero saber si hay cupo para mañana', 'Hi, is there space for tomorrow?')) + '" target="_blank" rel="noopener">' + lt[1] + '</a></p>';
      }
      pop.innerHTML = h + '</div>' + late;
    }
    function open() { if (!pop.hidden) return; if (sel) { view = new Date(sel.getFullYear(), sel.getMonth(), 1); focusDay = new Date(sel); } render(); pop.hidden = false; btn.setAttribute('aria-expanded', 'true');
      var f = $('.dp-d[tabindex="0"]:not(.dp-x)', pop) || $('.dp-d:not(.dp-x)', pop); if (f) f.focus(); }
    function close(refocus) { if (pop.hidden) return; pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); if (refocus) btn.focus(); }
    function pick(s) { var p = s.split('-'); sel = new Date(+p[0], +p[1] - 1, +p[2]); input.value = s; val.textContent = fLong.format(sel); root.classList.add('has');
      btn.setAttribute('aria-invalid', 'false'); close(true); syncQ(s); dayNote(sel); onPick(); }
    // atajos "Mañana · dom 22 nov" / "Pasado mañana · lun 23 nov" (21-nov, P4): salen de firstDay(), así que pasadas
    // las 10 PM RD (CUTOFF_H) el primero ya es pasado mañana. Debajo, el corte dicho antes de que pase.
    var qd = null, fQ = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' });
    function qLabel(d) { var o = {}; fQ.formatToParts(d).forEach(function (x) { o[x.type] = String(x.value).replace(/\.$/, ''); });
      return lg(L) === 'en' ? o.weekday + ', ' + o.month + ' ' + o.day : o.weekday + ' ' + o.day + ' ' + o.month; }
    function syncQ(s) { if (qd) $$('.dp-qb', qd).forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.d === s ? 'true' : 'false'); }); }
    if (btn && !$('.dp-q', root)) {
      var lateQ = lateCut(), qn = [X(L, 'Mañana', 'Tomorrow'), X(L, 'Pasado mañana', 'Day after')];
      qd = document.createElement('div'); qd.className = 'dp-q';
      openDays(min, 2).forEach(function (o) {
        var k = o.k, d = o.d, b = document.createElement('button'), w = lateQ ? (k ? '' : qn[1]) : (qn[k] || '');
        b.type = 'button'; b.className = 'dp-qb'; b.dataset.d = iso(d); b.setAttribute('aria-pressed', 'false');
        b.textContent = w ? w + ' · ' : ''; var sp = document.createElement('span'); sp.className = 'dp-qd'; sp.textContent = qLabel(d); b.appendChild(sp);
        b.addEventListener('click', function () { pick(b.dataset.d); ev('date_quick'); });
        qd.appendChild(b);
      });
      btn.parentNode.insertBefore(qd, btn);
      var cut = document.createElement('p'); cut.className = 'dp-cut';
      if (isClosed(iso(min))) cut.textContent = '';
      else if (!lateQ) cut.textContent = X(L, '¿Para mañana? Todavía puedes reservar esta noche, aunque sea tarde.', 'For tomorrow? You can still book tonight, even late.');
      else { cut.textContent = X(L, '¿Lo necesitas para mañana?', 'Need it for tomorrow?') + ' '; var ca = document.createElement('a');
        ca.href = waLink(X(L, 'Hola, quiero saber si hay cupo para mañana', 'Hi, is there space for tomorrow?')); ca.target = '_blank'; ca.rel = 'noopener';
        ca.textContent = X(L, 'Escríbenos y lo consultamos con el operador', 'Message us and we\u2019ll check with the operator'); cut.appendChild(ca); }
      btn.parentNode.insertBefore(cut, btn.nextSibling);
    }
    // 15-dic (Clarity: clics muertos en el calendario de Catalina): tocar un día no disponible ya no es un toque muerto.
    // Día pasado (hora de Cancún, UTC−5) → "ya pasó"; hoy u otro día cerrado → WhatsApp con la fecha escrita. Medir 22-dic: evento dp_off.
    function offNote(s) {
      var p = s.split('-'), d = new Date(+p[0], +p[1] - 1, +p[2]), rd = new Date(Date.now() - 5 * 3600 * 1000), today = new Date(rd.getUTCFullYear(), rd.getUTCMonth(), rd.getUTCDate());
      var n = $('.dp-xn', pop); if (!n) { n = document.createElement('p'); n.className = 'dp-xn'; n.setAttribute('role', 'status'); var g = $('.dp-g', pop); g.parentNode.insertBefore(n, g.nextSibling); }
      n.textContent = '';
      if (d < today) { n.textContent = X(L, 'Esa fecha ya pasó. Elige otra.', 'That date has passed. Pick another one.'); ev('dp_off_past'); return; }
      if (isClosed(s)) { n.textContent = X(L, 'Ese día no hay salidas del catamarán (festivo). Elige otra fecha.', 'There are no catamaran departures that day (holiday). Please pick another date.'); ev('dp_off_closed'); return; }
      n.appendChild(document.createTextNode(X(L, 'Esa fecha no se puede reservar en línea.', 'That date can\u2019t be booked online.') + ' '));
      var a = document.createElement('a'); a.target = '_blank'; a.rel = 'noopener';
      a.href = waLink(X(L, 'Hola, quiero saber si hay cupo para ', 'Hi, is there space for ') + (root.closest('[data-tour-l]') ? root.closest('[data-tour-l]').dataset.tourL + ' · ' : '') + fLong.format(d));
      a.textContent = X(L, 'Escríbenos por WhatsApp y lo consultamos', 'Message us on WhatsApp and we\u2019ll check');
      a.addEventListener('click', function () { ev('dp_off_wa'); }); n.appendChild(a); ev('dp_off');
    }
    function moveFocus(days) { var n = new Date(focusDay); n.setDate(n.getDate() + days); if (n < min || n > max) return; focusDay = n;
      if (n.getMonth() !== view.getMonth() || n.getFullYear() !== view.getFullYear()) view = new Date(n.getFullYear(), n.getMonth(), 1);
      render(); var f = $('.dp-d[data-d="' + iso(n) + '"]', pop); if (f) f.focus(); }
    btn.addEventListener('click', function () { pop.hidden ? open() : close(true); });
    pop.addEventListener('click', function (e) {
      e.stopPropagation();
      var t = e.target.closest('button'); if (!t || t.disabled) return;
      if (t.dataset.nav) { view = new Date(view.getFullYear(), view.getMonth() + (+t.dataset.nav), 1); focusDay = new Date(Math.max(min, view)); render(); var f = $('.dp-nav[data-nav="' + t.dataset.nav + '"]', pop); if (f && !f.disabled) f.focus(); return; }
      if (t.classList.contains('dp-x')) { offNote(t.dataset.d); return; }
      if (t.dataset.d) pick(t.dataset.d);
    });
    pop.addEventListener('keydown', function (e) {
      var k = e.key;
      if (k === 'Escape') { e.preventDefault(); close(true); return; }
      if (!e.target.classList.contains('dp-d')) return;
      var mv = { ArrowLeft: -1, ArrowRight: 1, ArrowUp: -7, ArrowDown: 7 }[k];
      if (mv) { e.preventDefault(); focusDay = new Date(e.target.dataset.d.replace(/-/g, '/')); moveFocus(mv); }
    });
    document.addEventListener('click', function (e) { if (e.target.isConnected && !root.contains(e.target)) close(false); });
    return { el: btn, input: input, pick: pick, first: iso(min) };
  }

  // pista concreta por campo cuando falla la validación del paso 2 (4-dic)
  var HINT = {
    email: { es: 'Escribe un correo como nombre@gmail.com', en: 'Enter an email like name@gmail.com', fr: 'Saisissez un e-mail comme nom@gmail.com', pt: 'Digite um e-mail como nome@gmail.com', de: 'Geben Sie eine E-Mail wie name@gmail.com ein', it: 'Inserisci un’e-mail come nome@gmail.com', pl: 'Wpisz e-mail, np. imie@gmail.com' },
    hotel: { es: 'Escribe el nombre de tu hotel (por ejemplo, Riu Cancun) o elígelo de la lista', en: 'Type your hotel name (for example, Riu Cancun) or pick it from the list', fr: 'Saisissez le nom de votre hôtel (par ex. Riu Cancun) ou choisissez-le dans la liste', pt: 'Digite o nome do seu hotel (por exemplo, Riu Cancun) ou escolha na lista', de: 'Geben Sie Ihr Hotel ein (z. B. Riu Cancun) oder wählen Sie es aus der Liste', it: 'Scrivi il nome del tuo hotel (ad es. Riu Cancun) o sceglilo dall’elenco', pl: 'Wpisz nazwę hotelu (np. Riu Cancun) lub wybierz ją z listy' },
    near: { es: 'Escribe tu dirección o un lugar conocido cerca', en: 'Type your address or a known place nearby', fr: 'Saisissez votre adresse ou un lieu connu à proximité', pt: 'Digite seu endereço ou um lugar conhecido perto', de: 'Geben Sie Ihre Adresse oder einen bekannten Ort in der Nähe ein', it: 'Scrivi il tuo indirizzo o un luogo noto vicino', pl: 'Wpisz adres lub znane miejsce w pobliżu' }
  };
  function fldHint(i, L) { var h = HINT[i.name]; return h ? (h[lg(L)] || h.en) : ''; }
  function showHint(i, t) {
    var h = i._hint;
    if (!h) { h = document.createElement('p'); h.className = 'msg fld-msg'; h.setAttribute('role', 'alert'); var at = i.closest('.fld') || i; at.parentNode.insertBefore(h, at.nextSibling); i._hint = h; }
    h.textContent = t; h.hidden = false;
  }

  function setup(form) {
    var L = lg(form.dataset.lang), T = S[L] || S.en;
    var adult = parseFloat(form.dataset.adult) || 0, child = parseFloat(form.dataset.child) || 0, mode = form.dataset.mode;
    var a = $('[name=adults]', form), c = $('[name=children]', form);
    var pay = $('.pay', form), chat = $('.chat', form), msg = $('.msg', form);
    var dpRoot = $('.dp', form), dp = dpRoot ? picker(dpRoot, L, function () { refresh(); }) : null, date = dp ? dp.input : null;
    form._dp = dp; // 8-dic: "Retoma tu reserva" pone la fecha guardada

    function clamp(inp) { var v = parseInt(inp.value, 10), mn = +inp.min, mx = +inp.max; if (isNaN(v)) v = mn; inp.value = Math.max(mn, Math.min(mx, v)); }
    // Uvero Alto / Cap Cana hotels: Saona, Catalina, Santo Domingo cost $85 / $42.50 and need 4+ people (same rule as Make)
    function zone85() { var hi = $('[name=hotel]', form), r = $('input[value=nohotel]', form);
      return PK_GROUP[form.dataset.slug] === 'isl' && !!hi && !(r && r.checked) && ZONE85.test(normH(hi.value)); }
    function pax() { return (a ? +a.value : 0) + (c ? +c.value : 0); }
    function total() { if (veh && veh.length) return vTotal(); var z = zone85(); return (a ? +a.value : 0) * (z ? 85 : adult) + (c ? +c.value : 0) * (z ? 42.5 : child); }
    // product options (dolphin programs, buggy vehicles, private boat sizes): pick one, price and WhatsApp text follow it
    var opts = null, optI = 0;
    try { opts = form.dataset.opts ? JSON.parse(form.dataset.opts) : null; } catch (e) { opts = null; }
    if (opts && opts.length) {
      var top = $('.bk-top', form), ob = document.createElement('div');
      ob.className = 'fld bk-opts';
      ob.innerHTML = '<span class="lbl">' + (form.dataset.optsLbl || (X(L, 'Elige una opción', 'Choose an option'))) + '</span><div class="opt-l" role="radiogroup"></div>';
      opts.forEach(function (o, i) {
        var lb = document.createElement('label');
        lb.innerHTML = '<input type="radio" name="' + form.id + '-opt" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span class="opt-c"><b class="opt-n"></b><b class="opt-p"></b><span class="opt-d"></span></span>';
        $('.opt-n', lb).textContent = o.n; $('.opt-d', lb).textContent = o.d || ''; $('.opt-p', lb).textContent = money(o.p);
        $('.opt-l', ob).appendChild(lb);
      });
      top.parentNode.insertBefore(ob, top.nextSibling);
      var kids = $('.bk-kids', form); if (kids && form.dataset.optsNote) kids.textContent = form.dataset.optsNote; else if (kids) kids.hidden = true;
      var showOpt = function () {
        var o = opts[optI], pb = $('.bk-price', form); if (!pb) return;
        var fr = $('.bk-from', pb); if (fr) fr.hidden = true;
        $('b', pb).textContent = money(o.p); $('span:last-child', pb).textContent = o.u || o.n;
      };
      $$('input', ob).forEach(function (r) { r.addEventListener('change', function () { optI = +r.value; showOpt(); refresh(); syncSun(); ev('option_pick'); }); });
      showOpt();
    }

    // vehicle planner (buggy / ATV): how the group splits into vehicles; price = sum of vehicles
    var veh = null, vt = 0, vc = [], vAuto = true;
    try { veh = form.dataset.veh ? JSON.parse(form.dataset.veh) : null; } catch (e) { veh = null; }
    var VT = L === 'es' ? { type: 'Vehículo', how: '¿Cómo se reparten?', seat: ' asiento', seats: ' asientos', ok: 'Listo: {p} personas en {s} asientos.', short: 'Faltan {n} asiento(s) para {p} personas. Agrega un vehículo.', extra: 'Sobra(n) {n} asiento(s): pagas el vehículo completo.', none: 'Elige al menos un vehículo.', ppl: ' para {a} persona(s)', dep: '. Salida ', pk: ' (recogida {t})' }
                       : { type: 'Vehicle', how: 'How do you split up?', seat: ' seat', seats: ' seats', ok: 'All set: {p} people in {s} seats.', short: '{n} seat(s) missing for {p} people. Add a vehicle.', extra: '{n} empty seat(s): you pay for the whole vehicle.', none: 'Choose at least one vehicle.', ppl: ' for {a} people', dep: '. Departure ', pk: ' (pickup {t})' };
    VT = {"fr": {"type": "Véhicule", "how": "Comment vous répartissez-vous ?", "seat": " place", "seats": " places", "ok": "C’est bon : {p} personnes sur {s} places.", "short": "Il manque {n} place(s) pour {p} personnes. Ajoutez un véhicule.", "extra": "{n} place(s) vide(s) : vous payez le véhicule entier.", "none": "Choisissez au moins un véhicule.", "ppl": " pour {a} personne(s)", "dep": ". Départ ", "pk": " (prise en charge {t})"}, "pt": {"type": "Veículo", "how": "Como o grupo se divide?", "seat": " lugar", "seats": " lugares", "ok": "Pronto: {p} pessoas em {s} lugares.", "short": "Faltam {n} lugar(es) para {p} pessoas. Adicione um veículo.", "extra": "Sobra(m) {n} lugar(es): você paga o veículo inteiro.", "none": "Escolha pelo menos um veículo.", "ppl": " para {a} pessoa(s)", "dep": ". Saída ", "pk": " (busca {t})"}, "de": {"type": "Fahrzeug", "how": "Wie teilen Sie sich auf?", "seat": " Sitz", "seats": " Sitze", "ok": "Passt: {p} Personen auf {s} Sitzen.", "short": "Es fehlen {n} Sitz(e) für {p} Personen. Fügen Sie ein Fahrzeug hinzu.", "extra": "{n} Sitz(e) frei: Sie zahlen das ganze Fahrzeug.", "none": "Wählen Sie mindestens ein Fahrzeug.", "ppl": " für {a} Person(en)", "dep": ". Abfahrt ", "pk": " (Abholung {t})"}, "it": {"type": "Veicolo", "how": "Come vi dividete?", "seat": " posto", "seats": " posti", "ok": "Perfetto: {p} persone su {s} posti.", "short": "Mancano {n} posto/i per {p} persone. Aggiungi un veicolo.", "extra": "{n} posto/i vuoto/i: paghi il veicolo intero.", "none": "Scegli almeno un veicolo.", "ppl": " per {a} persona/e", "dep": ". Partenza ", "pk": " (prelievo {t})"}, "pl": {"type": "Pojazd", "how": "Jak się dzielicie?", "seat": " miejsce", "seats": " miejsca", "ok": "Gotowe: {p} osób na {s} miejscach.", "short": "Brakuje {n} miejsc dla {p} osób. Dodaj pojazd.", "extra": "Wolne miejsca: {n}. Płacisz za cały pojazd.", "none": "Wybierz co najmniej jeden pojazd.", "ppl": " dla {a} os.", "dep": ". Wyjazd ", "pk": " (odbiór {t})"}}[lg(L)] || VT;
    function vSeats() { return veh[vt].v.reduce(function (s, o, i) { return s + o.s * (vc[i] || 0); }, 0); }
    function vTotal() { return veh[vt].v.reduce(function (s, o, i) { return s + o.p * (vc[i] || 0); }, 0); }
    function vText() { return veh[vt].v.map(function (o, i) { return vc[i] ? vc[i] + ' × ' + o.n : ''; }).filter(Boolean).join(' + '); }
    // cheapest split that seats everyone exactly; ties go to fewer vehicles
    function vSuggest(p) {
      var v = veh[vt].v, best = [{ c: 0, n: 0, k: [] }];
      for (var x = 1; x <= p; x++) { best[x] = null;
        v.forEach(function (o, i) { var b = best[x - o.s]; if (x - o.s < 0 || !b) return;
          var c = b.c + o.p, n = b.n + 1; if (!best[x] || c < best[x].c || (c === best[x].c && n < best[x].n)) { var k = b.k.slice(); k[i] = (k[i] || 0) + 1; best[x] = { c: c, n: n, k: k }; } }); }
      vc = v.map(function (o, i) { return (best[p] && best[p].k[i]) || 0; });
    }
    if (veh && veh.length) {
      var vtop = $('.bk-top', form), vb = document.createElement('div');
      vb.className = 'bk-veh';
      vb.innerHTML = (veh.length > 1 ? '<div class="fld"><span class="lbl">' + VT.type + '</span><div class="seg" role="radiogroup"></div></div>' : '') +
        '<div class="fld"><span class="lbl">' + VT.how + '</span><div class="veh-l"></div></div><p class="veh-st" aria-live="polite"></p>';
      if (veh.length > 1) veh.forEach(function (t, i) { var lb = document.createElement('label');
        lb.innerHTML = '<input type="radio" name="' + form.id + '-vt" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span></span>';
        $('span', lb).textContent = t.n; $('.seg', vb).appendChild(lb); });
      // after date + people, so people are chosen first
      var r2 = $('.row2', form); (r2 || vtop).parentNode.insertBefore(vb, (r2 || vtop).nextSibling);
      var kidsV = $('.bk-kids', form); if (kidsV) { if (form.dataset.vehNote) kidsV.textContent = form.dataset.vehNote; else kidsV.hidden = true; }
      var drawV = function () {
        var l = $('.veh-l', vb); l.innerHTML = '';
        veh[vt].v.forEach(function (o, i) {
          var row = document.createElement('div'); row.className = 'veh-r';
          row.innerHTML = '<span class="veh-n"><b></b><small></small></span><div class="step" role="group"><button type="button" class="vb" data-d="-1">−</button><output></output><button type="button" class="vb" data-d="1">+</button></div>';
          $('b', row).textContent = o.n; $('small', row).textContent = o.s + (o.s > 1 ? VT.seats : VT.seat) + ' · ' + money(o.p);
          $('.step', row).setAttribute('aria-label', o.n);
          $$('.vb', row)[0].setAttribute('aria-label', (X(L, 'Quitar ', 'Remove ')) + o.n);
          $$('.vb', row)[1].setAttribute('aria-label', (X(L, 'Agregar ', 'Add ')) + o.n);
          $('output', row).textContent = vc[i] || 0;
          $$('.vb', row).forEach(function (b) { b.addEventListener('click', function () { vAuto = false; vc[i] = Math.max(0, Math.min(15, (vc[i] || 0) + (+b.dataset.d))); $('output', row).textContent = vc[i]; showV(); refresh(); ev('vehicle_edit'); }); });
          l.appendChild(row);
        });
      };
      var showV = function () {
        var p = a ? +a.value : 1, s = vSeats(), st = $('.veh-st', vb), pb = $('.bk-price', form);
        st.className = 'veh-st' + (s < p || !s ? ' bad' : '');
        st.textContent = !s ? VT.none : s < p ? VT.short.replace('{n}', p - s).replace('{p}', p) : s > p ? VT.extra.replace('{n}', s - p) : VT.ok.replace('{p}', p).replace('{s}', s);
        if (pb) { var fr = $('.bk-from', pb); if (fr) fr.hidden = true; $('b', pb).textContent = money(vTotal()); $('span:last-child', pb).textContent = veh[vt].n + (vText() ? ' · ' + vText() : ''); }
      };
      $$('input[name="' + form.id + '-vt"]', vb).forEach(function (r) { r.addEventListener('change', function () { vt = +r.value; vSuggest(a ? +a.value : 1); vAuto = true; drawV(); showV(); refresh(); ev('vehicle_type'); }); });
      var resync = function () { vSuggest(a ? +a.value : 1); vAuto = true; drawV(); showV(); };
      if (a) a.addEventListener('change', resync);
      $$('.sb', form).forEach(function (b) { b.addEventListener('click', function () { setTimeout(function () { resync(); refresh(); }, 0); }); });
      resync();
      form._vehBad = function () { var p = a ? +a.value : 1, s = vSeats(); return !s || s < p ? $('.veh-st', vb).textContent : ''; };
    }
    function waText() {
      var vs = veh && veh.length ? veh[vt].n + (vText() ? ': ' + vText() + ' = ' + money(vTotal()) : '') : '';
      var t = T.wa_msg.replace('{tour}', form.dataset.tourL + (opts && opts.length ? ' (' + opts[optI].n + ')' : vs ? ' (' + vs + ')' : ''));
      if (date && date.value) t += T.wa_on.replace('{d}', fmtDate(date.value, L));
      if (a) t += vs ? VT.ppl.replace('{a}', a.value) : T.wa_for.replace('{a}', a.value);
      if (c && +c.value > 0) t += T.wa_kids.replace('{c}', c.value) + KR(c);
      var ib = $('[name=infants]', form); if (ib && +ib.value > 0) t += ' + ' + bbWord(L, ib.value) + (BB[lg(L)] || BB.en)[1];
      if (mode !== 'pay' && PK_SHIFTS[PK_GROUP[form.dataset.slug]]) t += (X(L, '. Salida ', '. Departure ')) + shLabs(PK_GROUP[form.dataset.slug], L)[shiftIdx | 0];
      var hv = mode !== 'pay' && $('[name=hotel]', form) ? $('[name=hotel]', form).value.trim() : '';
      if (hv) { var ct = curTime(); t += '. Hotel: ' + hv + (ct ? (X(L, ' (recogida ', ' (pickup ')) + ct.split(' · ')[0] + ')' : ''); }
      return t + '.';
    }
    function refresh() {
      if (pay) pay.textContent = (zone85() && pax() < 4) ? X(L, 'Mínimo 4 personas desde tu hotel · Reservar por WhatsApp', 'Min. 4 people from your hotel · Book on WhatsApp') : T.book_total.replace('{t}', money(total()));
      var zn = $('.bk-zone-msg', form), z = zone85();
      if (z && !zn && pay) { zn = document.createElement('p'); zn.className = 'bk-zone-msg'; zn.setAttribute('aria-live', 'polite'); payAnc(pay).parentNode.insertBefore(zn, payAnc(pay)); }
      if (zn) { zn.hidden = !z; zn.textContent = z ? (X(L, 'Hoteles de Uvero Alto y Cap Cana: $85 por adulto / $42.50 por niño, recogida directa en tu hotel, mínimo 4 personas.', 'Uvero Alto and Cap Cana hotels: $85 per adult / $42.50 per child, direct pickup at your hotel, minimum 4 people.')) : ''; }
      if (chat) chat.href = waLink(waText());
    }
    var pkN = $('.pk-n', form), pkH = $('.pk-h', form), hotelIn = $('[name=hotel]', form), nearIn = $('[name=near]', form), nearBox = $('.pk-near', form);
    // "I don't know my hotel yet": many customers book weeks ahead and leave at the hotel field (Clarity 12-nov)
    var HL = { es: ['Aún no sé mi hotel. Te escribimos antes del tour para la hora de recogida.', 'Hotel por confirmar'], en: ['I don’t know my hotel yet. We’ll message you before the tour with your pickup time.', 'Hotel to be confirmed'], fr: ['Je ne connais pas encore mon hôtel. Nous vous écrirons avant l’excursion pour l’heure de prise en charge.', 'Hôtel à confirmer'], pt: ['Ainda não sei meu hotel. Escrevemos antes do passeio com o horário de busca.', 'Hotel a confirmar'], de: ['Ich kenne mein Hotel noch nicht. Wir schreiben Ihnen vor dem Ausflug die Abholzeit.', 'Hotel wird noch bestätigt'], it: ['Non so ancora il mio hotel. Ti scriviamo prima dell’escursione con l’orario di prelievo.', 'Hotel da confermare'], pl: ['Nie znam jeszcze hotelu. Napiszemy przed wycieczką z godziną odbioru.', 'Hotel do potwierdzenia'] }[lg(form.dataset.lang)];
    var hLater = null;
    if (pkH && hotelIn && mode === 'pay') {
      var hl = document.createElement('label'); hl.className = 'opt pk-later'; hl.style.marginTop = '.5rem'; hl.style.fontSize = '.92rem';
      hl.innerHTML = '<input type="checkbox" name="hotel_later"><span></span>'; hl.lastChild.textContent = HL[0];
      pkH.appendChild(hl); hLater = hl.firstChild;
      function hlVis() { if (!hLater.checked) hl.hidden = hotelIn.value.trim().length >= 3; } ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, hlVis); }); hlVis();
      hLater.addEventListener('change', function () { hotelIn.disabled = hLater.checked; if (hLater.checked) { hotelIn.value = ''; hotelIn.setAttribute('aria-invalid', 'false'); ev('hotel_later'); } syncPk(); refresh(); });
    }
    function later() { return !!(hLater && hLater.checked); }
    function pkMode() { var r = $('input[value=nohotel]', form); return r && r.checked ? 'nohotel' : 'hotel'; }
    function nhMode() { var r = $('input[value=meet]', form); return r && r.checked ? 'meet' : 'near'; }
    function syncPk() {
      if (!pkN) return;
      var no = pkMode() === 'nohotel', near = nhMode() === 'near';
      pkN.hidden = !no; pkH.hidden = no; hotelIn.required = !no && !later(); nearIn.required = no && near; nearBox.hidden = !(no && near);
    }
    $$('input[type=radio]', form).forEach(function (r) { r.addEventListener('change', function () { syncPk(); refresh(); }); });
    syncPk();
    function pickupValue() {
      var hv0 = later() ? HL[1] : cleanHotel(hotelIn.value);
      if (grp === 'im') return pkMode() === 'hotel' ? hv0 + ' · Salida ' + PK_SHIFTS.im.en[shiftIdx | 0] : nearVal();
      if (grp === 'bg') return (pkMode() === 'hotel' ? hv0 : (nhMode() === 'meet' ? T.pk_val_meet : T.pk_val_near + nearIn.value.trim())) + ' · Tour ' + PK_SHIFTS.bg.en[shiftIdx | 0];
      if (pkMode() === 'hotel') return hv0 + (sunset() ? ' · SUNSET 4-6 PM' : '');
      return (nhMode() === 'meet' ? T.pk_val_meet : T.pk_val_near + nearIn.value.trim()) + (sunset() ? ' · SUNSET 4-6 PM' : '');
    }
    // departure choice (Party Boat / Snorkel / Horseback) + pickup time shown before paying
    var slug = form.dataset.slug, grp = PK_GROUP[slug], shiftIdx = 0, pkTime = null;
    if (grp && hotelIn) {
      var pkSel = $('.pk-sel', form) || hotelIn.closest('.fld');
      if (PK_SHIFTS[grp] && pkSel) {
        var labs = shLabs(grp, L), sh = document.createElement('div');
        sh.className = 'fld pk-shift';
        sh.innerHTML = '<span class="lbl">' + (X(L, 'Salida', 'Departure')) + '</span><div class="seg' + (labs.length === 3 ? ' seg3' : labs.length > 2 ? ' seg4' : '') + '" role="radiogroup"></div>';
        labs.forEach(function (t, i) {
          var lb = document.createElement('label');
          lb.innerHTML = '<input type="radio" name="' + form.id + '-shift" value="' + i + '"' + (i === 0 ? ' checked' : '') + '><span></span>';
          $('span', lb).textContent = t; $('.seg', sh).appendChild(lb);
        });
        pkSel.parentNode.insertBefore(sh, pkSel);
        $$('input', sh).forEach(function (r) { r.addEventListener('change', function () { shiftIdx = +r.value; showTime(); if (form._nearShow) form._nearShow(); refresh(); }); });
      }
      pkTime = document.createElement('p'); pkTime.className = 'pk-time'; pkTime.setAttribute('aria-live', 'polite'); pkTime.hidden = true;
      hotelIn.parentNode.appendChild(pkTime);
    }
    // Cancún (Carlos 28-nov): cliente en Airbnb/casa → buscamos su dirección y el punto del operador más cercano (hotel u Oxxo/plaza) con la hora de su salida.
    // Si el punto está a más de 1 km o no encontramos la dirección: NO adivinamos → "REVISAR" (lo confirma una persona por correo).
    var NT = {
      es: ['📍 Usar mi ubicación', 'Buscando…', 'Recogida: {p} (a {d} m de {a}) · {t}', 'No encontramos un punto de recogida cerca de esa dirección. Te confirmamos el punto y la hora por correo y WhatsApp el día antes.', 'No pudimos ubicar esa dirección. Te confirmamos el punto y la hora por correo y WhatsApp el día antes.', 'tu ubicación'],
      en: ['📍 Use my location', 'Searching…', 'Pickup: {p} ({d} m from {a}) · {t}', 'There is no pickup point near that address. We confirm the spot and time by email and WhatsApp the day before.', 'We couldn’t find that address. We confirm the spot and time by email and WhatsApp the day before.', 'your location'],
      fr: ['📍 Utiliser ma position', 'Recherche…', 'Prise en charge : {p} (à {d} m de {a}) · {t}', 'Aucun point de prise en charge près de cette adresse. Nous confirmons le lieu et l’heure par e-mail et WhatsApp la veille.', 'Adresse introuvable. Nous confirmons le lieu et l’heure par e-mail et WhatsApp la veille.', 'votre position'],
      pt: ['📍 Usar minha localização', 'Buscando…', 'Busca: {p} (a {d} m de {a}) · {t}', 'Não há ponto de busca perto desse endereço. Confirmamos o local e o horário por e-mail e WhatsApp no dia anterior.', 'Não encontramos esse endereço. Confirmamos o local e o horário por e-mail e WhatsApp no dia anterior.', 'sua localização'],
      de: ['📍 Meinen Standort verwenden', 'Suche…', 'Abholung: {p} ({d} m von {a}) · {t}', 'Kein Abholpunkt in der Nähe dieser Adresse. Ort und Zeit bestätigen wir am Vortag per E-Mail und WhatsApp.', 'Adresse nicht gefunden. Ort und Zeit bestätigen wir am Vortag per E-Mail und WhatsApp.', 'Ihrem Standort'],
      it: ['📍 Usa la mia posizione', 'Ricerca…', 'Ritiro: {p} (a {d} m da {a}) · {t}', 'Nessun punto di ritiro vicino a questo indirizzo. Confermiamo luogo e orario via e-mail e WhatsApp il giorno prima.', 'Indirizzo non trovato. Confermiamo luogo e orario via e-mail e WhatsApp il giorno prima.', 'la tua posizione'],
      pl: ['📍 Użyj mojej lokalizacji', 'Szukam…', 'Odbiór: {p} ({d} m od {a}) · {t}', 'Brak punktu odbioru w pobliżu tego adresu. Miejsce i godzinę potwierdzimy e-mailem i przez WhatsApp dzień wcześniej.', 'Nie znaleźliśmy tego adresu. Miejsce i godzinę potwierdzimy e-mailem i przez WhatsApp dzień wcześniej.', 'Twojej lokalizacji']
    }[L] ;
    var GEOP = null, MAXM = 1000;
    function geoLoad(cb) { if (GEOP) return cb(GEOP); fetch((document.querySelector('link[rel=stylesheet][href*="style.css"]').getAttribute('href').split('style.css')[0]) + 'data/pickup-geo.json').then(function (r) { return r.json(); }).then(function (j) { GEOP = j; cb(j); }).catch(function () { cb([]); }); }
    function distM(a, b, c, d) { var R = 6371000, r = Math.PI / 180, x = (d - b) * r * Math.cos((a + c) / 2 * r), y = (c - a) * r; return Math.round(Math.sqrt(x * x + y * y) * R); }
    function nearest(lat, lon, cb) { geoLoad(function (P) { var o = P.map(function (p) { return { n: p[0], d: distM(lat, lon, p[1], p[2]), t: p[3] }; }).sort(function (a, b) { return a.d - b.d; }); cb(o.slice(0, 2)); }); }
    var nearRes = null, nearMsg = null, nearSeq = 0;
    if (grp === 'im' && nearIn && NT) {
      nearMsg = document.createElement('p'); nearMsg.className = 'pk-time'; nearMsg.setAttribute('aria-live', 'polite'); nearMsg.textContent = '\u00a0'; nearMsg.style.minHeight = '3.2em';
      var gb = document.createElement('button'); gb.type = 'button'; gb.className = 'btn btn-ghost btn-sm'; gb.style.marginTop = '.5rem'; gb.textContent = NT[0];
      nearIn.parentNode.appendChild(gb); nearIn.parentNode.appendChild(nearMsg);
      var nearShow = function () {
        if (!nearRes) { nearMsg.textContent = '\u00a0'; return; }
        var r = nearRes, ok = r.top && r.top[0] && r.top[0].d <= MAXM && r.top[0].t[shiftIdx | 0];
        r.ok = !!ok;
        nearMsg.textContent = r.err ? NT[4] : ok ? '✓ ' + NT[2].replace('{p}', r.top[0].n).replace('{d}', r.top[0].d).replace('{a}', r.label).replace('{t}', r.top[0].t[shiftIdx | 0]) : NT[3];
        nearMsg.hidden = false; refresh();
      };
      form._nearShow = nearShow;
      var setFrom = function (lat, lon, label, seq) { nearest(lat, lon, function (top) { if (seq !== nearSeq) return; nearRes = { lat: lat, lon: lon, label: label, top: top }; nearShow(); ev(top[0] && top[0].d <= MAXM ? 'near_auto' : 'near_review'); }); };
      var lookup = function () {
        var q = nearIn.value.trim(); if (q === nearQ) return; nearQ = q; // 23-dic: al salir del campo no se repite la misma búsqueda (movía el botón y se perdía el clic en Pagar)
        var seq = ++nearSeq; nearRes = null;
        if (q.length < 4) { nearMsg.textContent = '\u00a0'; return; }
        nearMsg.textContent = NT[1]; nearMsg.hidden = false;
        fetch('https://nominatim.openstreetmap.org/search?format=jsonv2&limit=1&countrycodes=mx&viewbox=-87.8,21.6,-86.5,19.9&bounded=1&q=' + encodeURIComponent(q))
          .then(function (r) { return r.json(); })
          .then(function (j) { if (seq !== nearSeq) return; if (!j.length) { nearRes = { err: 1, label: q, top: [] }; nearShow(); ev('near_notfound'); return; } setFrom(+j[0].lat, +j[0].lon, j[0].display_name.split(',').slice(0, 3).join(',').trim(), seq); })
          .catch(function () { if (seq === nearSeq) { nearRes = { err: 1, label: q, top: [] }; nearShow(); } });
      };
      var nearT = null, nearQ = null;
      nearIn.addEventListener('input', function () { clearTimeout(nearT); nearT = setTimeout(lookup, 900); });
      nearIn.addEventListener('change', function () { clearTimeout(nearT); lookup(); });
      gb.addEventListener('click', function () {
        if (!navigator.geolocation) return;
        nearMsg.textContent = NT[1]; nearMsg.hidden = false;
        navigator.geolocation.getCurrentPosition(function (p) {
          var la = p.coords.latitude, lo = p.coords.longitude, seq = ++nearSeq;
          if (!nearIn.value.trim()) nearIn.value = la.toFixed(5) + ', ' + lo.toFixed(5);
          nearQ = nearIn.value.trim();
          setFrom(la, lo, NT[5], seq); ev('near_gps');
        }, function () { nearMsg.textContent = NT[4]; }, { enableHighAccuracy: true, timeout: 10000 });
      });
    }
    function nearVal() {
      var a = cleanHotel(nearIn.value), r = nearRes, dep = PK_SHIFTS.im.en[shiftIdx | 0];
      var near2 = r && r.top ? r.top.map(function (x) { return x.n + ' ' + x.d + ' m'; }).join(', ') : '';
      if (r && r.ok) return X(L, 'Punto de recogida: ', 'Pickup point: ') + r.top[0].n + ' (' + r.top[0].d + X(L, ' m de tu dirección: ', ' m from your address: ') + a + ') · Salida ' + dep;
      return 'REVISAR · ' + X(L, 'Dirección: ', 'Address: ') + a + (near2 ? ' (cercanos: ' + near2 + ')' : ' (no ubicada)') + ' · Salida ' + dep;
    }
    function sunset() { return !!(opts && opts.length && opts[optI].k === 'sunset'); }
    function curTime() { if (grp === 'im' && pkMode() !== 'hotel') return nearRes && nearRes.ok ? nearRes.top[0].t[shiftIdx | 0] : ''; return grp && pkMode() === 'hotel' && !sunset() ? pickupTime(slug, hotelIn.value, shiftIdx) : ''; }
    form._hotelOk = function () { return !!grp && !!hotelIn && !hotelIn.disabled && pkMode() === 'hotel' && (noTime(hotelIn.value) || (hotelIn.value.trim().length > 2 && hotelIn.value === hotelIn.defaultValue) /* nombre puesto por nuestra página de hotel; en Cancún el precio no cambia por zona */ || [0, 1, 2, 3].some(function (i) { return !!pickupTime(slug, hotelIn.value.trim(), i); })); };
    function syncSun() { var s = $('.pk-shift', form), st1 = !!$('.bk-next', form) && !form.classList.contains('st2'); if (s) s.hidden = sunset() || st1; if (typeof showTime === 'function') showTime(); }
    form._syncSun = syncSun;
    function showTime() {
      if (!pkTime) return;
      var t = curTime(), v = hotelIn.value.trim();
      if (t) { pkTime.textContent = '✓ ' + (X(L, 'Recogida en tu hotel: ', 'Pickup at your hotel: ')) + t + ((WA ? X(L, ' (te lo confirmamos por WhatsApp el día antes)', ' (we confirm on WhatsApp the day before)') : X(L, ' (te lo confirmamos por correo el día antes)', ' (we confirm it by email the day before)'))); pkTime.hidden = false; }
      else if (v.length >= 3 || sunset()) { pkTime.textContent = sunset() ? (X(L, 'Paseo al atardecer de 4:00 a 6:00 PM. Te confirmamos la hora de recogida en tu hotel por WhatsApp.', 'Sunset ride from 4:00 to 6:00 PM. We confirm your hotel pickup time on WhatsApp.')) : (X(L, 'Hora de recogida por confirmar: te la enviamos por correo y WhatsApp el día antes.', 'Pickup time to be confirmed: we send it by email and WhatsApp the day before.')); pkTime.hidden = false; }
      else pkTime.hidden = true;
    }
    if (hotelIn) ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, refresh); });
    if (pkTime) { ['input', 'change'].forEach(function (k) { hotelIn.addEventListener(k, showTime); }); $$('input[type=radio]', form).forEach(function (r) { r.addEventListener('change', showTime); }); showTime(); }
    syncSun();
    $$('.sb', form).forEach(function (b) {
      b.addEventListener('click', function () { var inp = $('input', b.parentNode); inp.value = (+inp.value || 0) + (+b.dataset.step); clamp(inp); refresh(); });
    });
    [a, c, $('[name=infants]', form)].forEach(function (inp) { if (inp) inp.addEventListener('change', function () { clamp(inp); refresh(); }); });
    refresh();

    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (mode !== 'pay') { conv(CV_WA); waLog(form, 'formulario (enviar)'); window.open(waLink(waText()), '_blank', 'noopener'); return; }
      var bad = [];
      $$('input[required]', form).forEach(function (i) {
        if (i.closest('[hidden]')) return;
        var ok = i.checkValidity() && i.value.trim().length >= (i.name === 'name' || i.name === 'hotel' || i.name === 'near' ? 2 : 1);
        if (i.name === 'whatsapp') ok = ok && i.value.replace(/\D/g, '').length >= 8;
        if (i.name === 'email') ok = ok && /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(i.value.trim()); // correo sin punto: Make lo rechaza (4-dic, igual que PC)
        if (i.name === 'date') ok = ok && i.value >= tomorrow() && !isClosed(i.value);
        i.setAttribute('aria-invalid', ok ? 'false' : 'true'); if (!ok) bad.push(i);
      });
      if (date && !(date.value && date.value >= tomorrow() && !isClosed(date.value))) { dp.el.setAttribute('aria-invalid', 'true'); bad.unshift(dp.el); } else if (dp) { dp.el.setAttribute('aria-invalid', 'false'); }
      if (bad.length) {
        var lbE = bad[0].id ? $('label[for="' + bad[0].id + '"]', form) : null, fl = bad[0].closest('.fld'), nm = lbE ? lbE.textContent : (fl && $('.lbl', fl) ? $('.lbl', fl).textContent : '');
        // 4-dic: el aviso iba debajo del botón (fuera de pantalla en móvil, botón fijo). Ahora: pista concreta bajo cada campo + aviso justo encima del botón pagar
        bad.forEach(function (i) { var h = fldHint(i, L); if (h) showHint(i, h); });
        msg.textContent = T.err_fields + (nm ? ' (' + nm.trim() + ')' : ''); msg.hidden = false;
        if (pay && pay.parentNode && msg.nextElementSibling !== payAnc(pay)) payAnc(pay).parentNode.insertBefore(msg, payAnc(pay));
        ev('book_missing_fields'); ev('book_missing_' + (bad[0].name || 'date')); bad[0].focus();
        try { bad[0].scrollIntoView({ block: 'center' }); } catch (x) {}
        return; }
      if (form._vehBad && form._vehBad()) { msg.textContent = form._vehBad(); msg.hidden = false; ev('book_veh_seats'); return; }
      if (grp === 'snk' && shiftIdx === 1 && c && +c.value > 0) { msg.textContent = X(L, 'El barco de las 3:00 PM es solo para adultos (18+). Con niños, elige el barco familiar de las 12:00 PM.', 'The 3:00 PM boat is adults only (18+). With children, choose the 12:00 PM family boat.'); msg.hidden = false; ev('book_snk_kids_pm'); return; }
      if (zone85() && pax() < 4) { msg.textContent = X(L, 'En hoteles de Uvero Alto y Cap Cana este tour sale desde 4 personas. Escríbenos por WhatsApp y te ayudamos.', 'From Uvero Alto and Cap Cana hotels this tour runs with 4 people or more. Message us on WhatsApp and we will help you.'); msg.hidden = false; ev('book_zone_min4'); try { window.open(waLink(waText()), '_blank', 'noopener'); } catch (e) {} return; }
      msg.hidden = true;
      cvBookOnce(); ev('book_submit'); fbev('InitiateCheckout');
      var hp = $('[name=website]', form);
      var body = new URLSearchParams({
        tour: form.dataset.tour, slug: form.dataset.slug, date: date.value, adults: a.value, children: c ? c.value : '0', infants: $('[name=infants]', form) ? $('[name=infants]', form).value : '0',
        hotel: pickupValue(), name: $('[name=name]', form) ? $('[name=name]', form).value.trim() : '',
        whatsapp: (function (v) { var d = v.replace(/\D/g, ''); return (d.length === 10 && v.trim().charAt(0) !== '+') ? '1' + d : d; })($('[name=whatsapp]', form) ? $('[name=whatsapp]', form).value : ''), email: $('[name=email]', form).value.trim(),
        lang: L, website: hp ? hp.value : '', pickup_time: curTime(), fuente: SRC, veh: veh && veh.length ? vc.map(function (n) { return n || 0; }).join(',') : ''
      });
      if (!HOOK) { msg.textContent = X(L, 'La reserva en línea abre muy pronto. Escríbenos a ' + (CFG.email || '') + ' y te apartamos el lugar.', 'Online booking opens very soon. Email ' + (CFG.email || '') + ' and we will hold your spot.'); msg.hidden = false; ev('book_soon'); return; }
      pay.disabled = true; pay.textContent = T.opening;
      var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 25000);
      fetch(HOOK, { method: 'POST', body: body, signal: ctl ? ctl.signal : undefined, credentials: 'omit', referrerPolicy: 'strict-origin' })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          clearTimeout(timer);
          if (j && j.ok && typeof j.url === 'string' && j.url.indexOf('https://checkout.stripe.com/') === 0) { ev('stripe_checkout'); window.location.assign(j.url); return; }
          throw new Error('no url');
        })
        .catch(function () {
          clearTimeout(timer); pay.disabled = false; refresh();
          msg.textContent = T.err_pay; msg.hidden = false; ev('book_pay_error'); if (chat) chat.focus();
        });
    });
    $$('input', form).forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid') === 'true') i.setAttribute('aria-invalid', 'false'); if (i._hint) i._hint.hidden = true; if (!$('[aria-invalid="true"]', form)) msg.hidden = true; }); });
    // landing "Saona mañana": fecha ya puesta en el primer día que se puede reservar (mañana, o pasado mañana tras las 10 PM RD)
    if (dp && dpRoot.hasAttribute('data-preset') && !date.value) dp.pick(dp.first);
  }
  // bebés gratis (0–4 en Saona/Catalina/Santo Domingo, 0–1 en Snorkel/Caballos): campo propio, no cambia el total; va a Make como infants → menores2
  var BB = { es: ['Bebés', ' (gratis)', ' bebé', ' bebés', 'Quitar uno', 'Agregar uno'], en: ['Babies', ' (free)', ' baby', ' babies', 'Remove one', 'Add one'], fr: ['Bébés', ' (gratuit)', ' bébé', ' bébés', 'Retirer', 'Ajouter'], pt: ['Bebês', ' (grátis)', ' bebê', ' bebês', 'Remover', 'Adicionar'], de: ['Babys', ' (gratis)', ' Baby', ' Babys', 'Entfernen', 'Hinzufügen'], it: ['Neonati', ' (gratis)', ' neonato', ' neonati', 'Rimuovi', 'Aggiungi'], pl: ['Niemowlęta', ' (gratis)', ' niemowlę', ' niemowląt', 'Usuń', 'Dodaj'] };
  function bbWord(L, n) { var w = BB[lg(L)] || BB.en; return n + (+n === 1 ? w[2] : w[3]); }
  $$('form.bk').forEach(function (form) {
    var c = $('[name=children]', form); if (!c || $('[name=infants]', form) || /party/.test(form.dataset.slug || '')) return;
    var cf = c.closest('.fld'), lb = cf ? $('.lbl', cf) : null; if (!cf || !lb) return;
    var m = (lb.textContent || '').match(/(\d+)\s*[–-]\s*\d+/), mx = m ? Math.max(0, +m[1] - 1) : 4;
    var w = BB[lg(form.dataset.lang)] || BB.en, id = (form.id || 'bk') + '-l-inf';
    var f = document.createElement('div'); f.className = 'fld fld-inf';
    f.innerHTML = '<span class="lbl" id="' + id + '"></span><div class="step" role="group" aria-labelledby="' + id + '"><button type="button" class="sb" data-step="-1">−</button><input name="infants" type="number" inputmode="numeric" min="0" max="6" value="0" aria-labelledby="' + id + '"><button type="button" class="sb" data-step="1">+</button></div>';
    $('.lbl', f).textContent = w[0] + ' 0–' + mx + w[1];
    var bs = $$('.sb', f); bs[0].setAttribute('aria-label', w[4]); bs[1].setAttribute('aria-label', w[5]);
    cf.parentNode.insertBefore(f, cf.nextSibling);
  });
  $$('form.bk').forEach(setup);
  // 'Tocó Reservar': first tap on any booking button (Check dates / Book now) or inside the booking form, once per page view
  var cvBookSent = false;
  function cvBookOnce() { if (!cvBookSent) { cvBookSent = true; conv(CV_BOOK); } }
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target.closest('a[href="#bk-side"],[data-open="bk-modal"],.hero-cta,.lb-cta,form.bk,.qk') : null;
    if (t) cvBookOnce();
  }, true);
  $$('form.bk').forEach(function (f) { var once = false; f.addEventListener('focusin', function () { if (!once) { once = true; ev('book_start'); } }); f.addEventListener('click', function () { if (!once) { once = true; ev('book_start'); } }); });

  // mobile modal
  var modal = $('#bk-modal'), lastFocus = null;
  function openM() { if (!modal) return; ev('book_open'); lastFocus = document.activeElement; modal.hidden = false; document.body.classList.add('lock'); var f = $('input,button.pay,a.chat', modal); if (f) f.focus(); $$('.qk').forEach(function (q) { if (q.sheetPass) q.sheetPass(); }); }
  function closeM() { if (!modal) return; modal.hidden = true; document.body.classList.remove('lock'); if (lastFocus) lastFocus.focus(); }
  $$('[data-open]').forEach(function (b) { b.addEventListener('click', openM); });
  // Solo abre la hoja si el enlace es de esta misma página y la hoja existe. Antes el "Reservar" del bloque final de las
  // páginas de precio (saona-island.html#bk-side, etc.) se cancelaba en el celular sin abrir nada: esas páginas no tienen hoja.
  function samePage(a) { var h = a.getAttribute('href') || ''; return !h || h.charAt(0) === '#' || (a.pathname === location.pathname && !!a.hash); }
  $$('.hero-cta, .final-b a[href="#bk-hero"]').forEach(function (a) {
    a.addEventListener('click', function (e) { if (modal && samePage(a) && window.matchMedia('(max-width:979px)').matches) { e.preventDefault(); openM(); } });
  });
  if (modal) {
    modal.addEventListener('click', function (e) { if (e.target === modal || e.target.hasAttribute('data-close')) closeM(); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !modal.hidden) closeM(); });
  }

  // hotel finder: the customer types the hotel and sees the pickup time (and the $85 zone rule) before booking
  function hotelFinder(inp, out, L, slug, cb) {
    var sent = false;
    function show() {
      var v = inp.value.trim(), t = pickupTime(slug, v, 0), z = PK_GROUP[slug] === 'isl' && ZONE85.test(normH(v)), m = '';
      if (t) m = X(L, 'Tu recogida: ', 'Your pickup: ') + t + (WA ? X(L, '. Te la confirmamos por WhatsApp el día antes.', '. We confirm it on WhatsApp the day before.') : X(L, '. Te la confirmamos por correo el día antes.', '. We confirm it by email the day before.'));
      else if (v.length >= 3) m = X(L, 'Hora de recogida por confirmar: te la enviamos por correo y WhatsApp el día antes.', 'Pickup time to be confirmed: we send it by email and WhatsApp the day before.');
      if (m && z) m += X(L, ' Desde hoteles de Uvero Alto y Cap Cana: $85 por adulto, $42.50 niños 5–8, mínimo 4 personas.', ' From Uvero Alto and Cap Cana hotels: $85 per adult, $42.50 children 5–8, minimum 4 people.');
      if (out) { out.textContent = m; out.hidden = !m; out.classList.toggle('ok', !!t); }
      if (t && !sent) { sent = true; ev('hotel_time_seen'); }
      if (cb) cb(v, t);
    }
    inp.addEventListener('input', show); inp.addEventListener('change', show);
    if (inp.form) inp.form.addEventListener('submit', function (e) { e.preventDefault(); inp.blur(); });
    show();
  }
  $$('form.hf-pk').forEach(function (f) {
    var inp = $('[name=hotel]', f), L = lg(f.dataset.lang), slug = f.dataset.slug, box = $(f.dataset.wa || '#wa-pk'), wa = box ? $('a[href*="wa.me/"]', box) : null, base = wa ? wa.href : '', own = $('.hf-wa', f);
    if (!inp) return;
    hotelFinder(inp, $('.hf-r', f), L, slug, function (v, t) {
      var link = v ? waLink((S[L] || S.en).wa_msg.replace('{tour}', f.dataset.tourL || '') + '. Hotel: ' + v + (t ? X(L, ' (recogida ', ' (pickup ') + t.split(' · ')[0] + ')' : '') + X(L, '. Mi fecha: ', '. My date: ')) : base;
      if (wa) wa.href = link;
      if (own) { own.href = link || own.href; own.hidden = v.length < 3; }
      // the desktop booking form gets the same hotel, so step 2 arrives filled in
      var side = document.getElementById('bk-side'), sh = side ? $('[name=hotel]', side) : null;
      if (sh && v && sh.value !== v) { sh.value = v; sh.dispatchEvent(new Event('input', { bubbles: true })); }
    });
  });

  // quick booking on the mobile offer card: date + people + live total on the first screen, then the full form opens prefilled
  $$('.qk').forEach(function (q) {
    var L = lg(q.dataset.lang), ad = parseFloat(q.dataset.adult) || 0, ch = parseFloat(q.dataset.child) || 0;
    var qa = $('[name=adults]', q), qc = $('[name=children]', q), qt = $('.qk-t', q), go = $('.qk-go', q);
    function clampQ(inp) { var v = parseInt(inp.value, 10), mn = +inp.min, mx = +inp.max; if (isNaN(v)) v = mn; inp.value = Math.max(mn, Math.min(mx, v)); }
    var qh = $('[name=hotel]', q), qwa = $('.qk-wa', q), TQ = S[L] || S.en, qtl = q.dataset.tourL || '', qsl = q.dataset.slug || '';
    function qz() { return !!qh && PK_GROUP[qsl] === 'isl' && ZONE85.test(normH(qh.value)); }
    function upd() {
      var z = qz(); qt.textContent = money((+qa.value || 0) * (z ? 85 : ad) + (+qc.value || 0) * (z ? 42.5 : ch));
      if (qwa) { var d = $('input[name=date]', q), t = TQ.wa_msg.replace('{tour}', qtl);
        if (d && d.value) t += TQ.wa_on.replace('{d}', fmtDate(d.value, L));
        t += TQ.wa_for.replace('{a}', qa.value); if (+qc.value > 0) t += TQ.wa_kids.replace('{c}', qc.value) + KR(qc);
        var hv = qh ? qh.value.trim() : ''; if (hv) { var pt = pickupTime(qsl, hv, 0); t += '. Hotel: ' + hv + (pt ? X(L, ' (recogida ', ' (pickup ') + pt.split(' · ')[0] + ')' : ''); }
        qwa.href = waLink(t + '.'); }
    }
    // 1-ene: al tocar "Mañana" en el móvil nada cambiaba a la vista (la barra seguía en "$75 por adulto · Ver fechas" y el botón con el total
    // quedaba tapado debajo). Con fecha puesta, la barra dice el total, el día y cuántos van, y el botón pasa a "Continuar".
    // Prueba: tools/check_barra_fecha_1ene.js. Medir 8-ene: bar_ready, bar_continue, book_step2 por sesión.
    var mb = $('.mbar'), mbB = mb && $('[data-open="bk-modal"]', mb), barOn = false;
    function bar() {
      var d = $('input[name=date]', q); if (!mbB || !d || !d.value) return;
      var n = (+qa.value || 0) + (+(qc && qc.value) || 0), x = d.value.split('-'), pw = { en: ['person', 'people'], es: ['persona', 'personas'], fr: ['personne', 'personnes'], pt: ['pessoa', 'pessoas'], de: ['Person', 'Personen'], it: ['persona', 'persone'], pl: ['osoba', n < 5 ? 'osoby' : 'osób'] }[L] || ['person', 'people'];
      var dt = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', { weekday: 'short', day: 'numeric', month: 'short' }).format(new Date(+x[0], +x[1] - 1, +x[2]));
      var fr = $('.mbar-from', mb), sp = $('.mbar-p span:not(.mbar-from)', mb); if (fr) fr.hidden = true;
      $('.mbar-p b', mb).textContent = qt.textContent; if (sp) sp.textContent = dt + ' · ' + n + ' ' + pw[n === 1 ? 0 : 1];
      mbB.textContent = { en: 'Continue', es: 'Continuar', fr: 'Continuer', pt: 'Continuar', de: 'Weiter', it: 'Continua', pl: 'Dalej' }[L] || 'Continue';
      mb.classList.add('on-date'); if (!barOn) { barOn = true; ev('bar_ready'); mbB.addEventListener('click', function () { ev('bar_continue'); }); }
    }
    var fresh = false, nxT; /* 28-dic: fecha o personas tocadas en la tarjeta y aún no pasadas al formulario */
    var qdp = picker($('.dp', q), L, function () { fresh = true; upd(); bar(); ev('date_selected'); });
    new MutationObserver(bar).observe(qt, { childList: true, characterData: true, subtree: true });
    // con 2 personas el total no cambia al elegir fecha y algunos navegadores no avisan si el texto es el mismo: también con cada toque
    ['click', 'change'].forEach(function (k) { q.addEventListener(k, function () { setTimeout(bar, 0); }); });
    if (qh) hotelFinder(qh, $('.hf-r', q), L, qsl, upd);
    $$('.sb', q).forEach(function (b) { b.addEventListener('click', function () { var inp = $('input', b.parentNode); inp.value = (+inp.value || 0) + (+b.dataset.step); clampQ(inp); fresh = true; upd(); ev('passengers_changed'); }); });
    [qa, qc].forEach(function (inp) { inp.addEventListener('change', function () { clampQ(inp); fresh = true; upd(); }); });
    upd();
    // hide the fixed bottom bar only while the card's own book button is on screen; on the first screen that button
    // sits just below the fold, so the bar stays up and a book button is always visible
    if ('IntersectionObserver' in window) new IntersectionObserver(function (en) { document.body.classList.toggle('qk-on', en[0].isIntersecting); }, { threshold: 0.15 }).observe(qwa || go || q);
    // pasa fecha, personas y hotel de la tarjeta al formulario; con fecha, sigue directo al paso 2
    function pass() {
      var f = document.getElementById(q.dataset.target); if (!f) return false;
      fresh = false;
      var fa = $('[name=adults]', f), fc = $('[name=children]', f);
      if (fa) fa.value = qa.value; if (fc) fc.value = qc.value;
      if (qdp.input.value) { var fdp = $('.dp', f), fin = $('input[name=date]', f);
        if (fin) fin.value = qdp.input.value;
        if (fdp) { $('.dp-v', fdp).textContent = $('.dp-v', q).textContent; fdp.classList.add('has'); var fb = $('.dp-btn', fdp); if (fb) fb.setAttribute('aria-invalid', 'false'); } }
      var fh = $('[name=hotel]', f); if (qh && fh && qh.value.trim()) { fh.value = qh.value.trim(); fh.dispatchEvent(new Event('input', { bubbles: true })); }
      if (fa) fa.dispatchEvent(new Event('change'));
      // date already chosen: skip straight to pickup + contact
      var nx = $('.bk-next', f); clearTimeout(nxT); if (qdp.input.value && nx) nxT = setTimeout(function () { nx.click(); }, 0);
      return true;
    }
    go.addEventListener('click', function () { if (pass()) ev('continue_clicked'); });
    // 28-dic: la hoja también se abre desde la barra de abajo y otros enlaces; antes salía sin la fecha ya elegida en la tarjeta y había
    // que elegirla dos veces. Prueba: tools/check_fecha_hoja_28dic.js. Medir 4-ene: evento sheet_kept.
    q.sheetPass = function () { var f = document.getElementById(q.dataset.target); if (fresh && f && modal && modal.contains(f) && pass()) ev('sheet_kept'); };
  });

  // hotel autocomplete: suggestions appear under the field while the customer types (same on iPhone and Android)
  // [name, area]. Uvero Alto and Cap Cana names must match ZONE85 (the $85 zone); the label is checked against ZONE85 when shown.
  var HOTELS = [["Tu Mirada Al Mar", "Cancún"], ["Moon Palace Nizuc", "Cancún"], ["Moon Palace Grand", "Cancún"], ["Residence By Marriot Cancun", "Cancún"], ["Nizuc Resorts & Spa", "Cancún"], ["The Westin Cancun", "Cancún"], ["Club Regina", "Cancún"], ["The Westin Regina", "Cancún"], ["Club Med", "Cancún"], ["Sun Palace", "Cancún"], ["Bellevue Beach Paradise", "Cancún"], ["Bel Air Collection Cancun", "Cancún"], ["Cancun Plaza", "Cancún"], ["Gr Caribe Cancun", "Cancún"], ["Royal Solaris Cancun", "Cancún"], ["Solymar", "Cancún"], ["Gr Solaris Cancun", "Cancún"], ["Crown Paradise Club", "Cancún"], ["Iberostar Cancun", "Cancún"], ["Seadust // Great Parnassus", "Cancún"], ["Royal Islander", "Cancún"], ["Now Emerald Cancun Resort Y Spa", "Cancún"], ["Ocean View Aparment", "Cancún"], ["Suites Brisas Pluma", "Cancún"], ["Oleo Cancun Playa", "Cancún"], ["Bsea Cancun Plaza", "Cancún"], ["Condominios Brisas", "Cancún"], ["Emporio Cancun", "Cancún"], ["Grand Oasis Cancun", "Cancún"], ["Fiesta Americana Condesa", "Cancún"], ["Paradisus Cancun", "Cancún"], ["Jw Marriott", "Cancún"], ["Hard Rock Cancun", "Cancún"], ["Secrets The Vine Cancun", "Cancún"], ["Sandos Cancun", "Cancún"], ["Golden Parnasus", "Cancún"], ["The Ritz Carlton// Kempinski Hotel Cancun", "Cancún"], ["Royal Sands", "Cancún"], ["Omni Cancun// Wyndham Grand", "Cancún"], ["Hilton Mar Caribe", "Cancún"], ["Casa Turquesa", "Cancún"], ["Villas Las Cupulas Pluma", "Cancún"], ["Occidental Tucancun Beach", "Cancún"], ["Marriott Cancun Resort", "Cancún"], ["Live Aqua", "Cancún"], ["Westin Laguna Mar", "Cancún"], ["Park Royal Cancun // Golden Cancun", "Cancún"], ["Beach Palace", "Cancún"], ["Nyx Cancun", "Cancún"], ["Hyatt Zilara Cancun", "Cancún"], ["Grand Park Royal Cancun Caribe", "Cancún"], ["Me Cancun By Melia", "Cancún"], ["Villas Marlin", "Cancún"], ["Canopy Cancun", "Cancún"], ["Wyndham Alltra // Sunscape Cancun", "Cancún"], ["Flamingo Cancun", "Cancún"], ["Le Blanc", "Cancún"], ["Bay View Grand Porto Fino", "Cancún"], ["Royal Sunset", "Cancún"], ["Ocean Dream", "Cancún"], ["Royalton Suites Cancun", "Cancún"], ["Sunset Royal", "Cancún"], ["Salvia Condominios", "Cancún"], ["Hyatt Ziva Cancun", "Cancún"], ["Aloft Cancun", "Cancún"], ["Fiesta Americana Coral Beach", "Cancún"], ["Riu Cancun", "Cancún"], ["Dreams Sands Cancun", "Cancún"], ["Senor Frogs Hostel // Mayan Monkey", "Cancún"], ["Riu Palace Las Americas", "Cancún"], ["Mayafair", "Cancún"], ["Krystal Cancun", "Cancún"], ["Royal Lagoon", "Cancún"], ["Carisa Y Palma", "Cancún"], ["Krystal Altitude Grand Punta Cancun", "Cancún"], ["Fiesta Americana Villas Cancun", "Cancún"], ["Presidente Intercontinental", "Cancún"], ["Riu Palace Peninsula", "Cancún"], ["Riu Caribe", "Cancún"], ["Melia Casa Maya", "Cancún"], ["Dos Playas", "Cancún"], ["Sunset Marina", "Cancún"], ["Beach Scape", "Cancún"], ["The Royal Cancun", "Cancún"], ["Selina Cancun Hotel Zone", "Cancún"], ["Oasis Grand Caribbean", "Cancún"], ["Oasis Palm Beach", "Cancún"], ["Grand Royal Lagoon", "Cancún"], ["Real Inn Cancun", "Cancún"], ["Oasis Grand Sens", "Cancún"], ["Occidental Costa Cancun", "Cancún"], ["Amare //soul Breathless Cancun", "Cancún"], ["Aquamarina Beach", "Cancún"], ["Ocean Spa", "Cancún"], ["Temptation Resort", "Cancún"], ["Suites Sina", "Cancún"], ["Laguna Suites", "Cancún"], ["Imperial Laguna", "Cancún"], ["Hotel Boutique Casa Maraf", "Cancún"], ["Green 16", "Cancún"], ["Ocean View Cancun //holiday Inn Arenas", "Cancún"], ["Cancun Bay Resorts", "Cancún"], ["Holiday Inn", "Cancún"], ["Imperial Las Perlas", "Cancún"], ["Calypso", "Cancún"], ["Sotavento", "Cancún"], ["Four Points By Sheraton", "Cancún"], ["Hampton Inn By Hilton", "Cancún"], ["Krystal Urban", "Cancún"], ["Ibis Cancun", "Cancún"], ["City Express Cancun", "Cancún"], ["Wyndham Garden Cancun (quinta Inn)", "Cancún"], ["Oasis Smart", "Cancún"], ["Oasis Urban", "Cancún"], ["Selina Centro", "Cancún"], ["Riu Palace Kukulkan", "Cancún"], ["Cyan Hotel And Spa", "Cancún"], ["Mondrian Residence Cancun //vivid Hyatt Grand Island", "Cancún"], ["Ava Resort Cancun", "Cancún"], ["Hotel Terra Caribe", "Cancún"], ["Grand City Hotel", "Cancún"], ["Hotel Xbalanque", "Cancún"], ["Hotel Adhara Cancun", "Cancún"], ["Secrets Mirabel Cancun Resort", "Cancún"], ["Majestic Mirage Costa Mujeres", "Costa Mujeres"], ["Centro Maya (starbucks)", "Playa del Carmen"], ["City Express Pdc", "Playa del Carmen"], ["City Express Suites Pdc", "Playa del Carmen"], ["Playacar Palace", "Playa del Carmen"], ["Plaza Antigua", "Playa del Carmen"], ["Wyndham Garden Pdc", "Playa del Carmen"], ["Av. 10 Con Juarez", "Playa del Carmen"], ["Av. 10 Con Calle 2", "Playa del Carmen"], ["Av. 10 Con Calle 4", "Playa del Carmen"], ["Av. 10 Con Calle 6", "Playa del Carmen"], ["Av. 10 Con Calle 8 (banorte)", "Playa del Carmen"], ["Av. 10 Con Calle 10", "Playa del Carmen"], ["Av. 10 Con Calle 12", "Playa del Carmen"], ["Coco Bongo", "Playa del Carmen"], ["Av. 10 Con Calle 14 Bis", "Playa del Carmen"], ["Av. 10 Con Calle 14 Norte", "Playa del Carmen"], ["Av. 10 Con Calle 16", "Playa del Carmen"], ["Av. 10 Con Calle 20", "Playa del Carmen"], ["Av. 10 Con Calle 22", "Playa del Carmen"], ["Av. 10 Con Calle 24", "Playa del Carmen"], ["Av. 10 Con Calle 26", "Playa del Carmen"], ["Av. 10 Con Calle 28", "Playa del Carmen"], ["Av. 10 Con Calle 30", "Playa del Carmen"], ["Av. 10 Con Calle 32", "Playa del Carmen"], ["Av. 10 Con Calle 34", "Playa del Carmen"], ["5ta Con 34 Bodeguita", "Playa del Carmen"], ["Av. 10 Con Calle 40", "Playa del Carmen"], ["Av. 10 Con Calle 42", "Playa del Carmen"], ["Av. 10 Con Av. Colosio", "Playa del Carmen"], ["Av. 10 Con Calle 44", "Playa del Carmen"], ["Av 10 Con Calle 46", "Playa del Carmen"], ["Av. 10 Con 48", "Playa del Carmen"], ["Av. 10 Con Calle 50", "Playa del Carmen"], ["Av. 10 Con Calle 52", "Playa del Carmen"], ["Av. 10 Con Calle 54", "Playa del Carmen"], ["Av. 10 Con Calle 56", "Playa del Carmen"], ["Av. 10 Con Calle 58", "Playa del Carmen"], ["Av. 10 Con Calle 60", "Playa del Carmen"], ["Av. 10 Con Calle 62", "Playa del Carmen"], ["Av. 10 Con Calle 66", "Playa del Carmen"], ["Av. 10 Con Calle 68", "Playa del Carmen"], ["Av. 10 Con Calle 70", "Playa del Carmen"], ["Av. 10 Con Calle 72", "Playa del Carmen"], ["Av. 10 Con Calle 74", "Playa del Carmen"], ["Av.10 Con Calle 76", "Playa del Carmen"], ["Av. 10 Con Calle 80", "Playa del Carmen"], ["Av. 10 Con Calle 82", "Playa del Carmen"], ["Av. 10 Con Calle 86", "Playa del Carmen"], ["Av. 10 Con Calle 88", "Playa del Carmen"], ["Av 10 Con Calle 90", "Playa del Carmen"], ["Av.10 Con 92", "Playa del Carmen"], ["Av. 10 Con Calle 96", "Playa del Carmen"], ["Av. 10 Con Calle 100", "Playa del Carmen"], ["Av. 10 Con Calle 102", "Playa del Carmen"], ["Av. 10 Con Calle 110", "Playa del Carmen"], ["Av. 10 Con Calle 112", "Playa del Carmen"], ["Av. 10 Con Ctm", "Playa del Carmen"], ["The Fives Downtown Hotel & Residences", "Playa del Carmen"], ["Hilton P.d.c / Vivid Playa Del Carmen", "Playa del Carmen"], ["Hotel Adventura Mexicana", "Playa del Carmen"], ["One Playa Del Carmen", "Playa del Carmen"], ["Porto Real // Wyndham Alltra Pdc", "Playa del Carmen"], ["Pueblito Escondido", "Playa del Carmen"], ["The Elements Condominios", "Playa del Carmen"], ["The Yucatan Resort Playa Del Carmen", "Playa del Carmen"], ["Viceroy", "Playa del Carmen"], ["Aldea Thai", "Playa del Carmen"], ["Fiesta Inn Playa", "Playa del Carmen"], ["Gran Coral Residencial", "Playa del Carmen"], ["Grand Coral Maya", "Playa del Carmen"], ["Holiday Inn Playa Del Carmen", "Playa del Carmen"], ["Hotel Hm", "Playa del Carmen"], ["Hyatt Vivid Pdc", "Playa del Carmen"], ["Magic Express", "Playa del Carmen"], ["Marea Azul Pluma", "Playa del Carmen"], ["Scotiabank Constituyentes", "Playa del Carmen"], ["The Reef 28", "Playa del Carmen"], ["Mahekal", "Playa del Carmen"], ["Fonda Argentina Pdc", "Playa del Carmen"], ["Reef Coco Beach / Reef Cocobay", "Playa del Carmen"], ["Riu Palace Costa Mujeres", "Playa Mujeres"], ["Riu Dunamar", "Playa Mujeres"], ["Majestic Elegance Playa Mujeres", "Playa Mujeres"], ["Planet Hollywood Beach Resort", "Playa Mujeres"], ["Palladium Costa G. P.", "Playa Mujeres"], ["Catalonia Costa Mujeres", "Playa Mujeres"], ["Palladium Costa Travel Club", "Playa Mujeres"], ["Palladium Costa Trs", "Playa Mujeres"], ["Excellence Playa Mujeres", "Playa Mujeres"], ["Villas Del Palmar", "Playa Mujeres"], ["Beloved/amada Playa Mujeres", "Playa Mujeres"], ["Finest Playa Mujeres", "Playa Mujeres"], ["Atelier Playa Mujeres", "Playa Mujeres"], ["All Ritmo (pto. Juarez)", "Playa Mujeres"], ["Secrets Playa Mujeres", "Playa Mujeres"], ["Dreams Playa Mujeres", "Playa Mujeres"], ["Dreams Vista //hyatt Vivid Cancun", "Playa Mujeres"], ["Riu Latino Costa", "Playa Mujeres"], ["Hotel Garza Blanca", "Playa Mujeres"], ["Sls Playa Mujeres", "Playa Mujeres"], ["Excellence Coral Playa Mujeres", "Playa Mujeres"], ["Riu Lupita", "Playacar"], ["Hacienda Vista Real// Eurostar", "Playacar"], ["Sandos Playacar", "Playacar"], ["Iberostar Tucan", "Playacar"], ["Iberostar Quetzal", "Playacar"], ["Riu Yucatan", "Playacar"], ["Riu Palace Mexico", "Playacar"], ["Riu Tequila", "Playacar"], ["Plaza Playacar", "Playacar"], ["Viva Wyndham Maya", "Playacar"], ["Riu Playacar", "Playacar"], ["Royal Hideaway", "Playacar"], ["Viva Azteca", "Playacar"], ["Allegro Playacar", "Playacar"], ["Riu Palace Riviera Maya", "Playacar"], ["Reef Playacar", "Playacar"], ["Grand Residence Riviera Cancun", "Puerto Morelos"], ["Dreams Jade//now Jade", "Puerto Morelos"], ["Marina El Cid", "Puerto Morelos"], ["Ventus At Marina El Cid", "Puerto Morelos"], ["Hacienda Morelos", "Puerto Morelos"], ["Hotel Gota Del Sal", "Puerto Morelos"], ["The Fives Oceanfront Pto. Morelos", "Puerto Morelos"], ["Desire Riviera Maya Pearl (pto Morelos)", "Puerto Morelos"], ["Dreams Sapphire// Now Sapphire", "Puerto Morelos"], ["Excellence Riviera", "Puerto Morelos"], ["Dreams Riviera", "Puerto Morelos"], ["Ocean Coral & Turquesa", "Puerto Morelos"], ["Haven Riviera Cancun", "Puerto Morelos"], ["Dreams Natura Resort And Spa", "Puerto Morelos"], ["Royalton Riviera", "Puerto Morelos"], ["Hilton Cancun (riv)", "Puerto Morelos"], ["Hotel Sensira", "Puerto Morelos"], ["Zoetry Paraiso De La Bonita", "Puerto Morelos"], ["Azul Sensatori (bahia Petempich)", "Puerto Morelos"], ["Desire Resorts (petempich)", "Puerto Morelos"], ["Breathless Riviera// Secrets Riviera", "Puerto Morelos"], ["Dreams Pto Morelos (antes Hyatt Ziva Riviera)", "Puerto Morelos"], ["Ammaris Beach Club", "Puerto Morelos"], ["The Beach Residence/mia Bahia Petempich", "Puerto Morelos"], ["Catalonia Royal Tulum", "Riviera Maya (Kantenah)"], ["Serenity Eco Luxury", "Riviera Maya (Kantenah)"], ["Barcelo Maya Beach", "Riviera Maya (Kantenah)"], ["Barcelo Maya Palace", "Riviera Maya (Kantenah)"], ["Barcelo Maya Tropical", "Riviera Maya (Kantenah)"], ["Barcelo Maya Colonial", "Riviera Maya (Kantenah)"], ["Barcelo Maya Caribe", "Riviera Maya (Kantenah)"], ["Barcelo Maya Riviera Adultos", "Riviera Maya (Kantenah)"], ["Subway Puerto Aventuras", "Riviera Maya (Kantenah)"], ["Dreams Puerto Aventuras", "Riviera Maya (Kantenah)"], ["Catalonia Riviera Maya", "Riviera Maya (Kantenah)"], ["Catalonia Yucatan", "Riviera Maya (Kantenah)"], ["Hard Rock (aventuras Palace)", "Riviera Maya (Kantenah)"], ["Hard Rock Riviera Maya Hacienda (rojo)", "Riviera Maya (Kantenah)"], ["Hard Rock Riviera Lobby Heaven (azul)", "Riviera Maya (Kantenah)"], ["Omni Pto. Aventuras", "Riviera Maya (Kantenah)"], ["Flamenco Xcaret // Occidental Xcaret", "Riviera Maya (Kantenah)"], ["Hotel Xcaret Arte", "Riviera Maya (Kantenah)"], ["Hotel Xcaret Mexico", "Riviera Maya (Kantenah)"], ["Bahia Principe Glorieta Del Caballito", "Riviera Maya (Kantenah)"], ["Bahia Principe Sian Kaan", "Riviera Maya"], ["Oasis Riviera Maya (tulum)", "Riviera Maya"], ["Secrets Akumal", "Riviera Maya"], ["Bahia Principe Akumal", "Riviera Maya"], ["Bahia Principe Coba", "Riviera Maya"], ["Bahia Principe Tulum", "Riviera Maya"], ["Akumal Bay Beach Resort", "Riviera Maya"], ["Sirenis", "Riviera Maya"], ["Sunscape Akumal", "Riviera Maya"], ["Oasis Tulum", "Riviera Maya"], ["Palladium Colonial", "Riviera Maya"], ["Unico Riviera Maya", "Riviera Maya"], ["Hotel Mvngata", "Puerto Aventuras"], ["Princess Yucatan", "Puerto Aventuras"], ["Paradisus Esmeralda", "Puerto Aventuras"], ["Royal Haciendas", "Puerto Aventuras"], ["Sandos Caracol Nature Resort", "Puerto Aventuras"], ["Princess Sunset", "Puerto Aventuras"], ["Princess Riviera", "Puerto Aventuras"], ["Princess Pluma", "Puerto Aventuras"], ["Paradisus La Perla", "Puerto Aventuras"], ["Ocean Riviera Paradise Pluma", "Puerto Aventuras"], ["Petite Laffite", "Puerto Aventuras"], ["Maya Coba Banyan Tree", "Puerto Aventuras"], ["Rosewood Mayacoba", "Puerto Aventuras"], ["Le Reve", "Puerto Aventuras"], ["Ocean Riviera Paradise", "Puerto Aventuras"], ["Fairmont Mayakoba", "Puerto Aventuras"], ["The Fives Beach (coca Cola)", "Puerto Aventuras"], ["Gran Velas", "Puerto Aventuras"], ["Secrets Capri// Hyatt Zilara Riviera Maya", "Puerto Aventuras"], ["Haciendas Tres Rios", "Puerto Aventuras"], ["Ocean Maya Royal H10", "Puerto Aventuras"], ["Blue Bay Grand Esmeralda", "Puerto Aventuras"], ["Secrets Capri Pluma", "Puerto Aventuras"], ["H10 Ocean Maya Royal Pluma", "Puerto Aventuras"], ["Blue Diamond", "Puerto Aventuras"], ["Mayakoba Andaz", "Puerto Aventuras"], ["Iberostar Paraiso Maya", "Puerto Aventuras"], ["Catalonia Playa Maroma", "Puerto Aventuras"], ["Iberostar Paraiso Del Mar", "Puerto Aventuras"], ["Secrets Maroma Beach", "Puerto Aventuras"], ["Iberostar Paraiso Lindo", "Puerto Aventuras"], ["Iberostar Paraiso Beach", "Puerto Aventuras"], ["Iberostar Paraiso Grand (joia)", "Puerto Aventuras"], ["Senses Riviera Maya By Artisan", "Puerto Aventuras"], ["Mayan Palace Lobby Central", "Puerto Aventuras"], ["Nickelodeon Hotel", "Puerto Aventuras"], ["Valentin Imperial", "Puerto Aventuras"], ["Generation Riviera", "Puerto Aventuras"], ["Secrets Moxche //corasol", "Puerto Aventuras"], ["Dreams Tulum", "Tulum"], ["Vr Club (pavo Real)", "Tulum"], ["Hotel Conrad Tulum", "Tulum"], ["Riu Ventura", "Cancún Hotel Zone"]];
  function hotelAC(inp) {
    var form = inp.form, L = lg(form && form.dataset.lang ? form.dataset.lang : document.documentElement.lang);
    var isl = !!form && PK_GROUP[form.dataset.slug] === 'isl', box = inp.parentNode, cur = -1, items = [];
    inp.setAttribute('autocomplete', 'off'); inp.setAttribute('autocorrect', 'off'); inp.setAttribute('spellcheck', 'false'); inp.removeAttribute('list');
    inp.setAttribute('role', 'combobox'); inp.setAttribute('aria-autocomplete', 'list'); inp.setAttribute('aria-expanded', 'false');
    var ul = document.createElement('ul'); ul.className = 'ac'; ul.id = (inp.id || ('ac' + Math.random().toString(36).slice(2))) + '-ac'; ul.setAttribute('role', 'listbox'); ul.hidden = true;
    inp.setAttribute('aria-controls', ul.id); box.classList.add('ac-w'); box.appendChild(ul);
    function close() { ul.hidden = true; cur = -1; inp.setAttribute('aria-expanded', 'false'); inp.removeAttribute('aria-activedescendant'); }
    function choose(h) { inp.value = h[0]; close(); ['input', 'change'].forEach(function (k) { inp.dispatchEvent(new Event(k, { bubbles: true })); }); ev('hotel_pick'); }
    function mark(i) { $$('li', ul).forEach(function (li, k) { li.setAttribute('aria-selected', k === i ? 'true' : 'false'); }); cur = i;
      if (i >= 0) { inp.setAttribute('aria-activedescendant', ul.id + '-' + i); ul.children[i].scrollIntoView({ block: 'nearest' }); } }
    function show() {
      var q = normH(inp.value).trim();
      if (q.length < 2) { close(); return; }
      var words = q.split(' ');
      items = HOTELS.concat(HOTELS_NT).filter(function (h) { var n = normH(h[0] + ' ' + h[1]); return words.every(function (w) { return n.indexOf(' ' + w) >= 0; }); }).slice(0, 7);
      if (!items.length || (items.length === 1 && normH(items[0][0]) === normH(inp.value))) { close(); return; }
      ul.innerHTML = '';
      items.forEach(function (h, i) {
        var li = document.createElement('li'), b = document.createElement('b'), s = document.createElement('span');
        li.id = ul.id + '-' + i; li.setAttribute('role', 'option'); li.setAttribute('aria-selected', 'false');
        b.textContent = h[0];
        s.textContent = h[1] + (isl && ZONE85.test(normH(h[0])) ? (X(L, ' · $85 por adulto, mín. 4 personas', ' · $85 per adult, min. 4 people')) : '');
        li.appendChild(b); li.appendChild(s);
        // pointerdown + preventDefault: the field keeps focus; the click below chooses (choosing here let the click land on "I don't know my hotel")
        li.addEventListener('pointerdown', function (e) { e.preventDefault(); });
        li.addEventListener('click', function (e) { e.preventDefault(); if (!ul.hidden) choose(h); });
        ul.appendChild(li);
      });
      var was = ul.hidden; ul.style.top = (inp.offsetTop + inp.offsetHeight) + 'px';
      ul.hidden = false; cur = -1; inp.setAttribute('aria-expanded', 'true');
      if (was) try { ul.scrollIntoView({ block: 'nearest' }); } catch (e) {}
    }
    inp.addEventListener('input', function (e) { if (e.isTrusted) show(); });
    inp.addEventListener('focus', show);
    inp.addEventListener('blur', function () { setTimeout(close, 150); });
    inp.addEventListener('keydown', function (e) {
      if (ul.hidden) return;
      if (e.key === 'ArrowDown') { e.preventDefault(); mark(Math.min(items.length - 1, cur + 1)); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); mark(Math.max(0, cur - 1)); }
      else if (e.key === 'Enter' && cur >= 0) { e.preventDefault(); choose(items[cur]); }
      else if (e.key === 'Escape') { e.stopPropagation(); close(); }
    });
  }
  $$('input[name=hotel], input[name=near]').forEach(hotelAC);
  $$('input[name=email]').forEach(function (i) { i.setAttribute('inputmode', 'email'); i.setAttribute('autocapitalize', 'off'); i.setAttribute('spellcheck', 'false'); });

  // booking in two steps (sidebar and phone sheet): 1) date + people → "Check availability"  2) availability confirmed, pickup + contact + pay
  function twoStep(fm) {
    var L = lg(fm.dataset.lang), T = S[L];
    var dIn = $('[name=date]', fm), payB = $('button.pay', fm);
    // Carlos 6-dic-2026: quien se va sin pagar y sin dejar número no vuelve. WhatsApp OPCIONAL en el paso 2, junto al correo,
    // con su permiso explícito (para la confirmación y sus dudas). No es obligatorio: Stripe sigue pidiendo el teléfono al pagar.
    (function () {
      var em0 = $('[name=email]', fm), box = em0 && em0.closest('.row2, .fld');
      if (!box || $('[name=whatsapp]', fm) || fm.dataset.mode !== 'pay') return;
      var W = { en: ['WhatsApp (optional): we can message you there with your confirmation and answers', '+1 555 123 4567'],
        es: ['WhatsApp (opcional): te escribimos ahí la confirmación y respondemos tus dudas', '+1 555 123 4567'],
        fr: ['WhatsApp (facultatif) : nous pouvons vous y envoyer la confirmation et répondre à vos questions', '+33 6 12 34 56 78'],
        pt: ['WhatsApp (opcional): podemos te mandar a confirmação e tirar suas dúvidas por lá', '+55 11 91234 5678'],
        de: ['WhatsApp (optional): Dort schicken wir Ihnen die Bestätigung und beantworten Fragen', '+49 151 23456789'],
        it: ['WhatsApp (facoltativo): ti scriviamo lì la conferma e rispondiamo ai tuoi dubbi', '+39 312 345 6789'],
        pl: ['WhatsApp (opcjonalnie): wyślemy tam potwierdzenie i odpowiemy na pytania', '+48 512 345 678'] }[lg(fm.dataset.lang)];
      var d = document.createElement('div'); d.className = 'fld wa-opt';
      var id = 'wa-' + Math.random().toString(36).slice(2, 8);
      d.innerHTML = '<label for="' + id + '"></label><input id="' + id + '" name="whatsapp" type="tel" maxlength="22" autocomplete="tel" inputmode="tel">';
      $('label', d).textContent = W[0]; $('input', d).placeholder = W[1];
      box.parentNode.insertBefore(d, box.nextSibling);
    })();
    var s1 = [$('.fld.dp', fm), $('.row2', fm), $('.bk-veh', fm)].filter(Boolean);
    var s2 = [$('.pk-shift', fm), $('.pk-sel', fm), $('[name=name]', fm) && $('[name=name]', fm).closest('.fld'), $('[name=whatsapp]', fm) && $('[name=whatsapp]', fm).closest('.row2, .fld'), $('[name=email]', fm) && $('[name=email]', fm).closest('.row2, .fld'), $('.hint', fm), payB].filter(Boolean);
    if (!(dIn && payB && s1.length >= 2 && s2.length >= 4)) return;
    // paso 2 (Clarity 23–26 nov): el primer campo era un cuadro vacío con solo "Correo"; la mayoría se iba sin escribirlo.
    // Decimos para qué es (el ticket) y mostramos el formato. Solo cambia el texto del campo.
    (function () {
      var em = $('[name=email]', fm), lb = em && em.id ? $('label[for="' + em.id + '"]', fm) : null; if (!em) return;
      var EM = { en: ['Email (your ticket goes here)', 'you@email.com'], es: ['Correo (ahí te llega tu ticket)', 'tu@correo.com'],
        fr: ['E-mail (pour recevoir votre billet)', 'vous@email.com'], pt: ['E-mail (seu ticket chega aqui)', 'voce@email.com'],
        de: ['E-Mail (hierhin kommt Ihr Ticket)', 'sie@email.de'], it: ['Email (qui ti arriva il biglietto)', 'tu@email.it'],
        pl: ['E-mail (tu wyślemy bilet)', 'ty@email.com'] }[lg(L)] || ['Email (your ticket goes here)', 'you@email.com'];
      if (lb) lb.textContent = EM[0]; if (!em.placeholder) em.placeholder = EM[1];
      em.setAttribute('inputmode', 'email'); em.setAttribute('autocapitalize', 'off'); em.setAttribute('spellcheck', 'false');
    })();
    // paso 2 (Clarity 23-nov): quien llega al pago abre las preguntas de cancelación, lluvia y pago seguro y se va sin volver.
    // Cancelación y pago seguro ya están bajo el botón (.bk-notes / .bk-trust); faltaba la lluvia. Mismo texto que las FAQ.
    var WX = { en: 'Bad weather? If we cancel, you pick a new date or a full refund.', es: '¿Mal tiempo? Si cancelamos, eliges otra fecha o el reembolso completo.',
      fr: 'Mauvais temps ? Si nous annulons, vous choisissez une autre date ou le remboursement intégral.', pt: 'Mau tempo? Se cancelarmos, você escolhe outra data ou o reembolso total.',
      de: 'Schlechtes Wetter? Sagen wir ab, wählen Sie ein neues Datum oder die volle Erstattung.', it: 'Maltempo? Se annulliamo, scegli una nuova data o il rimborso completo.',
      pl: 'Zła pogoda? Jeśli odwołamy, wybierasz nowy termin albo pełny zwrot.' }[lg(L)];
    if (!fm.querySelector('[data-wx]')) {
      var notes = $('.bk-notes', fm), wli = document.createElement('li'); wli.setAttribute('data-wx', ''); wli.textContent = WX;
      if (notes) notes.appendChild(wli);
      else { var wul = document.createElement('ul'); wul.className = 'bk-notes'; wul.appendChild(wli); var tb = $('.bk-trust', fm) || payB; tb.parentNode.insertBefore(wul, tb.nextSibling); }
    }
    // Clarity 18–25 nov: 11 de 14 que eligieron hotel no escribieron el nombre y se fueron a leer cancelación, lluvia y pago.
    // Esas garantías estaban DEBAJO del botón (fuera de pantalla en el celular). Una línea justo encima del botón (Carlos sí, 25-nov).
    var AS = { en: '✓ Free cancellation up to 24 h before, full refund. If the port closes for weather, pick another date or get your money back. Card payment via Stripe; no cash.',
      es: '✓ Cancelas gratis hasta 24 h antes y te devolvemos todo. Si el puerto cierra por lluvia, eliges otra fecha o el reembolso. Pagas con tarjeta en Stripe; nada en efectivo.',
      fr: '✓ Annulation gratuite jusqu’à 24 h avant, remboursement intégral. Si le port ferme à cause de la météo, choisissez une autre date ou le remboursement. Paiement par carte via Stripe ; pas d’espèces.',
      pt: '✓ Cancelamento grátis até 24 h antes, reembolso total. Se o porto fechar pelo tempo, você escolhe outra data ou o reembolso. Pagamento com cartão pela Stripe; nada em dinheiro.',
      de: '✓ Kostenlose Stornierung bis 24 h vorher, volle Erstattung. Schließt der Hafen wegen des Wetters, wählen Sie ein neues Datum oder Ihr Geld zurück. Kartenzahlung über Stripe; kein Bargeld.',
      it: '✓ Cancellazione gratuita fino a 24 h prima, rimborso completo. Se il porto chiude per il maltempo, scegli un’altra data o il rimborso. Pagamento con carta tramite Stripe; niente contanti.',
      pl: '✓ Bezpłatne anulowanie do 24 h przed, pełny zwrot. Jeśli port zamkną z powodu pogody, wybierasz inny termin albo zwrot pieniędzy. Płatność kartą przez Stripe; bez gotówki.' }[lg(L)];
    if (AS && !fm.querySelector('.bk-assure')) {
      var asP = document.createElement('p'); asP.className = 'bk-assure'; asP.textContent = AS;
      payB.parentNode.insertBefore(asP, payB); s2.splice(s2.indexOf(payB), 0, asP);
    }
    if (fm.hasAttribute('data-one')) { fm.classList.add('st2'); kbFit(fm, payB); return; } // todo a la vista (landing "mañana")
    // paso 2: el hotel va primero y el correo después (orden del HTML). El 25-nov se puso el correo arriba para recuperar más reservas, pero en
    // 17–23 dic se fueron 47 de 57 en Punta Cana sin tocar nada, y los 2 pagos web de la semana traían el hotel puesto y veían su hora de recogida.
    // Prueba: tools/check_paso2_hotel_23dic.js. Medir 31-dic: hotel_pick/book_step2 (base 18 %) y book_submit/book_step2 (base 10 %).
    var nxt = document.createElement('button'); nxt.type = 'button'; nxt.className = 'btn btn-sea btn-block btn-lg bk-next';
    var sum = document.createElement('div'); sum.className = 'bk-sum ok'; sum.hidden = true;
    var sumT = document.createElement('b'), sumS = document.createElement('span'), sumE = document.createElement('button');
    sumT.className = 'bk-ok'; sumE.type = 'button'; sumE.className = 'bk-edit'; sumE.textContent = T.change;
    sum.appendChild(sumT); sum.appendChild(sumS); sum.appendChild(sumE);
    // Port de PC #255 (Clarity PC 7-dic: quien paga lo hace por WhatsApp con mensaje prellenado; quien duda en el paso 2 se iba
    // sin escribir porque el atajo quedaba debajo del botón fijo). Atajo arriba con fecha, personas y hotel; el pago web sigue primero.
    // Medir 15-dic: wa_step2 y chats nuevos "Quiero reservar … para el …" vs book_step2.
    (function () {
      if (fm.dataset.mode !== 'pay' || !WA) return;
      var W2 = { es: '¿Dudas? Reserva por WhatsApp: te mandamos el link de pago con estos datos', en: 'Questions? Book on WhatsApp: we’ll send your payment link with these details',
        fr: 'Une question ? Réservez sur WhatsApp : on vous envoie le lien de paiement avec ces infos', pt: 'Dúvidas? Reserve pelo WhatsApp: mandamos o link de pagamento com estes dados',
        de: 'Fragen? Per WhatsApp buchen: wir senden Ihnen den Zahlungslink mit diesen Angaben', it: 'Dubbi? Prenota su WhatsApp: ti mandiamo il link di pagamento con questi dati',
        pl: 'Pytania? Zarezerwuj na WhatsAppie: wyślemy link do płatności z tymi danymi' }[lg(L)];
      var w2 = document.createElement('a'); w2.className = 'bk-wa2'; w2.target = '_blank'; w2.rel = 'noopener'; w2.textContent = W2; w2.href = waLink('');
      var w2t = function () {
        var a = $('[name=adults]', fm), c = $('[name=children]', fm), h = $('[name=hotel]', fm), nr = $('[name=near]', fm);
        var t = T.wa_msg.replace('{tour}', fm.dataset.tourL || fm.dataset.tour || '');
        if (dIn.value) t += T.wa_on.replace('{d}', fmtDate(dIn.value, L));
        if (a) t += T.wa_for.replace('{a}', a.value);
        if (c && +c.value > 0) t += T.wa_kids.replace('{c}', c.value) + KR(c);
        var hv = (h && !h.disabled && h.value.trim()) || (nr && nr.value.trim()) || '';
        if (hv) t += '. Hotel: ' + hv;
        return t + '.';
      };
      var upd = function () { w2.href = waLink(w2t()); };
      w2.addEventListener('pointerdown', upd); w2.addEventListener('focus', upd);
      w2.addEventListener('click', function () { upd(); ev('wa_step2'); });
      sum.appendChild(w2);
      // 10-dic (Clarity 3–9 dic): 19 sesiones en el paso 2 → 3 a Stripe → 1 pago web; el enlace de arriba: 0 toques. Quien toca un
      // botón de WhatsApp sí compra (7 sesiones → 3 pagos: PC). Botón WhatsApp visible al lado de "Pagar" (barra fija
      // del móvil), con la reserva ya escrita. El pago web sigue siendo el botón grande. Medir 17-dic: wa_step2b, chats "Quiero reservar…" y pagos.
      var WB = { es: ['WhatsApp', 'Preguntar por WhatsApp con esta reserva ya escrita'], en: ['WhatsApp', 'Ask on WhatsApp with this booking already written'],
        fr: ['WhatsApp', 'Demander sur WhatsApp avec cette réservation déjà écrite'], pt: ['WhatsApp', 'Perguntar no WhatsApp com esta reserva já escrita'],
        de: ['WhatsApp', 'Auf WhatsApp fragen, Buchung schon ausgefüllt'], it: ['WhatsApp', 'Chiedi su WhatsApp con questa prenotazione già scritta'],
        pl: ['WhatsApp', 'Zapytaj na WhatsAppie z gotową rezerwacją'] }[lg(L)] || ['WhatsApp', 'Ask on WhatsApp'];
      var wb = document.createElement('a'); wb.className = 'bk-wa3'; wb.target = '_blank'; wb.rel = 'noopener'; wb.href = waLink(''); wb.hidden = true;
      wb.setAttribute('aria-label', WB[1]); wb.title = WB[1];
      wb.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg><span></span>';
      wb.lastChild.textContent = WB[0];
      var updB = function () { wb.href = waLink(w2t()); };
      wb.addEventListener('pointerdown', updB); wb.addEventListener('focus', updB);
      wb.addEventListener('click', function () { updB(); ev('wa_step2b'); try { if (typeof waLog === 'function') waLog(fm, 'paso 2 (boton)'); } catch (e) {} });
      fm._wb = wb;
    })();
    var note = document.createElement('p'); note.className = 'bk-step'; note.textContent = T.step1;
    var anc = s1[0].parentNode.classList.contains('row2') ? s1[0].parentNode : s1[0];
    anc.parentNode.insertBefore(note, anc);
    anc.parentNode.insertBefore(sum, anc);
    payB.parentNode.insertBefore(nxt, payB);
    var amount = function () { var m = (payB.textContent || '').match(/\$[\d,.]+/); return m ? m[0] : ''; };
    // total explained under the button, so "$150" never reads as the price per person
    var brk = document.createElement('p'); brk.className = 'bk-brk'; nxt.parentNode.insertBefore(brk, nxt.nextSibling);
    if (fm._wb) { var prow = document.createElement('div'); prow.className = 'pay-row'; payB.parentNode.insertBefore(prow, payB); prow.appendChild(fm._wb); prow.appendChild(payB); }
    var label = function () {
      nxt.textContent = T.avail;
      var t = amount(), a = $('[name=adults]', fm), c = $('[name=children]', fm);
      if (!t || !a) { brk.textContent = ''; return; }
      if ($('.bk-veh', fm)) { brk.textContent = T.brk_veh.replace('{t}', t); return; }
      var na = +a.value || 1, nc = c ? (+c.value || 0) : 0;
      var p = na + (na === 1 ? T.adult : T.adults) + (nc > 0 ? ' + ' + nc + (nc === 1 ? T.child : T.children) : ' × $' + (fm.dataset.adult || '75'));
      brk.textContent = T.brk.replace('{p}', p).replace('{t}', t);
    };
    var showStep = function (step) {
      s1.forEach(function (el) { el.hidden = step === 2; });
      s2.forEach(function (el) { el.hidden = step === 1; });
      nxt.hidden = step === 2; brk.hidden = step === 2; sum.hidden = step === 1;
      if (fm._wb) fm._wb.hidden = step === 1;
      fm.classList.toggle('st2', step === 2);
      if (fm._syncSun) fm._syncSun();
      note.textContent = step === 1 ? T.step1 : T.step2;
      // 24-dic: en el teléfono la línea de zonas (3 renglones en francés) empujaba adultos y niños debajo del botón fijo: en el paso 1 va
      // después de los contadores y en el paso 2 vuelve arriba. Prueba: tools/check_compartir_24dic.js
      var zl = $('.bk-zone', fm), r2 = $('.row2', fm), tp = $('.bk-top', fm);
      if (zl && r2 && tp && fm.closest && fm.closest('.modal')) { if (step === 1) r2.parentNode.insertBefore(zl, r2.nextSibling); else { var pr = $('.bk-price', tp); tp.insertBefore(zl, pr ? pr.nextSibling : tp.firstChild); } }
      if (step === 1) label();
    };
    // 31-dic (24–31 dic en Punta Cana: 40 de 46 se fueron del paso 2 sin escribir el correo; el botón de pagar ya se ve): si el hotel ya viene puesto y
    // lo reconocemos, se resume en una línea con su hora y "Cambiar", y el correo queda como único dato por llenar. El enlace de WhatsApp de arriba se
    // esconde solo en ese caso (sigue el botón junto a pagar). Prueba: tools/check_hotel_resumido_31dic.js. Medir 7-ene: book_submit/book_step2 (base 13 %, meta 20 %).
    var hotelSum = function () {
      var box = $('.pk-sel', fm), h = $('[name=hotel]', fm); fm.classList.remove('hsum'); if (!box || !h || !fm._hotelOk || !fm._hotelOk()) return;
      var row = $('.pk-hs', box);
      if (!row) {
        row = document.createElement('p'); row.className = 'pk-hs'; var hb = document.createElement('b'), hc = document.createElement('button'); hc.type = 'button'; hc.className = 'bk-edit'; hc.textContent = T.change;
        hc.addEventListener('click', function () { fm.classList.remove('hsum'); ev('hsum_change'); try { h.focus(); h.select(); } catch (e) {} });
        row.appendChild(hb); row.appendChild(hc); box.insertBefore(row, box.firstChild);
      }
      row.firstChild.textContent = '\ud83c\udfe8 ' + h.value.trim(); fm.classList.add('hsum'); ev('hsum_show');
    };
    nxt.addEventListener('click', function () {
      var msgE = $('.msg', fm);
      if (!(dIn.value && dIn.value >= tomorrow() && !isClosed(dIn.value))) {
        var b = $('.dp-btn', fm); if (b) { b.setAttribute('aria-invalid', 'true'); setTimeout(function () { b.click(); }, 0); }
        if (msgE) { msgE.textContent = T.pick_date; msgE.hidden = false; }
        return;
      }
      var vb2 = fm._vehBad && fm._vehBad(); if (vb2) { if (msgE) { msgE.textContent = vb2; msgE.hidden = false; } return; }
      if (msgE) msgE.hidden = true;
      var dv = $('.dp-v', fm), a = $('[name=adults]', fm), c = $('[name=children]', fm);
      var ppl = $('.bk-veh', fm) ? a.value + ({ es: [' persona', ' personas'], fr: [' personne', ' personnes'], pt: [' pessoa', ' pessoas'], de: [' Person', ' Personen'], it: [' persona', ' persone'], pl: [' osoba', ' os.'] }[lg(L)] || [' person', ' people'])[a.value === '1' ? 0 : 1] : a.value + (a.value === '1' ? T.adult : T.adults) + (c && +c.value > 0 ? ', ' + c.value + T.kids : '') + ($('[name=infants]', fm) && +$('[name=infants]', fm).value > 0 ? ', ' + bbWord(L, $('[name=infants]', fm).value) : '');
      sumT.textContent = T.avail_ok.replace('{d}', dv ? dv.textContent : dIn.value);
      sumS.textContent = ppl + ' · ' + amount();
      var hh = $('[name=hotel]', fm); // la hora sale sola al elegir hotel: se dice aquí, donde miran al llegar
      if (hh && !hh.value.trim() && PK_GROUP[fm.dataset.slug] && !(fm._sunset && fm._sunset())) { var sh = document.createElement('small'); sh.className = 'bk-hh'; sh.style.cssText = 'display:block;margin-top:4px;font-weight:600'; sh.textContent = X(L, 'Escribe tu hotel y ves tu hora de recogida.', 'Type your hotel to see your pickup time.'); sh.addEventListener('click', function () { ev('hh_tap'); try { hh.focus(); } catch (e) {} }); /* 25-dic: Clarity ing8q9 tocó este aviso y no pasaba nada */ sumS.appendChild(sh); }
      showStep(2); ev('book_step2');
      hotelSum();
      saveRs(fm, { d: dIn.value, a: a ? a.value : '2', c: c ? c.value : '0', i: $('[name=infants]', fm) ? $('[name=infants]', fm).value : '0', amt: amount(), ppl: ppl });
      // en el celular no abrimos el teclado solo: tapaba "Aún no sé mi hotel", el correo y el botón de pago (Clarity 16-nov, kvryb7)
      var h = $('[name=hotel]', fm), touch = window.matchMedia && window.matchMedia('(pointer: coarse)').matches;
      if (h && !h.closest('[hidden]')) { if (touch) { try { sum.scrollIntoView({ block: 'start' }); } catch (e) {} } else { var em2 = $('[name=email]', fm); ((em2 && h.value.trim() && !em2.value.trim() && !em2.closest('[hidden]')) ? em2 : h).focus({ preventScroll: true }); } }
      // 25-dic: en computadora la columna de reserva mide la pantalla y el paso 2 ~1.600 px: subimos la página hasta que la columna quede entera a la
      // vista y la dejamos en "Paso 2", para que hotel, correo y el botón de pagar (pegado abajo) se vean sin bajar. Prueba: tools/check_pagar_visible_pc_25dic.js
      try { var asd = fm.closest ? fm.closest('.tb-side') : null; if (asd && !touch) { var dy = asd.getBoundingClientRect().top - 16; if (dy > 0) window.scrollBy(0, dy); asd.scrollTop += note.getBoundingClientRect().top - asd.getBoundingClientRect().top - 14; } } catch (e) {}
    });
    sumE.addEventListener('click', function () { showStep(1); });
    // 8-dic: retomar la reserva guardada (fecha + personas) y dejarla en el paso 2
    fm._resume = function (o) {
      if (!fm._dp || !o || !o.d) return false;
      showStep(1); fm._dp.pick(o.d); if (dIn.value !== o.d) return false;
      [['adults', o.a], ['children', o.c], ['infants', o.i]].forEach(function (x) { var i = $('[name=' + x[0] + ']', fm); if (i && x[1] != null) { i.value = x[1]; try { i.dispatchEvent(new Event('change')); } catch (e) {} } });
      ['hotel', 'email'].forEach(function (k) { var i = $('[name=' + k + ']', fm); if (i && !i.value && o[k]) { i.value = o[k]; try { i.dispatchEvent(new Event('change')); } catch (e) {} } });
      label(); nxt.click(); return true;
    };
    ['hotel', 'email'].forEach(function (k) { var i = $('[name=' + k + ']', fm); if (i) i.addEventListener('change', function () { var v = i.value.trim(); if (v && (k !== 'email' || /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(v))) saveRs(fm, null, k, v.slice(0, 80)); }); });
    kbFit(fm, payB);
    $$('.sb, input', fm).forEach(function (el) { el.addEventListener('click', function () { setTimeout(label, 0); }); el.addEventListener('change', function () { setTimeout(label, 0); }); });
    new MutationObserver(label).observe(payB, { childList: true, characterData: true, subtree: true });
    showStep(1);
  }
  // celular: al escribir hotel o correo el teclado tapa el botón de pago. Correo: subimos lo justo para ver campo + botón;
  // teclado muestra "Siguiente" en hotel y "Ir" en correo (Enter en correo = pagar). Carlos 17-nov.
  function kbFit(fm, payB) {
    (function () {
      var em = $('[name=email]', fm), ht = $('[name=hotel]', fm), nr = $('[name=near]', fm), vv = window.visualViewport;
      if (ht) ht.setAttribute('enterkeyhint', 'next'); if (nr) nr.setAttribute('enterkeyhint', 'next');
      if (!em || !payB) return; em.setAttribute('enterkeyhint', 'go');
      var sp = function (el) { for (var n = el.parentElement; n && n !== document.body; n = n.parentElement) { var o = getComputedStyle(n).overflowY; if ((o === 'auto' || o === 'scroll') && n.scrollHeight > n.clientHeight) return n; } return null; };
      var fit = function () {
        if (document.activeElement !== em) return;
        var top = vv ? vv.offsetTop : 0, bot = top + (vv ? vv.height : window.innerHeight) - 10;
        var d = payB.getBoundingClientRect().bottom - bot; if (d <= 0) return;
        d = Math.min(d, em.getBoundingClientRect().top - top - 30); if (d <= 0) return;
        var c = sp(em); if (c) c.scrollTop += d; else window.scrollBy(0, d);
      };
      em.addEventListener('focus', function () { [250, 600].forEach(function (t) { setTimeout(fit, t); }); });
      if (vv) vv.addEventListener('resize', fit); else window.addEventListener('resize', fit);
      [ht, nr].forEach(function (i) { if (i) i.addEventListener('keydown', function (e) { if (e.key === 'Enter' && !e.defaultPrevented) { e.preventDefault(); em.focus(); } }); });
    })();
  }
  // 8-dic (0 ventas; Clarity hoy: 3 de 3 visitas de Saona con intención eligieron fecha y personas, vieron "Disponible"
  // en el paso 2 y se fueron; wspqbx volvió 3 veces en 2 días y empezó de cero cada vez). Guardamos en el teléfono
  // (localStorage, nada se envía) tour + fecha + personas al llegar al paso 2, y quien vuelve ve "Retoma tu reserva"
  // con un toque que lo deja en el paso 2. Medir 15-dic: rs_shown, rs_click, rs_restored, book_submit tras rs_click.
  var RSK = 'epc_resume';
  function getRs() { try { var o = JSON.parse(localStorage.getItem(RSK) || 'null'); return o && o.d ? o : null; } catch (e) { return null; } }
  function dropRs() { try { localStorage.setItem(RSK, 'null'); } catch (e) {} }
  function saveRs(fm, o, k, v) {
    try {
      var cur = getRs() || {};
      if (o) { cur = { p: location.pathname, slug: fm.dataset.slug || '', tour: fm.dataset.tourL || fm.dataset.tour || '', t: Date.now(), hotel: cur.p === location.pathname ? cur.hotel : '', email: cur.email || '' }; for (var x in o) cur[x] = o[x]; }
      else if (cur.p === location.pathname || (cur.slug && cur.slug === fm.dataset.slug)) { cur[k] = v; } else return;
      localStorage.setItem(RSK, JSON.stringify(cur));
    } catch (e) {}
  }
  $$('form.bk[data-mode="pay"]').forEach(twoStep);
  // 1-ene: quien paga por la web y compra otro tour lo hace en minutos (delfines 11:02, snorkel 11:06; Saona y Santo Domingo en 3 min), pero los enlaces
  // de esta página abrían el tour vacío. Ahora UNA propuesta: el día siguiente al tour pagado, con total, hotel, personas y correo ya puestos (abre en
  // el paso 2). Con niños no se pone total: cada tour tiene sus edades y las eligen ellos. No cambia precios ni el cobro. La venta queda marcada en la
  // fuente como "2tour-gracias". Prueba: tools/check_segundo_tour_gracias_1ene.js. Medir 8-ene: st_shown, st_click y ventas con "2tour-gracias".
  (function () {
    if (window.EIM_CFG || !/thanks\.html$/.test(location.pathname)) return; // Cancún (EIM_CFG) vende un solo tour
    var main = $('main .wrap'), K = 'epc_2t', o = getRs(), sv = null;
    try { sv = JSON.parse(localStorage.getItem(K) || 'null'); } catch (e) {}
    if (sv && !(Date.now() - sv.t < 7 * 864e5)) sv = null;
    if (o && o.slug && Date.now() - o.t < 864e5) {
      o = { d: o.d, a: +o.a || 0, k: (+o.c || 0) + (+o.i || 0), hotel: o.hotel || '', email: o.email || '', t: Date.now(), done: (sv ? sv.done : []).concat(o.slug) };
      if (sv && sv.d > o.d) o.d = sv.d;
      if (!o.hotel) { try { o.hotel = sessionStorage.getItem('epc_hotel') || ''; } catch (e) {} }
      try { localStorage.setItem(K, JSON.stringify(o)); } catch (e) {}
    } else o = sv;
    if (!main || !o || !/^\d{4}-\d{2}-\d{2}$/.test(o.d) || o.a < 1 || o.a + o.k > 9) return;
    if (/bayahibe|romana|dominicus|casa de campo|cadaqu|estancia|crucero|cruise/i.test(o.hotel)) return; // otra zona: la recogida no es la misma
    var L = lg(document.documentElement.lang), sl = ['snorkeling-punta-cana'].concat(o.k ? [] : ['party-boat']).filter(function (x) { return o.done.indexOf(x) < 0; })[0]; if (!sl) return;
    var pt = o.d.split('-'), d = new Date(+pt[0], +pt[1] - 1, +pt[2] + 1), f0 = firstDay(sl); if (d < f0) d = f0; d = nextSale(sl, d);
    var iso2 = d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2), far = farHot(sl, o.hotel), pa = (far ? 75 : 65) * (typeof OF === 'number' && ofSlug(sl) ? OF : 1), tot = money(pa * o.a);
    var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', dt = new Intl.DateTimeFormat(loc, { weekday: 'long', day: 'numeric', month: 'long' }).format(d), ht = o.hotel.slice(0, 60);
    var T = {
      en: ['Snorkeling on {d}?', 'Hip hop party boat on {d}?', '3 hours by catamaran: reef with gear included, natural pool and open bar.', 'Catamaran with open bar, music and a swim. Adults 18+.', '{t} in total for {n}', '1 adult|{n} adults', 'pickup at {h}', 'hotel pickup included', 'Free cancellation up to 24 hours before.', 'Book it · {t}', 'Kids aged 2 to 11 pay half.', 'See days and total', 'Another day'],
      es: ['¿Snorkel el {d}?', '¿Party boat hip hop el {d}?', '3 horas en catamarán: arrecife con equipo incluido, piscina natural y open bar.', 'Catamarán con open bar, música y baño. Mayores de 18.', '{t} en total para {n}', '1 adulto|{n} adultos', 'recogida en {h}', 'recogida en el hotel incluida', 'Cancelación gratis hasta 24 horas antes.', 'Reservarlo · {t}', 'Los niños de 2 a 11 años pagan la mitad.', 'Ver días y total', 'Otro día'],
      fr: ['Snorkeling le {d} ?', 'Party boat hip hop le {d} ?', '3 heures en catamaran : récif avec équipement inclus, piscine naturelle et open bar.', 'Catamaran avec open bar, musique et baignade. Réservé aux plus de 18 ans.', '{t} au total pour {n}', '1 adulte|{n} adultes', 'prise en charge : {h}', 'prise en charge à l’hôtel incluse', 'Annulation gratuite jusqu’à 24 heures avant.', 'Réserver · {t}', 'Les enfants de 2 à 11 ans paient moitié prix.', 'Voir les dates et le total', 'Un autre jour'],
      pt: ['Snorkel: {d}?', 'Party boat hip hop: {d}?', '3 horas de catamarã: recife com equipamento incluído, piscina natural e open bar.', 'Catamarã com open bar, música e banho de mar. Maiores de 18 anos.', '{t} no total para {n}', '1 adulto|{n} adultos', 'busca em {h}', 'busca no hotel incluída', 'Cancelamento grátis até 24 horas antes.', 'Reservar · {t}', 'Crianças de 2 a 11 anos pagam metade.', 'Ver dias e total', 'Outro dia'],
      de: ['Schnorcheln am {d}?', 'Hip-Hop-Partyboot am {d}?', '3 Stunden mit dem Katamaran: Riff mit Ausrüstung inklusive, Naturpool und Open Bar.', 'Katamaran mit Open Bar, Musik und Badestopp. Ab 18 Jahren.', '{t} insgesamt für {n}', '1 Erwachsenen|{n} Erwachsene', 'Abholung: {h}', 'Abholung am Hotel inklusive', 'Kostenlose Stornierung bis 24 Stunden vorher.', 'Buchen · {t}', 'Kinder von 2 bis 11 Jahren zahlen die Hälfte.', 'Tage und Gesamtpreis ansehen', 'Anderer Tag'],
      it: ['Snorkeling {d}?', 'Party boat hip hop {d}?', '3 ore in catamarano: barriera con attrezzatura inclusa, piscina naturale e open bar.', 'Catamarano con open bar, musica e bagno. Solo maggiorenni.', '{t} in totale per {n}', '1 adulto|{n} adulti', 'partenza da {h}', 'trasporto dall’hotel incluso', 'Cancellazione gratuita fino a 24 ore prima.', 'Prenota · {t}', 'I bambini da 2 a 11 anni pagano la metà.', 'Vedi giorni e totale', 'Un altro giorno'],
      pl: ['Snorkeling: {d}?', 'Party boat hip hop: {d}?', '3 godziny katamaranem: rafa ze sprzętem w cenie, naturalny basen i open bar.', 'Katamaran z open barem, muzyką i kąpielą. Od 18 lat.', '{t} łącznie za {n}', '1 osobę dorosłą|{n} dorosłych', 'odbiór: {h}', 'odbiór z hotelu w cenie', 'Bezpłatne odwołanie do 24 godzin przed wycieczką.', 'Rezerwuj · {t}', 'Dzieci od 2 do 11 lat płacą połowę.', 'Zobacz dni i cenę', 'Inny dzień']
    }[L]; if (!T) return;
    var pb = sl === 'party-boat', dir = location.pathname.replace(/thanks\.html$/, ''), page = dir + sl + '.html', um = 'utm_source=2tour-gracias', hq = ht && !/\d{2,}/.test(ht) ? '&hotel=' + encodeURIComponent(ht) : '';
    var w = document.createElement('section'), nn = T[5].split('|'), rec = ht ? T[6].replace('{h}', ht) : T[7]; w.className = 'share-b st2-b';
    w.innerHTML = '<h2></h2><p></p><p><b></b></p><div class="share-r"><a class="btn btn-sea"></a><a class="btn btn-ghost"></a></div>';
    $('h2', w).textContent = T[pb ? 1 : 0].replace('{d}', dt); var ps = $$('p', w), as = $$('a', w); ps[0].textContent = T[pb ? 3 : 2] + (o.k ? ' ' + T[10] : '');
    $('b', w).textContent = o.k ? rec.charAt(0).toUpperCase() + rec.slice(1) + '. ' + T[8] : T[4].replace('{t}', tot).replace('{n}', nn[o.a === 1 ? 0 : 1].replace('{n}', o.a)) + ', ' + rec + '. ' + T[8];
    as[0].textContent = o.k ? T[11] : T[9].replace('{t}', tot); as[0].href = o.k ? page + '?' + um + hq + '#bk-side' : page + '?resume=1&' + um;
    if (o.k) as[1].parentNode.removeChild(as[1]); else { as[1].textContent = T[12]; as[1].href = page + '?' + um + hq + '#bk-side'; as[1].addEventListener('click', function () { ev('st_other'); }); }
    as[0].addEventListener('click', function () { ev('st_click');
      if (!o.k) try { localStorage.setItem(RSK, JSON.stringify({ p: page, slug: sl, tour: pb ? 'Party Boat' : 'Snorkel', d: iso2, a: o.a, c: 0, i: 0, hotel: o.hotel, email: o.email, t: Date.now() })); } catch (e) {} });
    var rf = $('[data-ref]', main), at = rf || $('.intro', main); if (at) at.parentNode.insertBefore(w, at.nextSibling); else main.appendChild(w); ev('st_shown');
  })();
  // 24-dic: "suma a tu gente". Tras pagar, un botón manda el link del mismo tour con fecha y hotel ya puestos; cada quien paga lo suyo.
  // El link lleva utm_source=share, así la venta queda marcada en la fuente. Medir 7-ene: share_booking, share_copy, share_arrive y ventas con "share".
  (function () {
    if (!/(thanks|gracias)\.html$/.test(location.pathname)) return;
    var main = $('main .wrap'), o = getRs(), K = 'epc_share';
    try {
      if (o && o.p && o.d && Date.now() - o.t < 864e5) { o = { p: o.p, d: o.d, tour: o.tour, hotel: o.hotel || sessionStorage.getItem('epc_hotel') || '', t: o.t }; localStorage.setItem(K, JSON.stringify(o)); }
      else o = JSON.parse(localStorage.getItem(K) || 'null');
    } catch (e) { return; }
    if (!main || !o || !/^\/[\w\/.-]*$/.test(o.p) || !/^\d{4}-\d{2}-\d{2}$/.test(o.d) || Date.now() - o.t > 2 * 864e5) return;
    var L = document.documentElement.lang || 'en', d = o.d.split('-'), ht = /\d{2,}/.test(o.hotel || '') ? '' : (o.hotel || '').slice(0, 60); // con número de casa no: es una dirección
    var dt = new Intl.DateTimeFormat({ es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L.slice(0, 2)] || 'en-US', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }).format(new Date(+d[0], +d[1] - 1, +d[2]));
    var url = location.origin + o.p + '?date=' + o.d + (ht ? '&hotel=' + encodeURIComponent(ht) : '') + '&utm_source=share#bk-side';
    var txt = X(L, 'Reservé {t} para el {d}. Si vienes, reserva aquí tu lugar con la misma fecha', 'I booked {t} for {d}. If you are coming, book your spot here for the same date').replace('{t}', o.tour || X(L, 'el tour', 'the tour')).replace('{d}', dt) + (ht ? X(L, ' y el mismo hotel', ' and the same hotel') : '') + ': ' + url;
    var w = document.createElement('section'); w.className = 'share-b';
    w.innerHTML = '<h2></h2><p></p><div class="share-r"><button type="button" class="btn btn-sea"></button><button type="button" class="btn btn-ghost"></button></div>';
    $('h2', w).textContent = X(L, '¿Vienen más contigo?', 'Is anyone else coming with you?');
    $('p', w).textContent = (ht ? X(L, 'Mándales este link: ya lleva el tour, la fecha y tu hotel.', 'Send them this link: the tour, the date and your hotel are already filled in.') : X(L, 'Mándales este link: ya lleva el tour y la fecha.', 'Send them this link: the tour and the date are already filled in.')) + X(L, ' Cada quien paga lo suyo.', ' Everyone pays for their own spot.');
    var bs = $$('button', w); bs[0].textContent = X(L, 'Mandar el link', 'Send the link'); bs[1].textContent = X(L, 'Copiar link', 'Copy link');
    bs[0].addEventListener('click', function () {
      ev('share_booking');
      if (navigator.share) navigator.share({ text: txt }).catch(function () {}); else window.open('https://wa.me/?text=' + encodeURIComponent(txt), '_blank', 'noopener');
    });
    bs[1].addEventListener('click', function () {
      ev('share_copy'); var ok = function () { bs[1].textContent = X(L, 'Copiado', 'Copied'); };
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(url).then(ok, function () { window.prompt('', url); }); else window.prompt('', url);
    });
    var fd = $('[data-found]', main); if (fd) main.insertBefore(w, fd); else main.appendChild(w);
    ev('share_shown');
  })();
  (function () {
    var o = getRs(); if (!o) return;
    var paid = 0; try { paid = +localStorage.getItem('sf_paid') || 0; } catch (e) {}
    if (/thanks\.html$/.test(location.pathname) || paid > o.t) { dropRs(); return; }
    var age = Date.now() - o.t;
    if (o.d < tomorrow() || isClosed(o.d) || age > 14 * 864e5) { dropRs(); return; }
    var here = location.pathname === o.p || (!!o.slug && !!$('form.bk[data-mode="pay"][data-slug="' + o.slug + '"]')), qs = new URLSearchParams(location.search);
    var isMob = function () { return window.matchMedia('(max-width:979px)').matches; };
    var restore = function () {
      var mf = $('form#bk-m[data-mode="pay"]'), useM = isMob() && modal && mf;
      if (useM) openM();
      var fm = useM ? mf : ($('form#bk-side[data-mode="pay"]') || $('form.bk[data-mode="pay"]'));
      if (!fm || !fm._resume) return false;
      if (!useM) { try { fm.scrollIntoView({ block: 'start' }); } catch (e) {} }
      return fm._resume(o);
    };
    if (here && qs.get('resume') === '1') { setTimeout(function () { if (restore()) ev('rs_restored'); }, 400); return; }
    if (age < 3 * 60 * 1000) return; // misma visita: no molestar
    var L = lg((document.documentElement.lang || 'en').slice(0, 2));
    var TX = { en: ['Continue your booking', 'Continue'], es: ['Retoma tu reserva', 'Continuar'], fr: ['Reprenez votre réservation', 'Continuer'],
      pt: ['Retome sua reserva', 'Continuar'], de: ['Buchung fortsetzen', 'Weiter'], it: ['Riprendi la tua prenotazione', 'Continua'], pl: ['Wróć do rezerwacji', 'Dalej'] }[L] || ['Continue your booking', 'Continue'];
    var loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US', p = o.d.split('-');
    var dt = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' }).format(new Date(+p[0], +p[1] - 1, +p[2]));
    var bar = document.createElement('div'); bar.className = 'rsm'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', TX[0]);
    bar.innerHTML = '<button type="button" class="x" aria-label="×">×</button><b></b><span></span><a class="btn btn-sea"></a>';
    $('b', bar).textContent = TX[0]; $('span', bar).textContent = [o.tour, dt, o.ppl, o.amt].filter(Boolean).join(' · ');
    var go = $('a', bar); go.textContent = TX[1] + ' →'; go.href = o.p + '?resume=1';
    go.addEventListener('click', function (e) { ev('rs_click'); if (here) { e.preventDefault(); bar.parentNode.removeChild(bar); if (restore()) ev('rs_restored'); } });
    $('.x', bar).addEventListener('click', function () { bar.parentNode.removeChild(bar); ev('rs_closed'); dropRs(); });
    var put = function () { if (document.body.classList.contains('lock')) { setTimeout(put, 3000); return; } document.body.appendChild(bar); document.body.classList.add('rs-on'); ev('rs_shown'); };
    setTimeout(put, 1200);
  })();
  // textos que cambian con el corte de las 10 PM RD (landing "mañana"): [data-early] antes, [data-late] después
  (function () { var lt = lateCut(); $$('[data-early]').forEach(function (el) { el.hidden = lt; }); $$('[data-late]').forEach(function (el) { el.hidden = !lt; }); })();

  // "save this tour": one email, no payment → Make (Leads sheet + email with pickup time + alert)
  var leadDone = false;
  try { leadDone = localStorage.getItem('epc_lead') === '1'; } catch (err) {}
  function setupLead(f) {
    var L = lg(f.dataset.lang), T = S[L];
    var em = $('[name=email]', f), btn = $('button[type=submit]', f), msg = $('.msg', f), ok = $('.lead-ok', f), hp = $('[name=website]', f);
    var hotel = $('[name=hotel]', f), when = $('[name=when]', f);
    if (!em || !btn) return;
    em.setAttribute('inputmode', 'email'); em.setAttribute('autocapitalize', 'off'); em.setAttribute('spellcheck', 'false');
    var once = false;
    f.addEventListener('focusin', function () { if (!once) { once = true; ev('lead_start'); } });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var v = em.value.trim();
      if (!(em.checkValidity() && /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v))) { em.setAttribute('aria-invalid', 'true'); if (msg) { msg.textContent = T.lead_email; msg.hidden = false; } em.focus(); return; }
      em.setAttribute('aria-invalid', 'false'); if (msg) msg.hidden = true;
      var q = ''; try { var u = new URLSearchParams(window.location.search); q = (u.get('gad_campaignid') ? 'ads ' + u.get('gad_campaignid') : (u.get('utm_source') || document.referrer || 'direct')); } catch (err) {}
      var body = new URLSearchParams({
        email: v, hotel: hotel ? cleanHotel(hotel.value) : '', when: when ? when.value.trim() : '',
        tour: f.dataset.tour || 'Saona Island', slug: f.dataset.slug || 'saona-island', lang: L,
        pickup_time: hotel ? pickupTime(f.dataset.slug || 'saona-island', hotel.value, 0).split(' · ')[0] : '', // solo la hora: Make deja POR CONFIRMAR si va con el punto (caso Sandra 19-nov)
        source: ('web ' + q).slice(0, 120), website: hp ? hp.value : ''
      });
      var old = btn.textContent; btn.disabled = true; btn.textContent = '…';
      var ctl = window.AbortController ? new AbortController() : null, timer = setTimeout(function () { if (ctl) ctl.abort(); }, 20000);
      fetch(LEAD_HOOK, { method: 'POST', body: body, signal: ctl ? ctl.signal : undefined, credentials: 'omit', referrerPolicy: 'strict-origin' })
        .then(function (r) { if (!r.ok) throw new Error('bad'); return r.text(); })
        .then(function () {
          clearTimeout(timer); ev('lead_submit'); leadDone = true;
          try { localStorage.setItem('epc_lead', '1'); } catch (err) {}
          $$('.lead-r, .save-r, .hp, button[type=submit], .lead-fine', f).forEach(function (el) { el.hidden = true; });
          if (ok) { ok.textContent = T.lead_ok; ok.hidden = false; }
          var bar = f.closest('.save'); if (bar) setTimeout(function () { bar.remove(); }, 6000);
        })
        .catch(function () { clearTimeout(timer); btn.disabled = false; btn.textContent = old; if (msg) { msg.textContent = T.lead_err; msg.hidden = false; } ev('lead_error'); });
    });
    $$('input', f).forEach(function (i) { i.addEventListener('input', function () { if (i.getAttribute('aria-invalid') === 'true') i.setAttribute('aria-invalid', 'false'); }); });
  }
  $$('form.lead').forEach(setupLead);

  // slide-up "save this tour" after 45 s or 55% scroll, once per visit, never after a lead or while a sheet is open
  var leadIn = $('#lead-in');
  if (leadIn && !leadDone) {
    var shown = false, dismissed = false;
    try { dismissed = sessionStorage.getItem('epc_save') === '1'; } catch (err) {}
    var L2 = lg(leadIn.dataset.lang), T2 = S[L2];
    var showSave = function () {
      if (shown || dismissed || leadDone) return;
      if (document.body.classList.contains('lock') || document.body.classList.contains('sf-tz-on')) { setTimeout(showSave, 4000); return; }
      shown = true;
      var bar = document.createElement('div'); bar.className = 'save'; bar.setAttribute('role', 'dialog'); bar.setAttribute('aria-label', T2.save_t);
      bar.innerHTML = '<button type="button" class="x" aria-label="' + T2.close + '">×</button><b></b><p></p>' +
        '<form class="lead" novalidate><div class="save-r"><input name="email" type="email" maxlength="80" required autocomplete="email" placeholder="you@email.com" aria-label="Email"><button class="btn btn-sea" type="submit"></button></div>' +
        '<div class="hp" aria-hidden="true"><label>Website<input name="website" tabindex="-1" autocomplete="off"></label></div><p class="msg" role="alert" hidden></p><p class="lead-ok" role="status" hidden></p></form>';
      $('b', bar).textContent = T2.save_t; $('p', bar).textContent = T2.save_p; $('button[type=submit]', bar).textContent = T2.save_b;
      if (L2 !== 'en') $('input[name=email]', bar).placeholder = { es: 'tu@correo.com', fr: 'vous@email.com', pt: 'voce@email.com', de: 'sie@email.de', it: 'tu@email.it', pl: 'ty@email.com' }[L2];
      var lf = $('form.lead', bar); lf.dataset.lang = L2; lf.dataset.tour = leadIn.dataset.tour; lf.dataset.slug = leadIn.dataset.slug;
      document.body.appendChild(bar); setupLead(lf); ev('save_bar_shown');
      $('.x', bar).addEventListener('click', function () { bar.remove(); dismissed = true; try { sessionStorage.setItem('epc_save', '1'); } catch (err) {} ev('save_bar_closed'); });
    };
    // phones: no timer, only after real scroll (on a small screen the bar covered the page while people were still reading)
    if (window.innerWidth >= 760) setTimeout(showSave, 45000);
    var onScroll = function () {
      var h = document.documentElement, pct = (h.scrollTop + window.innerHeight) / Math.max(1, h.scrollHeight);
      if (pct > 0.55) { window.removeEventListener('scroll', onScroll); setTimeout(showSave, 1500); }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // photo viewer: tapping a gallery photo opens it large (was a dead click)
  var gimgs = $$('.gal img, picture.m1 img, picture.m2 img, picture.m3 img, .hlc img, .art-pics img');
  if (gimgs.length) {
    var es2 = (document.documentElement.lang || 'en').indexOf('es') === 0;
    var lb = document.createElement('div'); lb.className = 'lb'; lb.hidden = true;
    lb.setAttribute('role', 'dialog'); lb.setAttribute('aria-modal', 'true'); lb.setAttribute('aria-label', X(PL, 'Foto', 'Photo'));
    lb.innerHTML = '<button type="button" class="lb-x" aria-label="' + (X(PL, 'Cerrar', 'Close')) + '">×</button><button type="button" class="lb-p" aria-label="' + (X(PL, 'Anterior', 'Previous')) + '">‹</button><img alt=""><button type="button" class="lb-n" aria-label="' + (X(PL, 'Siguiente', 'Next')) + '">›</button><p class="lb-cap"><span class="lb-num"></span><span class="lb-txt"></span></p>' +
      (document.getElementById('bk-side') ? '<a class="btn btn-sea lb-cta" href="#bk-side">' + (X(PL, 'Elige tu fecha · $', 'Pick a date · $')) + (document.getElementById('bk-side').dataset.adult || '75') + (X(PL, ' por adulto', ' per adult')) + '</a>' : (document.querySelector('.art-cta a.btn-sea') ? '<a class="btn btn-sea lb-out" href="' + document.querySelector('.art-cta a.btn-sea').getAttribute('href') + '">' + document.querySelector('.art-cta a.btn-sea').textContent + '</a>' : ''));
    document.body.appendChild(lb);
    var lbImg = $('img', lb), cur = 0, sx = null;
    var srcOf = function (im) { var so = im.parentNode && im.parentNode.querySelector ? im.parentNode.querySelector('source[srcset]') : null; if (so) { var c = so.getAttribute('srcset').split(',').map(function (x) { return x.trim().split(' ')[0]; }); if (c.length) return c[c.length - 1]; } return im.currentSrc || im.src; };
    var lbNum = $('.lb-num', lb), lbTxt = $('.lb-txt', lb);
    var show = function (i) { cur = (i + gimgs.length) % gimgs.length; lbImg.src = srcOf(gimgs[cur]); lbImg.alt = gimgs[cur].alt || ''; if (lbNum) lbNum.textContent = (cur + 1) + ' / ' + gimgs.length; if (lbTxt) lbTxt.textContent = gimgs[cur].alt || ''; };
    var open = function (i) { show(i); lb.hidden = false; document.body.classList.add('lock'); ev('photo_open'); };
    var close = function () { lb.hidden = true; document.body.classList.remove('lock'); };
    gimgs.forEach(function (im, i) { im.style.cursor = 'zoom-in'; im.addEventListener('click', function () { open(i); }); });
    var base = function (u) { return (u || '').split('/').pop().replace(/-\d+\.(webp|jpg)$/, ''); };
    $$('.v2-strip img').forEach(function (im) { var k = base(im.getAttribute('src')), j = 0;
      gimgs.forEach(function (g, i) { if (base(g.getAttribute('src')) === k) j = i; });
      im.style.cursor = 'zoom-in'; im.addEventListener('click', function () { open(j); }); });
    $$('.hlc li').forEach(function (li) { var im = li.querySelector('img'), j = Array.prototype.indexOf.call(gimgs, im); if (j < 0) return;
      li.style.cursor = 'zoom-in'; li.addEventListener('click', function (e) { if (e.target !== im) open(j); }); });
    // Clarity 25-nov: tocar un paso del día ("Playa de Saona", "Piscina natural"…) no hacía nada. Ahora abre la foto de ese paso
    // (por palabras del título en el alt), o la primera foto de esa sección. El paso de recogida va a la tabla de horarios (goPk).
    var STOP = /^(saona|isla|island|hacia|desde|from|with|your|tour|after|vers|para|pour|nach|dalla|regreso|return)$/;
    $$('ol.day li, ol.iti li').forEach(function (li) { if (li.closest('a,button')) return;
      var tt = ((li.querySelector('b') || li).textContent || '').toLowerCase();
      if (/recogida|pickup|pick-up|ramassage|recolha|abholung|prelievo|odbi[oó]r/.test(tt) && document.getElementById('pickup')) return;
      var ws = tt.split(/[^a-záéíóúñüçàèìòùâêîôûäößąćęłńśźż]+/).filter(function (w) { return w.length > 3 && !STOP.test(w); });
      var best = -1, bs = 0; gimgs.forEach(function (g, i) { var a = (g.alt || '').toLowerCase(), n = 0; ws.forEach(function (w) { if (a.indexOf(w) >= 0) n++; }); if (n > bs) { bs = n; best = i; } });
      if (best < 0) { var sec = li.closest('section, .split'), f = sec ? sec.querySelector('picture img') : null; best = f ? Array.prototype.indexOf.call(gimgs, f) : -1; }
      if (best < 0) return;
      li.style.cursor = 'zoom-in'; li.addEventListener('click', function () { open(best); ev('deadtap_day'); }); });
    lbImg.addEventListener('click', function (e) { e.stopPropagation(); show(cur + 1); });
    $('.lb-x', lb).addEventListener('click', close);
    var lbCta = $('.lb-cta', lb);
    if (lbCta) lbCta.addEventListener('click', function (e) { e.stopPropagation(); close(); ev('photo_book_cta'); });
    $('.lb-p', lb).addEventListener('click', function (e) { e.stopPropagation(); show(cur - 1); });
    $('.lb-n', lb).addEventListener('click', function (e) { e.stopPropagation(); show(cur + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
    document.addEventListener('keydown', function (e) { if (lb.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
    lb.addEventListener('touchstart', function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener('touchend', function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) show(cur + (dx < 0 ? 1 : -1)); sx = null; });
  }

  // dead clicks (Clarity 23-nov, saona-island EN/ES): taps on the hero photo/price, the "Save ~$45" pill
  // and the booking-box stars did nothing. Hero + pill now take you to the booking form; stars go to reviews.
  var bkT = document.getElementById('bk-side');
  // 16-dic (port PC #332): en el celular #bk-side mide 0×0, así que tocar la foto/título de arriba no hacía nada (clic
  // muerto). Ahora baja a la tarjeta rápida (.qk) resaltada, o abre la hoja "Reservar". Prueba: tools/check_hero_tap_16dic.js
  var goBk = function (src) { if (!bkT) return;
    var seen = function (el) { return !!(el && el.offsetParent !== null && el.offsetWidth > 0 && el.offsetHeight > 0); };
    var q = $('.qk'), t = seen(bkT) ? bkT : (seen(q) ? q : null), how = '';
    if (!t) { var mb = $$('[data-open="bk-modal"]').filter(seen)[0]; if (mb) { mb.click(); ev('deadtap_' + src + '_sheet'); return; } t = bkT; }
    if (t === q) { how = '_qk'; q.style.transition = 'box-shadow .3s'; q.style.boxShadow = '0 0 0 3px var(--sea, #0e7c86)';
      setTimeout(function () { q.style.boxShadow = ''; }, 1600); }
    try { t.scrollIntoView({ behavior: 'smooth', block: t === q ? 'center' : 'start' }); } catch (err) { t.scrollIntoView(); } ev('deadtap_' + src + how); };
  var hero = $('.th-tour');
  if (hero && bkT) {
    hero.style.cursor = 'pointer';
    hero.addEventListener('click', function (e) { if (e.target.closest('a,button,input,select,label,summary')) return; goBk('hero'); });
  }
  $$('.v2-save').forEach(function (el) { if (!bkT || el.closest('a,button')) return; el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', function () { goBk('save'); });
    el.addEventListener('keydown', function (e) { if (e.key === 'Enter') goBk('save'); }); });
  // Clarity 25-nov: "Hotel pickup included" / "Recogida en el hotel incluida" (fila de garantías y chips) era un clic muerto.
  // Ahora lleva a la tabla de horarios de recogida (#pickup) o, si la página no la tiene, al formulario de reserva.
  var pkT = document.getElementById('pickup'), PKR = /pickup|pick-up|recogida|ramassage|prise en charge|recolha|busca no hotel|abholung|prelievo|ritiro|odbi[oó]r/i;
  var goPk = function () { var t = pkT || bkT; if (!t) return; try { t.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { t.scrollIntoView(); } ev('deadtap_pickup'); };
  // Clarity PC 7-dic: el sello de la oferta (.offer-key) y la lista incluye (.offer-inc) tambien llevan a la tabla de recogida.
  $$('.trust-row .ti, .trust-in .ti, ul.chips li, ol.day li, ol.iti li, .offer-key span, ul.offer-inc li').forEach(function (el) {
    if (el.closest('a,button') || el.querySelector('a,button')) return;
    if (!PKR.test((el.querySelector('b') || el).textContent || '') || !(pkT || bkT)) return;
    if (el.matches('ol.day li, ol.iti li') && !pkT) return;
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', goPk); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') goPk(); }); });
  // De PC #406 (26-dic, Clarity PC: snorkel EN desde ChatGPT, 16 clics muertos en 2 de 7 sesiones): en la tarjeta de oferta
  // (.offer) el precio, "Kids…" y las filas "incluye" parecian tocables y no hacian nada. Ahora abren el calendario de la
  // misma tarjeta; si no se ve, la reserva (hoja en movil, formulario en PC). Las de recogida ya van a la tabla (tienen role).
  $$('.offer .offer-p, .offer .offer-kids, .offer .offer-key span, .offer ul.offer-inc li').forEach(function (el) {
    if (el.hasAttribute('role') || el.closest('a,button') || el.querySelector('a,button,input,select') || !bkT) return;
    var go = function () { var off = el.closest('.offer'), db = off ? $('.qk .dp-btn', off) : null;
      if (db && db.offsetParent !== null) { setTimeout(function () { db.click(); }, 0); ev('deadtap_offer_date'); return; } // 28-dic: en el mismo toque el cierre por clic fuera del calendario lo cerraba al instante
      if (modal && window.matchMedia('(max-width:979px)').matches) openM(); else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } }
      ev('deadtap_offer'); };
    el.style.cursor = 'pointer'; el.setAttribute('role', 'link'); el.setAttribute('tabindex', '0');
    el.addEventListener('click', go); el.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); }); });
  // De PC #247 (7-dic, Clarity: 13 clics muertos en tablas de hotel que llegan de ChatGPT). En "Pickup time by hotel" la fila
  // de una salida no hacia nada al tocarla: ahora marca esa salida en el formulario y abre la reserva (hoja en movil, formulario en PC).
  // La fila de otro hotel de la misma ruta lleva a la pagina de ese hotel.
  $$('.pk table').forEach(function (tb, ti) {
    $$('tbody tr', tb).forEach(function (tr, ri) {
      var links = $$('a[href]', tr);
      if ($('button,input,select', tr)) return;
      if (links.length === 1) {
        var h = links[0].getAttribute('href') || '';
        if (!/^[a-z0-9\/._-]+\.html$/i.test(h)) return;
        tr.style.cursor = 'pointer';
        tr.addEventListener('click', function (e) { if (e.target.closest('a,button,summary')) return; ev('deadtap_tblrow'); window.location.href = h; });
        return;
      }
      if (links.length || ti > 0 || !bkT) return;
      tr.style.cursor = 'pointer'; tr.setAttribute('role', 'button'); tr.setAttribute('tabindex', '0');
      var go = function () {
        $$('form.bk').forEach(function (f) { var r = $('input[name="' + f.id + '-shift"][value="' + ri + '"]', f); if (r && !r.checked) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); } });
        if (modal && window.matchMedia('(max-width:979px)').matches) openM();
        else { try { bkT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { bkT.scrollIntoView(); } }
        ev('deadtap_tblrow');
      };
      tr.addEventListener('click', go); tr.addEventListener('keydown', function (e) { if (e.key === 'Enter') go(); });
    });
  });
  // De PC #388 (24-dic, Clarity PC: clics muertos en la tabla de recogida de las páginas de hotel, 2 días seguidos, una sesión de ChatGPT).
  // En los artículos (p. ej. "tomorrow", Airbnb, por país) la tabla Area · horas no tenía ningún enlace: tocar una hora no hacía nada.
  // Ahora cada fila lleva al mismo destino que el botón de arriba (.top-cta). Prueba: tools/check_tabla_articulo_24dic.js.
  (function () {
    var art = $('article.art'), cta = $('.top-cta a.btn[href]');
    if (!art || !cta) return;
    var dest = cta.getAttribute('href') || '';
    if (!/^[a-z0-9\/._%-]+\.html(\?[^#]*)?(#[a-z0-9_-]+)?$/i.test(dest)) return;
    $$('.art-tbl', art).forEach(function (tb) {
      if ($('a[href],button,input,select', tb)) return;
      $$('tbody tr', tb).forEach(function (tr) {
        tr.style.cursor = 'pointer';
        tr.addEventListener('click', function () { ev('deadtap_arttbl'); window.location.href = dest; }); }); }); })();
  var revT = document.getElementById('reviews');
  $$('.bk-rate').forEach(function (el) { if (!revT || el.closest('a,button')) return; el.style.cursor = 'pointer';
    el.addEventListener('click', function () { try { revT.scrollIntoView({ behavior: 'smooth', block: 'start' }); } catch (err) { revT.scrollIntoView(); } ev('deadtap_stars'); }); });

  // pagó: Sofia deja de recordarle la reserva a medias
  if (/(thanks|gracias)\.html$/.test(location.pathname)) { try { localStorage.setItem('sf_paid', String(Date.now())); } catch (err) {} }
  // página de gracias: "¿Cómo nos encontraste?" (un toque, una vez). Va a Clarity y a la pestaña "Clics WhatsApp" del Sheet (boton = "encuesta: ...").
  var fnd = $('[data-found]');
  if (fnd) {
    var fref = '';
    try { var fq = new URLSearchParams(window.location.search).get('ref'); if (fq && /^[A-Z]{2,4}-[0-9A-Z]{4,16}(-[0-9]{1,3})?$/.test(fq)) fref = fq; } catch (err) {}
    var fdone = false; try { fdone = !!localStorage.getItem('epc_found_' + (fref || 'x')); } catch (err) {}
    if (fdone) fnd.hidden = true;
    fnd.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('button[data-v]') : null; if (!b || fdone) return;
      fdone = true; var v = b.getAttribute('data-v');
      try { localStorage.setItem('epc_found_' + (fref || 'x'), v); } catch (err) {}
      try { if (typeof window.clarity === 'function') { window.clarity('set', 'encontro', v); window.clarity('event', 'found_' + v); } } catch (err) {}
      try {
        var body = new URLSearchParams({ fuente: SRC, pagina: window.location.pathname, idioma: document.documentElement.lang || '', tour: fref, boton: 'encuesta: ' + v,
          dispositivo: window.matchMedia && window.matchMedia('(max-width: 760px)').matches ? 'movil' : 'pc' });
        if (window.fetch && WA_HOOK) fetch(WA_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
        else if (navigator.sendBeacon) navigator.sendBeacon(WA_HOOK, body);
      } catch (err) {}
      $('.found-o', fnd).hidden = true; $('.found-ok', fnd).hidden = false;
    });
  }
  // payment cancelled notice / thanks reference (only plain query values, never injected as HTML)
  try {
    var q = new URLSearchParams(window.location.search);
    if (q.get('cancelled') === '1') { var n = $('[data-cancelled]'); if (n) { n.textContent = X(PL, 'El pago no se completó, así que el tour todavía no está reservado. Puedes intentarlo de nuevo o escribirnos.', 'Your payment wasn\u2019t completed, so the tour isn\u2019t booked yet. You can try again or message us.'); n.hidden = false; } }
    var ref = q.get('ref'), box = $('[data-ref]');
    if (ref && box && /^[A-Z]{2,4}-[0-9A-Z]{4,16}(-[0-9]{1,3})?$/.test(ref)) { $('b', box).textContent = ref; box.hidden = false; }
    // 1-ene (portado de Punta Cana): quien acaba de pagar y toca WhatsApp aquí dice que ya pagó y su referencia, no "¿me envían el link?".
    if (/(thanks|gracias)\.html$/.test(location.pathname)) { var okR = ref && /^[A-Z]{2,4}-[0-9A-Z]{4,16}(-[0-9]{1,3})?$/.test(ref) ? ' (' + ref + ')' : '', hi = { es: '¡Hola! Acabo de pagar mi reserva en la web', en: 'Hi! I just paid for my booking on the website', fr: 'Bonjour ! Je viens de payer ma réservation sur le site', pt: 'Olá! Acabei de pagar minha reserva no site', de: 'Hallo! Ich habe gerade meine Buchung auf der Website bezahlt', it: 'Ciao! Ho appena pagato la mia prenotazione sul sito', pl: 'Dzień dobry! Właśnie zapłaciłem(-am) za rezerwację na stronie' }[lg(document.documentElement.lang)];
      $$('a[href*="wa.me/"]').forEach(function (x) { x.setAttribute('data-wa-raw', '1'); x.href = waLink(hi + okR + '.'); }); }
  } catch (err) { /* old browser: notices stay hidden */ }

  // hero video: the photo shows first; only the video that fits the screen is downloaded, after the page has loaded,
  // and it fades in once it really plays. Slow / data-saver connections keep the photo. Never a play button.
  var media = $('.hero-media');
  if (media) {
    var startVid = function () {
      var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      var c = navigator.connection || {};
      var slow = c.saveData || /(^|-)[23]g$/.test(c.effectiveType || '');
      var mob = window.matchMedia('(max-width:760px)').matches;
      var v = $(mob ? '.hv-m' : '.hv-d', media);
      if (reduce || slow || !v || !v.getAttribute('data-src')) { media.classList.add('novid'); return; }
      // autoplay can be refused (iPhone Low Power Mode, some in-app browsers): keep the photo and retry on the first touch or scroll
      var retried = false, evs = ['touchstart', 'pointerdown', 'scroll', 'keydown'];
      var retry = function () {
        if (retried) return; retried = true;
        evs.forEach(function (e) { window.removeEventListener(e, retry, true); });
        try { var q = v.play(); if (q && q.catch) q.catch(function () { media.classList.add('novid'); }); } catch (err) { media.classList.add('novid'); }
      };
      var fail = function () { if (retried || v.error) { media.classList.add('novid'); return; } evs.forEach(function (e) { window.addEventListener(e, retry, { capture: true, passive: true }); }); };
      v.muted = true; v.defaultMuted = true; v.setAttribute('muted', ''); v.playsInline = true;
      v.addEventListener('playing', function () { media.classList.remove('novid'); media.classList.add('vplay'); });
      v.addEventListener('error', function () { media.classList.add('novid'); });
      v.preload = 'auto'; v.src = v.getAttribute('data-src');
      try { var p = v.play(); if (p && p.catch) p.catch(fail); } catch (err) { fail(); }
      document.addEventListener('visibilitychange', function () { if (!document.hidden && !media.classList.contains('novid')) { var q = v.play(); if (q && q.catch) q.catch(function () {}); } });
    };
    if (document.readyState === 'complete') setTimeout(startVid, 300);
    else window.addEventListener('load', function () { setTimeout(startVid, 300); });
  }

  // ---------- reserva a medias (20-nov) ----------
  // Si alguien llega al paso 2, escribe un correo válido y se va sin pagar, guardamos su reserva (una vez por correo y tour)
  // para que Make le mande UN solo correo con su reserva lista. Clarity 14–20 nov: 13 llegaron al paso 2 y solo 1 pagó.
  var HALF_HOOK = CFG.half || '';
  $$('form.bk').forEach(function (fm) {
    if (fm.dataset.mode !== 'pay') return;
    var em = $('[name=email]', fm); if (!em) return;
    var sent = false, paid = false, tmr = 0;
    var ok = function () {
      var hp = $('[name=website]', fm), v = em.value.trim();
      return fm.classList.contains('st2') && /^[^\s@]+@[^\s@]+\.[a-z]{2,}$/i.test(v) && !(hp && hp.value);
    };
    var val = function (n) { var x = $('[name=' + n + ']', fm); return x && x.value ? String(x.value).trim() : ''; };
    var send = function (why) {
      if (sent || paid || !ok()) return;
      var key = 'epc_half_' + (fm.dataset.slug || '') + '_' + em.value.trim().toLowerCase();
      try { if (localStorage.getItem(key)) { sent = true; return; } localStorage.setItem(key, String(Date.now())); } catch (e) {}
      sent = true; clearTimeout(tmr);
      var pb = $('.pay', fm), m = pb ? (pb.textContent || '').match(/\$[\d,.]+/) : null;
      var body = new URLSearchParams({
        email: em.value.trim(), tour: fm.dataset.tourL || fm.dataset.tour || '', slug: fm.dataset.slug || '', fecha: val('date'),
        adultos: val('adults') || '0', ninos: val('children') || '0', bebes: val('infants') || '0',
        hotel: val('hotel'), whatsapp: val('whatsapp').replace(/[^\d+]/g, '').slice(0, 16), total: m ? m[0] : '', lang: fm.dataset.lang || document.documentElement.lang || 'en',
        pagina: 'https://excursionscancun.net' + location.pathname, fuente: SRC, motivo: why
      });
      ev('book_half_saved');
      try {
        if (window.fetch && HALF_HOOK) fetch(HALF_HOOK, { method: 'POST', body: body, keepalive: true, credentials: 'omit', referrerPolicy: 'strict-origin' }).catch(function () {});
        else if (navigator.sendBeacon) navigator.sendBeacon(HALF_HOOK, body);
      } catch (e) {}
    };
    // pulsó "Reservar y pagar" con todo bien: ese camino ya tiene su propio recordatorio, aquí no se guarda nada
    fm.addEventListener('submit', function () { if (ok()) { paid = true; clearTimeout(tmr); } }, true);
    em.addEventListener('change', function () { clearTimeout(tmr); if (ok()) tmr = setTimeout(function () { send('3min'); }, 180000); });
    document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'hidden') send('salio'); });
    window.addEventListener('pagehide', function () { send('cerro'); });
    // 2-dic (Clarity 26-nov→2-dic): 26 llegaron al paso 2 y ~3 enviaron; muchos planean el viaje en PC (EE. UU., 11–37 min).
    // Opción visible para quien aún no paga: guardar la reserva y recibir por correo el link para pagar luego
    // (misma ruta "reserva a medias": Make 7124173 guarda, 7124207 manda UN correo 8 AM–9 PM RD). Sin descuentos ni plazos.
    if (fm.hasAttribute('data-one')) return;
    var payB = $('button.pay', fm); if (!payB) return;
    var LT = { en: ['Not ready to pay? Email me this booking', 'We email you your date, total and the link to pay when you’re ready. No payment now.', 'Saved! We’ll email you this booking with the link to pay (check spam just in case).', 'Write your email above first.'],
      es: ['¿Aún no pagas? Envíame esta reserva por correo', 'Te mandamos por correo tu fecha, el total y el link para pagar cuando quieras. Sin pagar ahora.', '¡Guardada! Te enviamos esta reserva por correo con el link para pagar (revisa spam por si acaso).', 'Primero escribe tu correo arriba.'],
      fr: ['Pas prêt à payer ? Envoyez-moi cette réservation', 'Nous vous envoyons par e-mail la date, le total et le lien pour payer quand vous voulez. Rien à payer maintenant.', 'Enregistrée ! Nous vous envoyons cette réservation par e-mail avec le lien pour payer (vérifiez les spams).', 'Saisissez d’abord votre e-mail ci-dessus.'],
      pt: ['Ainda não vai pagar? Envie esta reserva por e-mail', 'Enviamos por e-mail a data, o total e o link para pagar quando quiser. Nada a pagar agora.', 'Salva! Enviamos esta reserva por e-mail com o link para pagar (confira o spam).', 'Primeiro escreva seu e-mail acima.'],
      de: ['Noch nicht bezahlen? Buchung per E-Mail senden', 'Wir senden Ihnen Datum, Gesamtpreis und den Zahlungslink per E-Mail. Jetzt keine Zahlung.', 'Gespeichert! Wir senden Ihnen diese Buchung mit dem Zahlungslink per E-Mail (bitte auch Spam prüfen).', 'Bitte zuerst oben Ihre E-Mail eingeben.'],
      it: ['Non paghi ora? Inviami questa prenotazione', 'Ti inviamo via email data, totale e il link per pagare quando vuoi. Nessun pagamento ora.', 'Salvata! Ti inviamo questa prenotazione via email con il link per pagare (controlla lo spam).', 'Prima scrivi la tua email qui sopra.'],
      pl: ['Nie płacisz teraz? Wyślij mi tę rezerwację', 'Wyślemy e-mailem datę, kwotę i link do płatności, kiedy zechcesz. Teraz bez płatności.', 'Zapisane! Wyślemy tę rezerwację e-mailem z linkiem do płatności (sprawdź też spam).', 'Najpierw wpisz swój e-mail powyżej.'] }[lg(fm.dataset.lang || document.documentElement.lang)] || null;
    if (!LT) return;
    var box = document.createElement('div'); box.className = 'bk-paylater'; box.style.cssText = 'margin:10px 0 2px;text-align:center';
    var lb = document.createElement('button'); lb.type = 'button'; lb.className = 'later-btn'; lb.textContent = LT[0];
    lb.style.cssText = 'background:none;border:0;padding:6px 4px;color:inherit;font:inherit;font-weight:600;text-decoration:underline;cursor:pointer';
    var lp = document.createElement('p'); lp.style.cssText = 'margin:2px 0 0;font-size:.85em;opacity:.8'; lp.textContent = LT[1];
    var lo = document.createElement('p'); lo.setAttribute('role', 'status'); lo.style.cssText = 'margin:6px 0 0;font-size:.9em;font-weight:600'; lo.hidden = true;
    box.appendChild(lb); box.appendChild(lp); box.appendChild(lo);
    payAnc(payB).insertAdjacentElement('afterend', box);
    var vis = function () { box.hidden = !fm.classList.contains('st2'); };
    vis(); if (window.MutationObserver) new MutationObserver(vis).observe(fm, { attributes: true, attributeFilter: ['class'] });
    lb.addEventListener('click', function () {
      ev('later_click');
      if (!ok()) { em.setAttribute('aria-invalid', 'true'); lo.textContent = LT[3]; lo.hidden = false; try { em.focus(); } catch (e) {} return; }
      em.setAttribute('aria-invalid', 'false');
      send('boton'); ev('later_saved');
      lb.hidden = true; lp.hidden = true; lo.textContent = LT[2]; lo.hidden = false;
    });
  });

  // 8-dic "Fecha primero" (Clarity 7 d, móvil): en Saona el 44 % de los toques son pasar fotos y el botón del visor
  // ("Pick a date") tuvo 0 toques; en Party Boat lo más tocado es "Mañana · fecha" porque está en la primera pantalla;
  // en las portadas (fr/ 17 vistas, 7 toques) no hay fecha a la vista. Ahora "¿Cuándo vas?" con Mañana / Pasado mañana /
  // Otra fecha sale donde la gente ya mira: visor de fotos, primera pantalla de la portada y botón principal de las páginas
  // de hotel. Un toque = fecha elegida y reserva abierta. Medir 15-dic: eventos dq_* y qk_start + book_start por visita.
  (function () {
    var mob = function () { return window.matchMedia('(max-width:979px)').matches; };
    var vis = function (el) { return !!(el && el.offsetParent !== null); };
    // a dónde va la fecha: tarjeta rápida (.qk) si se ve; si no, la hoja del móvil; si no, el formulario a la vista
    function target() {
      var q = $('.qk'); if (q && vis(q) && $('.dp-q', q)) return { el: q, sheet: false };
      if (mob() && modal && $('#bk-m .dp-q')) return { el: $('#bk-m'), sheet: true };
      var f = $$('form.bk').filter(function (x) { return vis(x) && $('.dp-q', x); })[0]; return f ? { el: f, sheet: false } : null;
    }
    function go(t, d, src) {
      if (t.sheet) openM();
      var b = d ? $('.dp-qb[data-d="' + d + '"]', t.el) : null;
      if (!t.sheet) { try { t.el.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) { t.el.scrollIntoView(); } }
      if (b) b.click(); else { var db = $('.dp-btn', t.el); if (db) setTimeout(function () { db.click(); }, t.sheet ? 0 : 350); }
      ev('dq_' + src + (d ? '' : '_other'));
    }
    function strip(src, L, onPick) {
      var t0 = target(); if (!t0) return null;
      var qbs = $$('.dp-qb', $('.dp-q', t0.el)); if (!qbs.length) return null;
      var w = document.createElement('div'); w.className = 'dq dq-' + src;
      var h = document.createElement('p'); h.className = 'dq-h'; h.textContent = X(L, '¿Cuándo vas?', 'When are you going?'); w.appendChild(h);
      var r = document.createElement('div'); r.className = 'dq-r';
      qbs.forEach(function (q) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'dq-b'; b.innerHTML = q.innerHTML.replace(' · <span', '<span'); /* 8-dic: en columna el ' · ' quedaba colgando */ b.dataset.d = q.dataset.d;
        b.addEventListener('click', function (e) { e.stopPropagation(); if (onPick) onPick(); var t = target(); if (t) go(t, b.dataset.d, src); });
        r.appendChild(b);
      });
      var o = document.createElement('button'); o.type = 'button'; o.className = 'dq-b dq-o'; o.textContent = X(L, 'Otra fecha', 'Other date');
      o.addEventListener('click', function (e) { e.stopPropagation(); if (onPick) onPick(); var t = target(); if (t) go(t, '', src); });
      r.appendChild(o); w.appendChild(r); return w;
    }
    // 1) visor de fotos: las fechas reemplazan al botón "Elige tu fecha" (0 toques en 7 días)
    var lbx = $('.lb'), lbc = lbx && $('.lb-cta', lbx);
    if (lbc) {
      var sl = strip('photo', PL, function () { lbx.hidden = true; document.body.classList.remove('lock'); });
      if (sl) lbc.parentNode.replaceChild(sl, lbc);
    }
    // 2) portada en móvil: fechas en la primera pantalla, encima de "Reservar"
    var hc = $('.offer .hero-cta');
    if (hc && !$('.qk') && vis(hc)) { var sh = strip('home', PL), ot = $('.offer .offer-top'); if (sh) { if (ot && ot.parentNode === hc.parentNode) ot.parentNode.insertBefore(sh, ot.nextSibling); else hc.parentNode.insertBefore(sh, hc); } }
    // 24-dic: si mañana no hay salida (festivo), fuera los textos fijos "¿Vas mañana? Reserva esta noche…"
    if (isClosed(iso(firstDay()))) $$('.v2-tom').forEach(function (e) { e.hidden = true; e.style.display = 'none'; });
    // 3) páginas de hotel: el botón principal lleva la fecha a la página del tour (?date=) con un toque
    $$('.top-cta a.btn-sea[href*="#bk-side"]').forEach(function (a) {
      var href = a.getAttribute('href') || ''; if (/samana|dolphin|delfin|private-boat|barco-privado/.test(href)) return;
      var L = PL, d0 = firstDay(), late = lateCut(), loc = { es: 'es-DO', fr: 'fr-FR', pt: 'pt-BR', de: 'de-DE', it: 'it-IT', pl: 'pl-PL' }[L] || 'en-US';
      var fQ = new Intl.DateTimeFormat(loc, { weekday: 'short', day: 'numeric', month: 'short' });
      var lab = function (d) { var o = {}; fQ.formatToParts(d).forEach(function (x) { o[x.type] = String(x.value).replace(/\.$/, ''); }); return L === 'en' ? o.weekday + ', ' + o.month + ' ' + o.day : o.weekday + ' ' + o.day + ' ' + o.month; };
      var qn = [X(L, 'Mañana', 'Tomorrow'), X(L, 'Pasado mañana', 'Day after')];
      var w = document.createElement('div'); w.className = 'dq dq-hotel';
      var h = document.createElement('p'); h.className = 'dq-h'; h.textContent = a.textContent.trim() + ' · ' + X(L, '¿Cuándo vas?', 'When are you going?'); w.appendChild(h);
      var r = document.createElement('div'); r.className = 'dq-r';
      openDays(d0, 2).forEach(function (q) {
        var k = q.k, d = q.d, nm = late ? (k ? '' : qn[1]) : (qn[k] || '');
        var b = document.createElement('a'); b.className = 'dq-b'; b.href = href.replace('#', (href.indexOf('?') > -1 ? '&' : '?') + 'date=' + iso(d) + '#');
        b.textContent = nm || ''; /* 8-dic: botón en columna, sin ' · ' colgando */ var sp = document.createElement('span'); sp.className = 'dp-qd'; sp.textContent = lab(d); b.appendChild(sp);
        b.addEventListener('click', function () { ev('dq_hotel'); }); r.appendChild(b);
      });
      var o = document.createElement('a'); o.className = 'dq-b dq-o'; o.href = href; o.textContent = X(L, 'Otra fecha', 'Other date');
      o.addEventListener('click', function () { ev('dq_hotel_other'); }); r.appendChild(o);
      w.appendChild(r); a.parentNode.parentNode.insertBefore(w, a.parentNode);
      // 23-dic: en el móvil, si las fechas quedan fuera de la primera pantalla (páginas "Saona desde tu hotel": a 820–1.030 px con
      // 664 visibles), suben justo debajo del título (que ya dice hotel, hora y precio). Texto y botón de siempre no se mueven.
      // Las páginas de zona (tours-from-/excursiones-desde-) no: ahí sube la tabla de tours con su botón Reservar (hp-top).
      // Prueba: tools/check_fechas_primera_pantalla_23dic.js. Medir 30-dic: dq_hotel + dq_hotel_other por visita a esas páginas.
      var h1 = $('main h1');
      if (h1 && mob() && h1.parentNode === w.parentNode && !/(tours-from|excursiones-desde)-/.test(location.pathname) && w.getBoundingClientRect().bottom + window.pageYOffset > window.innerHeight - 40) { h1.parentNode.insertBefore(w, h1.nextSibling); w.className += ' dq-up'; w.style.marginBottom = '16px'; }
    });
    // 24-dic: link compartido (?hotel=): el hotel ya escrito en el formulario, como en Punta Cana
    try {
      var qh = (new URLSearchParams(location.search).get('hotel') || '').slice(0, 80);
      if (qh) $$('form.bk [name=hotel]').forEach(function (inp) {
        if (inp.value.trim()) return;
        var r = inp.form ? $('input[value=hotel]', inp.form) : null; if (r && !r.checked) { r.checked = true; r.dispatchEvent(new Event('change', { bubbles: true })); }
        inp.value = qh; inp.dispatchEvent(new Event('input', { bubbles: true })); inp.dispatchEvent(new Event('change', { bubbles: true }));
      });
    } catch (e) {}
    // 4) llegada con ?date= (desde la página de hotel): la fecha ya elegida y la reserva a la vista
    try {
      var qd = new URLSearchParams(location.search).get('date');
      if (qd && /^\d{4}-\d{2}-\d{2}$/.test(qd) && !isClosed(qd)) {
        var sent = false, put = function () { var n = 0; ['.qk', '#bk-m', '#bk-side'].forEach(function (sel) { var r = $(sel), b = r && $('.dp-qb[data-d="' + qd + '"]', r); if (b && b.getAttribute('aria-pressed') !== 'true') { b.click(); n++; } });
          if (!n) $$('form.bk').forEach(function (fm) { var di = $('[name=date]', fm); if (fm._dp && di && !di.value && qd >= tomorrow()) { fm._dp.pick(qd); if (di.value) n++; } });
          if (n && !sent) { sent = true; if (/[?&]utm_source=share(&|$)/.test(location.search)) ev('share_arrive'); else ev('dq_arrive'); } };
        // dos pasadas: al cargar y después de que se abra la hoja de reserva por el #bk-side de la URL
        setTimeout(put, 120); window.addEventListener('load', function () { setTimeout(put, 700); });
      }
    } catch (e) {}
    // medición: tocar la tarjeta rápida del móvil (.qk) no contaba como inicio (book_start solo mira form.bk)
    $$('.qk').forEach(function (q) { var once = false; q.addEventListener('click', function () { if (!once) { once = true; ev('qk_start'); } }, true); });
  })();

  // Reseñas: se leen en la página; ya no abren Google (Carlos 24-nov: sacaba al visitante del flujo de reserva).
})();
