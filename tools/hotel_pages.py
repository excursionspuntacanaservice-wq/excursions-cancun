#!/usr/bin/env python3
"""19-dic: una página por HOTEL EXACTO para todos los hoteles reales de la lista de recogidas del operador (como PC #346).

ChatGPT/Perplexity/Bing eligen la página que tiene hotel + hora de recogida + precio en el título. Antes solo 43 hoteles
(build.TOP) tenían página; el resto solo salía en la tabla de recogida. Aquí se decide cuáles más reciben página.

FUENTE DE LA HORA: data/pickups.json (API de producción del operador, hora exacta por hotel y salida), limpiado por
tools/port_app.py a data/hotels-web.json. NUNCA se inventa ni se calcula una hora: si el hotel no tiene hora para la salida
de 8:30 AM en pickups.json, no tiene página.

Cada punto de recogida de hotels-web.json que no está en build.TOP tiene que estar en DISPLAY (recibe página, con su nombre
visible) o en EXCLUDE (con el motivo). Si el operador añade un punto nuevo, --check falla hasta decidir.

Uso:  python3 tools/hotel_pages.py --check   (CI: títulos con hora + precio y horas iguales a pickups.json)
"""
import glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))

STREET = re.compile(r"^(av\.? ?10|5ta) con ", re.I)  # esquinas de calle de Playa del Carmen (no son hoteles)

EXCLUDE = {
    # no son hoteles: comercios, plazas, glorietas, bancos, clubes de playa
    "Centro Maya (starbucks)": "comercio", "Coco Bongo": "comercio", "Fonda Argentina Pdc": "restaurante", "Magic Express": "comercio",
    "Plaza Antigua": "plaza", "Scotiabank Constituyentes": "banco", "Subway Puerto Aventuras": "comercio", "Plaza Playacar": "plaza",
    "Bahia Principe Glorieta Del Caballito": "glorieta", "Ammaris Beach Club": "club de playa",
    # condominios / apartamentos / residencias genéricas
    "Ocean View Aparment": "apartamento genérico", "Condominios Brisas": "condominio", "Salvia Condominios": "condominio",
    "The Elements Condominios": "condominio", "Gran Coral Residencial": "residencial", "The Beach Residence/mia Bahia Petempich": "residencial",
    # "pluma" = caseta de entrada; duplica al hotel o no es un hotel identificable
    "H10 Ocean Maya Royal Pluma": "duplicado (pluma de Ocean Maya Royal)", "Ocean Riviera Paradise Pluma": "duplicado (pluma de Ocean Riviera Paradise)",
    "Secrets Capri Pluma": "duplicado (pluma de Secrets Capri)", "Princess Pluma": "pluma genérica Princess", "Marea Azul Pluma": "pluma de condominio",
    "Suites Brisas Pluma": "pluma de condominio", "Villas Las Cupulas Pluma": "pluma de condominio",
    # duplicados del mismo hotel con otro nombre en la lista del operador
    "Cancun Plaza": "duplicado de BSEA Cancún Plaza", "The Westin Regina": "duplicado de The Westin Resort & Spa Cancún (misma hora)",
    "Palladium Costa Travel Club": "duplicado (club de Grand Palladium Costa Mujeres)", "Hard Rock (aventuras Palace)": "duplicado (Hard Rock Riviera Maya, nombre viejo)",
    "Royal Lagoon": "posible duplicado de Grand Royal Lagoon", "Oasis Riviera Maya (tulum)": "posible duplicado de Oasis Tulum",
    # nombre ambiguo o no identificable como hotel
    "Holiday Inn": "ambiguo (varios Holiday Inn en Cancún)", "Green 16": "no identificable", "Tu Mirada Al Mar": "no identificable",
    "Hotel Hm": "no identificable", "Hotel Mvngata": "no identificable", "Vr Club (pavo Real)": "no identificable",
}

