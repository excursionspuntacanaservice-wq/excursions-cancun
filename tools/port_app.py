#!/usr/bin/env python3
"""Copia app.js / ui.js / style.css de la web de Punta Cana y los adapta a Cancún.

Uso: python3 tools/port_app.py /ruta/a/excursions-web
- Ningún hook de Make ni número de WhatsApp de Punta Cana pasa a Cancún: salen de cfg.js (window.EIM_CFG).
- Hoteles y horas de recogida salen de data/pickups.json (API del operador, producción).
"""
import json, os, re, sys, unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "excursionspuntacanaservice-wq", "excursions-web")

SKIP = re.compile(r"pendiente|custom_meeting|llegan directo|oficina|aeropuerto|airport|oxxo|chedraui|plaza kokai|fuente malecon|terminal|ado ", re.I)
ZONE = {  # zona de la API -> nombre visible
    "Cancun": "Cancún", "Zona Hotelera Cancun": "Cancún Hotel Zone", "Cancun Centro": "Cancún downtown",
    "Playa Mujeres": "Playa Mujeres", "Costa Mujeres": "Costa Mujeres", "Puerto Morelos": "Puerto Morelos",
    "Playa Del Carmen": "Playa del Carmen", "Playacar": "Playacar", "Riviera Kantenah": "Riviera Maya (Kantenah)",
    "Riviera Maya": "Riviera Maya", "Riviera Puerto Aventuras": "Puerto Aventuras", "Riviera Tulum": "Tulum",
}
DEPS = ["08:30", "10:00", "11:30", "13:00", "14:30"]
DEP_DOCK = ["Punta Norte", "Las Perlas", "Punta Norte", "Las Perlas", "Punta Norte"]


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def ampm(t):
    h, m = map(int, t.split(":"))
    return f"{(h - 1) % 12 + 1}:{m:02d} {'AM' if h < 12 else 'PM'}"


def title(n):
    n = re.sub(r"\s+", " ", n).strip()
    return n


def hotels():
    rows = json.load(open(os.path.join(ROOT, "data", "pickups.json"), encoding="utf-8"))
    out, seen = [], set()
    for r in rows:
        if not r.get("times") or not any(r["times"].values()) or SKIP.search(r["name"]):
            continue
        k = norm(r["name"])
        if not k or k in seen:
            continue
        seen.add(k)
        out.append((title(r["name"]), ZONE.get(r["zone"], r["zone"]), k, [ampm(r["times"][d]) if r["times"].get(d) else "" for d in DEPS]))
    return out


def sub(s, old, new, count=1):
    n = s.count(old)
    assert n >= 1 and (count == 0 or n == count), f"{old[:60]!r}: {n}"
    return s.replace(old, new)


