"""Ubica en el mapa los puntos de recogida del operador (data/pickups.json) a partir de resultados de geocodificación
(Photon/Nominatim, guardados en data/geo-raw.json) y escribe data/pickup-geo.json solo con coincidencias SEGURAS:
el nombre del resultado debe coincidir con el del punto (≥ 80 % de palabras clave) y caer en la zona correcta.
Los que no coinciden NO se usan: un cliente cerca solo de esos queda en REVISAR (lo confirma una persona)."""
import json, os, re, unicodedata, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
STOP = {"hotel", "hotels", "resort", "resorts", "spa", "the", "by", "and", "&", "de", "del", "la", "el", "los", "las", "y", "all", "inclusive", "suites", "suite", "cancun", "beach", "playa", "riviera", "maya", "carmen", "mexico", "adults", "only", "club", "&amp;"}
# zona del operador → caja aproximada (lat_min, lat_max, lon_min, lon_max)
BOX = {"cancun": (21.0, 21.25, -86.95, -86.73), "zona hotelera": (21.03, 21.17, -86.80, -86.73), "playa mujeres": (21.2, 21.32, -86.85, -86.78),
       "costa mujeres": (21.2, 21.35, -86.85, -86.77), "puerto morelos": (20.78, 20.95, -86.95, -86.85), "playa del carmen": (20.58, 20.72, -87.13, -87.0),
       "playacar": (20.58, 20.64, -87.1, -87.06)}


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return [w for w in re.findall(r"[a-z0-9]+", s) if w not in STOP and len(w) > 1]


def score(a, b):
    A, B = set(norm(a)), set(norm(b))
    if not A or not B:
        return 0
    return len(A & B) / max(len(A), len(B))


def inbox(z, lat, lon):
    b = BOX.get(z.lower())
    if not b:
        return 19.9 <= lat <= 21.6 and -87.8 <= lon <= -86.5
    return b[0] <= lat <= b[1] and b[2] <= lon <= b[3]


def main():
    raw = json.load(open(os.path.join(ROOT, "data", "geo-raw.json"), encoding="utf-8"))
    import port_app as PA
    rows = json.load(open(os.path.join(ROOT, "data", "pickups.json"), encoding="utf-8"))
    times = {r["name"]: [PA.ampm(r["times"][d]) if r.get("times") and r["times"].get(d) else "" for d in PA.DEPS] for r in rows}
    out, miss, seen = [], [], set()
    for rec in raw:
        n = rec["name"]
        if n in seen or not any(times.get(n, [])):
            continue
        best = None
        for r in rec.get("res", []):
            sc = score(n, r.get("n", ""))
            if sc >= 0.8 and inbox(rec["zone"], r["lat"], r["lon"]):
                if not best or sc > best[0]:
                    best = (sc, r)
        if best:
            seen.add(n)
            out.append([PA.title(n), round(best[1]["lat"], 6), round(best[1]["lon"], 6), times[n], best[1]["n"]])
        else:
            miss.append(n)
    json.dump([o[:4] for o in out], open(os.path.join(ROOT, "data", "pickup-geo.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump({"ubicados": [[o[0], o[4], o[1], o[2]] for o in out], "sin_ubicar": sorted(set(miss) - seen)}, open(os.path.join(ROOT, "data", "pickup-geo-report.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    print("ubicados", len(out), "sin ubicar", len(set(miss) - seen))


if __name__ == "__main__":
    main()
