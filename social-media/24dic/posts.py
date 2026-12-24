import sys; sys.path.insert(0,'/tmp/ig'); from render import *
O='/tmp/ig/out/'
CTA_EN=dict(cta='WhatsApp +1 829 962 1705',foot='Link in bio · excursionspuntacana.net')
CTA_ES=dict(cta='WhatsApp +1 829 962 1705',foot='Link en la bio · excursionspuntacana.net')
STEPS_EN=['1 Send us your date and how many people on WhatsApp','2 Pay by card on secure Stripe checkout (Apple Pay and Google Pay too)','3 Get your ticket by email and WhatsApp']
STEPS_ES=['1 Escríbenos tu fecha y cuántas personas van','2 Paga con tarjeta en el pago seguro de Stripe (también Apple Pay y Google Pay)','3 Recibe tu ticket por correo y WhatsApp']
# P1 Saona EN
hero('saona_pool-2400.jpg',700,'SAONA ISLAND','Full day from Punta Cana','$75','per adult · kids 5–8 $37.50 · under 5 free',['Hotel pickup','Open bar on board','Buffet lunch','Free cancel 24 h'],O+'p1_1.jpg')
band('saona_cat_sail-1600.jpg','Catamaran out, speedboat back','We pick you up at your hotel in Punta Cana or Bávaro and sail with music and an open bar: Dominican rum, soft drinks and water.',O+'p1_2.jpg',kicker='Isla Saona · the day',chip_items=['$75 per adult','Hotel pickup','Open bar'])
band('saona_pool_people-1600.jpg','The natural pool','Waist-deep turquoise water in the middle of the sea, with starfish.',O+'p1_3.jpg',kicker='Isla Saona · stop 1',chip_items=['Starfish','Waist-deep water'])
band('saona_d-1600.jpg','White sand and lunch under the palms','Free time on Saona beach with a buffet lunch. Back at your hotel around 6 PM.',O+'p1_4.jpg',kicker='Isla Saona · stop 2',chip_items=['Buffet lunch','Back ~6 PM','Free cancel 24 h'])
textcard('Book in 2 minutes',STEPS_EN,O+'p1_5.jpg',kicker='Isla Saona · $75',photo='saona_beach_aerial-1600.jpg',**CTA_EN)
# P2 precio ES
textcard('¿Te ofrecieron Isla Saona por $120 en el hotel?',['$120|precio típico del tour desk del hotel','$75|con nosotros, directo y sin intermediarios','Recogida en tu hotel de Punta Cana y Bávaro','Cancelación gratis hasta 24 h antes','Pago seguro con tarjeta (Stripe)'],O+'p2_1.jpg',kicker='Antes de reservar',photo='saona_c1-1600.jpg')
textcard('Qué incluye por $75',['Catamarán de ida y lancha rápida de vuelta','Piscina natural con estrellas de mar','Almuerzo buffet en la playa','Ron, refrescos y agua a bordo','Recogida y regreso a tu hotel'],O+'p2_2.jpg',kicker='Isla Saona',photo='saona_beach_palms-1600.jpg',foot='Niños de 5 a 8 años $37.50 · menores de 5 gratis')
textcard('Reserva en 2 minutos',STEPS_ES,O+'p2_3.jpg',kicker='Isla Saona · $75',photo='saona_beach_aerial-1600.jpg',**CTA_ES)
# P3 manana EN
textcard('Plans for tomorrow? Book tonight.',['Book online until 10 PM for the next day','$75|Saona Island · Catalina · Santo Domingo','$65|Snorkel · Party Boat (18+)','Hotel pickup included in Punta Cana and Bávaro','Free cancellation up to 24 h before'],O+'p3_1.jpg',kicker='Already in Punta Cana?',photo='catalina_beach-1600.jpg',**CTA_EN)
# P4 Catalina EN
band('catalina_cat-1600.jpg','The calmer island day','Boat to Catalina with an open bar, calm clear water with a reef close to the beach, and lunch on the beach.',O+'p4_1.jpg',kicker='Isla Catalina · $75',chip_items=['Hotel pickup','Lunch on the beach','Free cancel 24 h'])
band('catalina_beach-1600.jpg','Calm water, reef close to the beach','Swim and relax on a small island off La Romana. Kids 5–8 $37.50, under 5 free.',O+'p4_2.jpg',kicker='Isla Catalina',chip_items=['$75 per adult','Hotel pickup'])
textcard('Book in 2 minutes',STEPS_EN,O+'p4_3.jpg',kicker='Isla Catalina · $75',photo='catalina-1600.jpg',**CTA_EN)
# P5 Party Boat ES
band('pb_aerial-1600.jpg','Fiesta en catamarán con open bar','Hip hop, reggaeton y dembow, open bar con cerveza y tragos locales y parada para nadar en agua turquesa. Unas 3 horas por la costa de Bávaro.',O+'p5_1.jpg',kicker='Party Boat · solo mayores de 18',chip_items=['$65 por persona','Salida 2:30 PM','Recogida en tu hotel'])
textcard('Reserva en 2 minutos',STEPS_ES,O+'p5_2.jpg',kicker='Party Boat · $65',photo='pb_side-1600.jpg',**CTA_ES)
# P6 grupos EN
textcard('Planning a group trip to Punta Cana?',['$55|per person on the Party Boat for groups of 30 or more','One page for your group: each traveler pays their own spot by card','Everyone gets their own ticket by email and WhatsApp','Pickup at each hotel in your group'],O+'p6_1.jpg',kicker='Groups of 30+',photo='partyboat-1600.jpg',cta='Send us date + group size',foot='WhatsApp +1 829 962 1705 · link in bio')
# P7 que llevar ES
textcard('Qué llevar a Isla Saona',['Traje de baño ya puesto','Toalla y una muda de ropa seca','Protector solar y gafas de sol','Gorra o sombrero','Funda impermeable para el teléfono: tus propias fotos están permitidas','Nada que pagar en la recogida: todo va prepagado'],O+'p7_1.jpg',kicker='Guía rápida',photo='saona_beach_palms-1600.jpg',foot='Saona $75 · recogida en tu hotel · WhatsApp +1 829 962 1705')