DISPLAY = {  # nombre en la API del operador -> nombre visible
    # Cancún (Zona Hotelera y centro)
    "Melia Casa Maya": "Casa Maya Cancún", "Dos Playas": "Dos Playas Cancún", "Sunset Marina": "Sunset Marina Resort Cancún", "Secrets Mirabel Cancun Resort": "Secrets Mirabel Cancún",  # hora del operador desde el 28-dic
    "Riu Ventura": "Riu Ventura", "Aloft Cancun": "Aloft Cancún", "Aquamarina Beach": "Aquamarina Beach Cancún", "Ava Resort Cancun": "AVA Resort Cancún",
    "Bay View Grand Porto Fino": "Bay View Grand Portofino Cancún", "Beach Scape": "BeachScape Kin Ha Cancún", "Bel Air Collection Cancun": "Bel Air Collection Cancún",
    "Bellevue Beach Paradise": "Bellevue Beach Paradise Cancún", "Bsea Cancun Plaza": "BSEA Cancún Plaza", "Calypso": "Calypso Hotel Cancún",
    "Cancun Bay Resorts": "Cancún Bay Resort", "Canopy Cancun": "Canopy Cancún", "Carisa Y Palma": "Carisa y Palma Cancún", "Casa Turquesa": "Casa Turquesa Cancún",
    "City Express Cancun": "City Express Cancún", "Club Regina": "Club Regina Cancún", "Crown Paradise Club": "Crown Paradise Club Cancún",
    "Cyan Hotel And Spa": "Cyan Cancún Resort & Spa", "Emporio Cancun": "Emporio Cancún", "Fiesta Americana Coral Beach": "Grand Fiesta Americana Coral Beach Cancún",
    "Fiesta Americana Villas Cancun": "Fiesta Americana Villas Cancún", "Flamingo Cancun": "Flamingo Cancún Resort", "Four Points By Sheraton": "Four Points by Sheraton Cancún",
    "Golden Parnasus": "Golden Parnassus Cancún", "Gr Caribe Cancun": "GR Caribe Cancún", "Gr Solaris Cancun": "GR Solaris Cancún", "Grand City Hotel": "Grand City Hotel Cancún",
    "Grand Royal Lagoon": "Grand Royal Lagoon Cancún", "Hampton Inn By Hilton": "Hampton Inn by Hilton Cancún", "Hilton Mar Caribe": "Hilton Cancún Mar Caribe",
    "Hotel Adhara Cancun": "Adhara Cancún", "Hotel Boutique Casa Maraf": "Casa Maraf Hotel Boutique Cancún", "Hotel Terra Caribe": "Terra Caribe Cancún",
    "Hotel Xbalanque": "Xbalamqué Cancún", "Ibis Cancun": "ibis Cancún", "Imperial Laguna": "Imperial Laguna Cancún", "Imperial Las Perlas": "Imperial Las Perlas Cancún",
    "Krystal Altitude Grand Punta Cancun": "Krystal Grand Cancún", "Krystal Urban": "Krystal Urban Cancún", "Laguna Suites": "Laguna Suites Cancún",
    "Mayafair": "Mayafair Cancún", "Me Cancun By Melia": "ME Cancún by Meliá", "Mondrian Residence Cancun //vivid Hyatt Grand Island": "Grand Island Cancún",
    "Now Emerald Cancun Resort Y Spa": "Now Emerald Cancún", "Nyx Cancun": "NYX Cancún", "Oasis Grand Caribbean": "Oasis Grand Caribbean Cancún",
    "Oasis Grand Sens": "Grand Oasis Sens Cancún", "Oasis Smart": "Oasis Smart Cancún", "Oasis Urban": "Oasis Urban Cancún",
    "Occidental Costa Cancun": "Occidental Costa Cancún", "Occidental Tucancun Beach": "Occidental Tucancún", "Ocean Dream": "Ocean Dream Cancún",
    "Ocean Spa": "Ocean Spa Hotel Cancún", "Ocean View Cancun //holiday Inn Arenas": "Ocean View Cancún Arenas", "Oleo Cancun Playa": "Oleo Cancún Playa",
    "Omni Cancun// Wyndham Grand": "Wyndham Grand Cancún", "Park Royal Cancun // Golden Cancun": "Park Royal Beach Cancún", "Real Inn Cancun": "Real Inn Cancún",
    "Residence By Marriot Cancun": "Residence Inn by Marriott Cancún", "Royal Islander": "The Royal Islander Cancún", "Royal Sands": "The Royal Sands Cancún",
    "Royal Sunset": "The Royal Sunset Cancún", "Sunset Royal": "Sunset Royal Beach Resort Cancún", "Sandos Cancun": "Sandos Cancún",
    "Seadust // Great Parnassus": "Seadust Cancún", "Selina Cancun Hotel Zone": "Selina Cancún Hotel Zone", "Selina Centro": "Selina Cancún Downtown",
    "Senor Frogs Hostel // Mayan Monkey": "Mayan Monkey Cancún", "Solymar": "Solymar Cancún Beach Resort", "Sotavento": "Sotavento Hotel Cancún",
    "Suites Sina": "Suites Sina Cancún", "The Ritz Carlton// Kempinski Hotel Cancun": "Kempinski Hotel Cancún", "The Royal Cancun": "The Royal Cancún",
    "The Westin Cancun": "The Westin Resort & Spa Cancún", "Villas Marlin": "Villas Marlin Cancún", "Wyndham Garden Cancun (quinta Inn)": "Wyndham Garden Cancún",
    # Playa Mujeres / Costa Mujeres / Puerto Juárez
    "Majestic Mirage Costa Mujeres": "Majestic Mirage Costa Mujeres", "All Ritmo (pto. Juarez)": "All Ritmo Cancún", "Beloved/amada Playa Mujeres": "Beloved Playa Mujeres",
    "Catalonia Costa Mujeres": "Catalonia Costa Mujeres", "Dreams Vista //hyatt Vivid Cancun": "Dreams Vista Cancún", "Excellence Coral Playa Mujeres": "Excellence Coral Playa Mujeres",
    "Hotel Garza Blanca": "Garza Blanca Resort Cancún", "Palladium Costa Trs": "TRS Coral Hotel Costa Mujeres", "Riu Latino Costa": "Riu Latino Costa Mujeres",
    "Sls Playa Mujeres": "SLS Playa Mujeres", "Villas Del Palmar": "Villa del Palmar Cancún",
    # Puerto Morelos
    "Azul Sensatori (bahia Petempich)": "Azul Beach Resort Riviera Cancún", "Breathless Riviera// Secrets Riviera": "Breathless Riviera Cancún",
    "Desire Resorts (petempich)": "Desire Riviera Maya Resort", "Desire Riviera Maya Pearl (pto Morelos)": "Desire Riviera Maya Pearl",
    "Dreams Jade//now Jade": "Dreams Jade Riviera Cancún", "Dreams Natura Resort And Spa": "Dreams Natura Resort & Spa",
    "Dreams Pto Morelos (antes Hyatt Ziva Riviera)": "Dreams Puerto Morelos", "Dreams Riviera": "Dreams Riviera Cancún",
    "Dreams Sapphire// Now Sapphire": "Dreams Sapphire Riviera Cancún", "Excellence Riviera": "Excellence Riviera Cancún",
    "Grand Residence Riviera Cancun": "Grand Residences Riviera Cancún", "Hacienda Morelos": "Hacienda Morelos Puerto Morelos", "Haven Riviera Cancun": "Haven Riviera Cancún",
    "Hilton Cancun (riv)": "Hilton Cancún All-Inclusive", "Hotel Gota Del Sal": "Gota de Sal Puerto Morelos", "Hotel Sensira": "Sensira Resort & Spa Riviera Maya",
    "Marina El Cid": "El Cid Marina Beach Puerto Morelos", "Ocean Coral & Turquesa": "Ocean Coral & Turquesa", "Royalton Riviera": "Royalton Riviera Cancún",
    "The Fives Oceanfront Pto. Morelos": "The Fives Oceanfront Puerto Morelos", "Ventus At Marina El Cid": "Ventus at Marina El Cid",
    "Zoetry Paraiso De La Bonita": "Zoetry Paraíso de la Bonita",
    # Playa del Carmen y Playacar
    "Aldea Thai": "Aldea Thai Playa del Carmen", "City Express Pdc": "City Express Playa del Carmen", "City Express Suites Pdc": "City Express Suites Playa del Carmen",
    "Fiesta Inn Playa": "Fiesta Inn Playa del Carmen", "Grand Coral Maya": "Grand Coral Maya Playa del Carmen", "Hilton P.d.c / Vivid Playa Del Carmen": "Hilton Playa del Carmen",
    "Holiday Inn Playa Del Carmen": "Holiday Inn Playa del Carmen", "Hotel Adventura Mexicana": "Aventura Mexicana Playa del Carmen", "Hyatt Vivid Pdc": "Hyatt Vivid Playa del Carmen",
    "Mahekal": "Mahekal Beach Resort", "One Playa Del Carmen": "One Playa del Carmen", "Playacar Palace": "Playacar Palace",
    "Porto Real // Wyndham Alltra Pdc": "Wyndham Alltra Playa del Carmen", "Pueblito Escondido": "Pueblito Escondido Playa del Carmen",
    "Reef Coco Beach / Reef Cocobay": "The Reef Coco Beach", "The Fives Downtown Hotel & Residences": "The Fives Downtown Playa del Carmen",
    "The Reef 28": "The Reef 28 Playa del Carmen", "The Yucatan Resort Playa Del Carmen": "The Yucatan Resort Playa del Carmen", "Viceroy": "Viceroy Riviera Maya",
    "Wyndham Garden Pdc": "Wyndham Garden Playa del Carmen",
    "Allegro Playacar": "Allegro Playacar", "Hacienda Vista Real// Eurostar": "Hacienda Vista Real Playacar", "Iberostar Quetzal": "Iberostar Quetzal Playacar",
    "Iberostar Tucan": "Iberostar Tucán Playacar", "Reef Playacar": "The Reef Playacar", "Riu Lupita": "Riu Lupita", "Riu Palace Mexico": "Riu Palace Mexico",
    "Riu Palace Riviera Maya": "Riu Palace Riviera Maya", "Riu Playacar": "Riu Playacar", "Riu Tequila": "Riu Tequila", "Riu Yucatan": "Riu Yucatán",
    "Royal Hideaway": "Royal Hideaway Playacar", "Sandos Playacar": "Sandos Playacar", "Viva Azteca": "Viva Azteca Playacar", "Viva Wyndham Maya": "Viva Maya by Wyndham",
    # Mayakoba, Playa del Carmen norte y Puerto Aventuras (zona "Puerto Aventuras" del operador)
    "Blue Bay Grand Esmeralda": "Blue Bay Grand Esmeralda", "Blue Diamond": "Blue Diamond Riviera Maya", "Catalonia Playa Maroma": "Catalonia Playa Maroma",
    "Fairmont Mayakoba": "Fairmont Mayakoba", "Generation Riviera": "Generations Riviera Maya", "Gran Velas": "Grand Velas Riviera Maya",
    "Haciendas Tres Rios": "Hacienda Tres Ríos", "Iberostar Paraiso Beach": "Iberostar Paraíso Beach", "Iberostar Paraiso Del Mar": "Iberostar Paraíso del Mar",
    "Iberostar Paraiso Grand (joia)": "Iberostar Grand Paraíso", "Iberostar Paraiso Lindo": "Iberostar Paraíso Lindo", "Iberostar Paraiso Maya": "Iberostar Paraíso Maya",
    "Le Reve": "Le Rêve Hotel & Spa", "Maya Coba Banyan Tree": "Banyan Tree Mayakoba", "Mayakoba Andaz": "Andaz Mayakoba", "Mayan Palace Lobby Central": "Mayan Palace Riviera Maya",
    "Nickelodeon Hotel": "Nickelodeon Hotels & Resorts Riviera Maya", "Ocean Maya Royal H10": "Ocean Maya Royale", "Ocean Riviera Paradise": "Ocean Riviera Paradise",
    "Paradisus Esmeralda": "Paradisus Playa del Carmen Esmeralda", "Paradisus La Perla": "Paradisus Playa del Carmen La Perla", "Petite Laffite": "Petit Lafitte",
    "Princess Riviera": "Grand Riviera Princess", "Princess Sunset": "Grand Sunset Princess", "Princess Yucatan": "Platinum Yucatán Princess",
    "Rosewood Mayacoba": "Rosewood Mayakoba", "Royal Haciendas": "The Royal Haciendas", "Sandos Caracol Nature Resort": "Sandos Caracol Eco Resort",
    "Secrets Capri// Hyatt Zilara Riviera Maya": "Hyatt Zilara Riviera Maya", "Secrets Maroma Beach": "Secrets Maroma Beach", "Secrets Moxche //corasol": "Secrets Moxché Playa del Carmen",
    "Senses Riviera Maya By Artisan": "Senses Riviera Maya by Artisan", "The Fives Beach (coca Cola)": "The Fives Beach Hotel", "Valentin Imperial": "Valentin Imperial Riviera Maya",
    # Riviera Maya (Kantenah, Xcaret, Akumal) y Tulum
    "Barcelo Maya Beach": "Barceló Maya Beach", "Barcelo Maya Caribe": "Barceló Maya Caribe", "Barcelo Maya Colonial": "Barceló Maya Colonial",
    "Barcelo Maya Palace": "Barceló Maya Palace", "Barcelo Maya Riviera Adultos": "Barceló Maya Riviera", "Barcelo Maya Tropical": "Barceló Maya Tropical",
    "Catalonia Riviera Maya": "Catalonia Riviera Maya", "Catalonia Royal Tulum": "Catalonia Royal Tulum", "Catalonia Yucatan": "Catalonia Yucatán Beach",
    "Dreams Puerto Aventuras": "Dreams Puerto Aventuras", "Flamenco Xcaret // Occidental Xcaret": "Occidental at Xcaret Destination",
    "Hard Rock Riviera Lobby Heaven (azul)": "Heaven at Hard Rock Riviera Maya", "Hard Rock Riviera Maya Hacienda (rojo)": "Hard Rock Hotel Riviera Maya",
    "Hotel Xcaret Arte": "Hotel Xcaret Arte", "Hotel Xcaret Mexico": "Hotel Xcaret México", "Omni Pto. Aventuras": "Omni Puerto Aventuras",
    "Serenity Eco Luxury": "Serenity Eco Luxury Tented Camp",
    "Akumal Bay Beach Resort": "Akumal Bay Beach Resort", "Bahia Principe Akumal": "Bahia Principe Akumal", "Bahia Principe Coba": "Bahia Principe Cobá",
    "Bahia Principe Sian Kaan": "Bahia Principe Sian Ka'an", "Bahia Principe Tulum": "Bahia Principe Tulum", "Oasis Tulum": "Oasis Tulum",
    "Palladium Colonial": "Grand Palladium Colonial", "Secrets Akumal": "Secrets Akumal Riviera Maya", "Sirenis": "Sirenis Riviera Maya",
    "Sunscape Akumal": "Sunscape Akumal", "Unico Riviera Maya": "UNICO 20°87° Riviera Maya",
    "Dreams Tulum": "Dreams Tulum", "Hotel Conrad Tulum": "Conrad Tulum Riviera Maya",
}