def port_app(s, hs):
    # 1) hooks y WhatsApp desde cfg.js (nunca los de Punta Cana)
    s, n = re.subn(r"var HOOK = '[^']*', LEAD_HOOK = '[^']*', WA = '[^']*', S = ",
                   "var CFG = window.EIM_CFG || {}, HOOK = CFG.checkout || '', LEAD_HOOK = CFG.lead || '', WA = CFG.whatsapp || '', S = ", s)
    assert n == 1
    s, n = re.subn(r"var WA_HOOK = '[^']*'", "var WA_HOOK = CFG.walog || ''", s); assert n == 1
    s, n = re.subn(r"var HALF_HOOK = '[^']*'", "var HALF_HOOK = CFG.half || ''", s); assert n == 1
    s = sub(s, "if (window.fetch) fetch(WA_HOOK,", "if (window.fetch && WA_HOOK) fetch(WA_HOOK,", 2)
    s = sub(s, "if (window.fetch) fetch(HALF_HOOK,", "if (window.fetch && HALF_HOOK) fetch(HALF_HOOK,")
    s = sub(s, "      pay.disabled = true; pay.textContent = T.opening;",
            "      if (!HOOK) { msg.textContent = X(L, 'La reserva en línea abre muy pronto. Escríbenos a ' + (CFG.email || '') + ' y te apartamos el lugar.', 'Online booking opens very soon. Email ' + (CFG.email || '') + ' and we will hold your spot.'); msg.hidden = false; ev('book_soon'); return; }\n      pay.disabled = true; pay.textContent = T.opening;")
    s = sub(s, "  'use strict';\n", "  'use strict';\n  if (!(window.EIM_CFG || {}).whatsapp) document.documentElement.classList.add('no-wa');\n")
    # 2) dominio, hora local de Cancún (UTC-5) y textos de zona horaria
    s = s.replace("excursionspuntacana.net", "excursionscancun.net")
    s = sub(s, "Date.now() - 4 * 3600 * 1000", "Date.now() - 5 * 3600 * 1000", 2)
    s = s.replace("hora de Punta Cana", "hora de Cancún").replace("Punta Cana time", "Cancún time").replace("heure de Punta Cana", "heure de Cancún")
    s = s.replace("horário de Punta Cana", "horário de Cancún").replace("Ortszeit Punta Cana", "Ortszeit Cancún").replace("ora di Punta Cana", "ora di Cancún").replace("czasu Punta Cana", "czasu Cancún")
    s = s.replace("'es-DO'", "'es-MX'")
    s = s.replace("Petromovil Las Canas del Este", "por confirmar")
    # 3) hoteles de Cancún (autocompletar) y horas por salida
    i = s.index("  var HOTELS = ["); j = s.index("];", i) + 2
    s = s[:i] + "  var HOTELS = " + json.dumps([[n, z] for n, z, _, _ in hs], ensure_ascii=False) + ";" + s[j:]
    pk = json.dumps([[k] + t for _, _, k, t in hs], ensure_ascii=False)
    s = sub(s, "  var PK_GROUP = {", f"  PK.im = {pk};\n  var PK_GROUP = {{ 'isla-mujeres': 'im', ")
    labs_en = [f"{ampm(d)} · {k}" for d, k in zip(DEPS, DEP_DOCK)]
    s = sub(s, "  var PK_SHIFTS = {\n", "  var PK_SHIFTS = {\n    im: { en: " + json.dumps(labs_en) + ", es: " + json.dumps(labs_en) + ", pm: [false, false, false, true, true] },\n")
    # horas ya vienen con AM/PM; la salida va en el valor de recogida
    s = sub(s, "    var pm = g === 'isl' ? false : PK_SHIFTS[g].pm[i];\n    var out = t + (pm ? ' PM' : ' AM');",
            "    var pm = g === 'isl' ? false : PK_SHIFTS[g].pm[i];\n    var out = g === 'im' ? t : t + (pm ? ' PM' : ' AM');")
    s = sub(s, "      if (grp === 'bg') return", "      if (grp === 'im') return pkMode() === 'hotel' ? hv0 + ' · Salida ' + PK_SHIFTS.im.en[shiftIdx | 0] : nearVal();\n      if (grp === 'bg') return")
    # 4) sin WhatsApp todavía en Cancún: la confirmación de recogida y los errores apuntan al correo
    s = sub(s, "X(L, ' (te lo confirmamos por WhatsApp el día antes)', ' (we confirm on WhatsApp the day before)')",
            "(WA ? X(L, ' (te lo confirmamos por WhatsApp el día antes)', ' (we confirm on WhatsApp the day before)') : X(L, ' (te lo confirmamos por correo el día antes)', ' (we confirm it by email the day before)'))")
    s = sub(s, "X(L, 'Te confirmamos la hora de recogida por WhatsApp.', 'We confirm your pickup time on WhatsApp.')",
            "(WA ? X(L, 'Te confirmamos la hora de recogida por WhatsApp.', 'We confirm your pickup time on WhatsApp.') : X(L, 'Te confirmamos la hora de recogida por correo.', 'We confirm your pickup time by email.'))", 2)
    s = sub(s, "X(L, '. Te la confirmamos por WhatsApp el día antes.', '. We confirm it on WhatsApp the day before.')",
            "(WA ? X(L, '. Te la confirmamos por WhatsApp el día antes.', '. We confirm it on WhatsApp the day before.') : X(L, '. Te la confirmamos por correo el día antes.', '. We confirm it by email the day before.'))")
    s = sub(s, "Message us on WhatsApp (link below) and we'll send you a secure payment link right away.", "Email us at info@excursionscancun.net and we'll send you a secure payment link right away.")
    s = sub(s, "Escríbenos por WhatsApp (enlace abajo) y te enviamos el link de pago seguro al momento.", "Escríbenos a info@excursionscancun.net y te enviamos el link de pago seguro al momento.")
    s = sub(s, "Try again in a minute or message us on WhatsApp.", "Try again in a minute or email info@excursionscancun.net.")
    s = sub(s, "Inténtalo en un minuto o escríbenos por WhatsApp.", "Inténtalo en un minuto o escríbenos a info@excursionscancun.net.")
    # 5) textos del formulario en FR/PT/DE/IT/PL (páginas de tools/i18n.py); S de Punta Cana solo trae en/es
    sx = json.load(open(os.path.join(ROOT, "tools", "app_s_i18n.json"), encoding="utf-8"))
    s = sub(s, "  var PL = lg(document.documentElement.lang);\n",
            "  (function (x) { for (var l in x) S[l] = x[l]; })(" + json.dumps(sx, ensure_ascii=False) + ");\n  var PL = lg(document.documentElement.lang);\n")
    s = sub(s, "var L = lg(form.dataset.lang), T = S[L];", "var L = lg(form.dataset.lang), T = S[L] || S.en;")
    # 7) página de gracias de Cancún (gracias.html) y referencia de reserva de Cancún
    s = s.replace("/thanks\\.html$/.test(location.pathname)", "/(thanks|gracias)\\.html$/.test(location.pathname)")
    s = s.replace("/^EPC-[0-9]{12}-[0-9]{1,3}$/", "/^[A-Z]{2,4}-[0-9A-Z]{4,16}(-[0-9]{1,3})?$/")
    # 6) Airbnb/casa: punto del operador más cercano a la dirección del cliente (tools/near.js, data/pickup-geo.json)
    s = sub(s, "    function sunset() {", open(os.path.join(ROOT, "tools", "near.js"), encoding="utf-8").read() + "    function sunset() {")
    s = sub(s, "function curTime() { return grp && pkMode() === 'hotel'", "function curTime() { if (grp === 'im' && pkMode() !== 'hotel') return nearRes && nearRes.ok ? nearRes.top[0].t[shiftIdx | 0] : ''; return grp && pkMode() === 'hotel'")
    s = sub(s, "shiftIdx = +r.value; showTime(); refresh();", "shiftIdx = +r.value; showTime(); if (form._nearShow) form._nearShow(); refresh();")
    for bad in ["hook.us2.make.com", "18299621705", "AW-18525941849"]:
        assert bad not in s.replace("AW-18525941849/' + label", ""), bad
    return s


