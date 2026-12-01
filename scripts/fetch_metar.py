"""Holt METAR und TAF für die Plätze rund um Sauerland/Westerwald
von aviationweather.gov und schreibt sie nach data/metar.json.
Läuft in der GitHub Action (dort gibt es kein CORS-Problem)."""
import json
import os
import urllib.request
from datetime import datetime, timezone

# zivile Plätze plus Bundeswehr-Plätze an den Rändern (Mendig, Fritzlar, Nörvenich, Büchel)
STATIONS = ["EDLW", "EDLP", "EDGS", "EDDK", "EDDL", "EDDG", "EDFH", "EDDF", "EDLE",
            "ETHM", "ETHF", "ETNN", "ETSB"]
BASE = "https://aviationweather.gov/api/data"


def get(path):
    url = f"{BASE}/{path}&ids={','.join(STATIONS)}&format=json"
    req = urllib.request.Request(url, headers={"User-Agent": "ceiling-watch"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read().decode("utf-8")
    return json.loads(body) if body.strip() else []


def main():
    metar = get("metar?hours=2")
    # nur die jeweils neueste Meldung je Platz behalten
    latest = {}
    for m in metar:
        k = m.get("icaoId")
        if k not in latest or (m.get("obsTime") or 0) > (latest[k].get("obsTime") or 0):
            latest[k] = m
    try:
        taf = get("taf?")
    except Exception:  # TAF optional
        taf = []
    out = {
        "generated": datetime.now(timezone.utc).isoformat(),
        "metar": [latest[s] for s in STATIONS if s in latest],
        "taf": taf,
    }
    os.makedirs("data", exist_ok=True)
    with open("data/metar.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print(f"{len(out['metar'])} METAR, {len(taf)} TAF gespeichert")


if __name__ == "__main__":
    main()