def ampm(t):
    h, m = map(int, t.split(":"))
    return f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}"


def web_hotels():
    return json.load(open(os.path.join(ROOT, "data", "hotels-web.json"), encoding="utf-8"))


def new_pages(top):
    """(nombre API, nombre visible) de los hoteles nuevos, en el orden de hotels-web.json. Falla si hay un punto sin decidir."""
    done = {a.lower() for a, _ in top}
    out, undecided = [], []
    for n, z, tm in web_hotels():
        if n.lower() in done or n in EXCLUDE or STREET.match(n):
            continue
        if n not in DISPLAY:
            undecided.append(n)
            continue
        if tm and tm[0]:  # sin hora para la salida de 8:30 no hay página (nunca se inventa)
            out.append((n, DISPLAY[n]))
    if undecided:
        raise SystemExit("puntos de recogida sin decidir (añadir a DISPLAY o EXCLUDE en tools/hotel_pages.py): " + ", ".join(undecided))
    return out


T_ = r"(?P<t>\d{1,2}:\d{2} [AP]M)"
TITLE_MAX = 65  # 21-dic: aviso de Bing "título demasiado largo". Se usa el primer patrón que cabe; el último es el más corto.
TITLE = {  # idioma -> (prefijo del archivo, patrones del título de más completo a más corto; todos llevan hotel, hora y precio)
    "": ("isla-mujeres-catamaran-from-", [r"^(?P<h>.+) Excursions: Isla Mujeres Catamaran, pickup " + T_ + r", \$99$", r"^(?P<h>.+) Excursions: Isla Mujeres, pickup " + T_ + r", \$99$", r"^(?P<h>.+) Excursions: Isla Mujeres " + T_ + r", \$99$", r"^(?P<h>.+): Isla Mujeres, pickup " + T_ + r", \$99$"]),
    "es/": ("catamaran-isla-mujeres-desde-", [r"^Catamarán a Isla Mujeres desde (?P<h>.+): recogida " + T_ + r", \$99$", r"^Isla Mujeres desde (?P<h>.+): recogida " + T_ + r", \$99$", r"^(?P<h>.+): Isla Mujeres, recogida " + T_ + r", \$99$"]),
    "fr/": ("isla-mujeres-catamaran-from-", [r"^Catamaran pour Isla Mujeres depuis (?P<h>.+) : prise en charge " + T_ + r", 99 \$$", r"^Isla Mujeres depuis (?P<h>.+) : prise en charge " + T_ + r", 99 \$$", r"^(?P<h>.+) : Isla Mujeres, prise en charge " + T_ + r", 99 \$$", r"^(?P<h>.+) : Isla Mujeres, ramassage " + T_ + r", 99 \$$"]),
    "pt/": ("isla-mujeres-catamaran-from-", [r"^Catamarã a Isla Mujeres saindo do (?P<h>.+): busca " + T_ + r", US\$ 99$", r"^Isla Mujeres saindo do (?P<h>.+): busca " + T_ + r", US\$ 99$", r"^(?P<h>.+): Isla Mujeres, busca " + T_ + r", US\$ 99$"]),
    "de/": ("isla-mujeres-catamaran-from-", [r"^Katamaran nach Isla Mujeres ab (?P<h>.+): Abholung " + T_ + r", 99 \$$", r"^Isla Mujeres ab (?P<h>.+): Abholung " + T_ + r", 99 \$$", r"^(?P<h>.+): Isla Mujeres, Abholung " + T_ + r", 99 \$$"]),
    "it/": ("isla-mujeres-catamaran-from-", [r"^Catamarano a Isla Mujeres da (?P<h>.+): ritiro " + T_ + r", 99 \$$", r"^Isla Mujeres da (?P<h>.+): ritiro " + T_ + r", 99 \$$", r"^(?P<h>.+): Isla Mujeres, ritiro " + T_ + r", 99 \$$"]),
    "pl/": ("isla-mujeres-catamaran-from-", [r"^Katamaran na Isla Mujeres z (?P<h>.+): odbiór " + T_ + r", 99 \$$", r"^Isla Mujeres z (?P<h>.+): odbiór " + T_ + r", 99 \$$", r"^(?P<h>.+): Isla Mujeres, odbiór " + T_ + r", 99 \$$"]),
}