def main():
    hs = hotels()
    app = port_app(open(os.path.join(PC, "app.js"), encoding="utf-8").read(), hs)
    head = "/* Excursions Cancún — lógica de reserva portada de Punta Cana con tools/port_app.py. No editar a mano. */\n"
    open(os.path.join(ROOT, "app.js"), "w", encoding="utf-8").write(head + app)
    open(os.path.join(ROOT, "ui.js"), "w", encoding="utf-8").write(open(os.path.join(PC, "ui.js"), encoding="utf-8").read())
    css = open(os.path.join(PC, "style.css"), encoding="utf-8").read()
    css += "\n.no-wa a[href*=\"wa.me/\"],.no-wa .qk-wa,.no-wa .mbar-wa,.no-wa .faq-ask .btn-wa{display:none!important}\n"
    css += "@media (min-width:860px){.ftr-in{grid-template-columns:1.4fr 1fr 1fr 1fr}}\n"
    css += ".page{padding-block:28px 48px}.page h1{font-size:clamp(34px,5vw,52px);margin:0 0 8px}.page h2{font-size:clamp(22px,2.6vw,28px);margin:28px 0 8px}.page td,.page th{overflow-wrap:anywhere;white-space:normal!important}.kv table{min-width:0}\n"
    css += ".page ul{list-style:disc;padding-left:1.3em;margin:.6em 0 1em}.page li{margin:.4em 0}.page ul.hlc,.page ul.bk-notes{list-style:none;padding-left:0}\n"
    open(os.path.join(ROOT, "style.css"), "w", encoding="utf-8").write(css)
    json.dump([[n, z, t] for n, z, _, t in hs], open(os.path.join(ROOT, "data", "hotels-web.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print("hoteles", len(hs))


if __name__ == "__main__":
    main()