def tmatch(rxs, tt):
    """(match, es_el_patrón_más_corto) del primer patrón que coincide."""
    for i, rx in enumerate(rxs):
        m = re.match(rx, tt)
        if m:
            return m, i == len(rxs) - 1
    return None, False


def check():
    import html as H
    import build as B
    src = {}  # nombre API -> hora 8:30 directa de pickups.json (no de hotels-web.json)
    for r in json.load(open(os.path.join(ROOT, "data", "pickups.json"), encoding="utf-8")):
        src.setdefault(re.sub(r"\s+", " ", r["name"]).strip().lower(), r.get("times", {}).get("08:30"))
    allh = list(B.TOP) + new_pages(B.TOP)
    exp = {}
    for a, disp in allh:
        t = src.get(a.lower())
        if t:
            exp[B.slug(disp)] = (disp, ampm(t))
    if len({B.slug(d) for _, d in allh}) != len(allh):
        raise SystemExit("FALLA: dos hoteles con el mismo slug")
    bad, n = [], 0
    over = 0
    for d, (pre, rxs) in TITLE.items():
        files = {os.path.basename(f)[len(pre):-5]: f for f in glob.glob(os.path.join(ROOT, d + pre + "*.html"))}
        for s, (disp, t) in exp.items():
            f = files.get(s)
            if not f:
                bad.append(f"{d}{pre}{s}.html: falta la página"); continue
            page = open(f, encoding="utf-8").read()
            m = re.search(r"<title>([^<]*)</title>", page)
            tt = H.unescape(m.group(1)) if m else ""
            mm, last = tmatch(rxs, tt)
            n += 1
            if mm and len(tt) > TITLE_MAX:
                over += 1
                if not last:
                    bad.append(f"{d}{pre}{s}.html: título de {len(tt)} caracteres y existe un patrón más corto: {tt!r}")
            if mm and (mm.group("h") != disp or f'alt=""' in page):
                bad.append(f"{d}{pre}{s}.html: " + ("imagen sin alt" if 'alt=""' in page else f"hotel del título {mm.group('h')!r} ≠ {disp!r}"))
            if not mm:
                bad.append(f"{d}{pre}{s}.html: título sin hora + precio: {tt!r}")
            elif mm.group("t") != t:
                bad.append(f"{d}{pre}{s}.html: hora {mm.group('t')} ≠ fuente {t} (data/pickups.json, salida 8:30)")
            if "AggregateRating" in page or '"Review"' in page:
                bad.append(f"{d}{pre}{s}.html: reseñas en schema")
            if '"TouristTrip"' not in page or '"Offer"' not in page:
                bad.append(f"{d}{pre}{s}.html: falta TouristTrip/Offer")
            if 'name="robots" content="noindex' in page:
                bad.append(f"{d}{pre}{s}.html: noindex")
        # cualquier otra página de hotel con hora en el título debe tener una hora de la fuente
        for s, f in files.items():
            if s in exp:
                continue
            tt = H.unescape((re.search(r"<title>([^<]*)</title>", open(f, encoding="utf-8").read()) or [None, ""])[1])
            if tmatch(rxs, tt)[0]:
                bad.append(f"{d}{pre}{s}.html: hora en el título sin hotel en la fuente")
    sm = open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8").read()
    llms = open(os.path.join(ROOT, "llms.txt"), encoding="utf-8").read()
    for s, (disp, t) in exp.items():
        for d, (pre, _) in TITLE.items():
            if f"https://excursionscancun.net/{d}{pre}{s}.html<" not in sm:
                bad.append(f"{d}{pre}{s}.html fuera del sitemap")
        if f"isla-mujeres-catamaran-from-{s}.html" not in llms:
            bad.append(f"{s}: falta en llms.txt")
    for d in ("", "es/"):
        pk = open(os.path.join(ROOT, d + B.H["en" if d == "" else "es"]["pick_page"]), encoding="utf-8").read()
        for s in exp:
            if f'{TITLE[d][0]}{s}.html"' not in pk:
                bad.append(f"{d}página de recogida no enlaza a {s}")
    if bad:
        print(f"FALLA ({len(bad)}):", *bad[:40], sep="\n  ")
        sys.exit(1)
    print(f"OK hotel exacto: {len(exp)} hoteles × 7 idiomas = {n} títulos con hora (de data/pickups.json) + $99, {n - over} de {n} ≤ {TITLE_MAX} caracteres, imágenes con alt; sitemap, llms.txt y recogida enlazan a todos")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
    else:
        import build as B
        nw = new_pages(B.TOP)
        print(len(nw), "hoteles nuevos")
        for a, d in nw:
            print(" ", d, "←", a)
