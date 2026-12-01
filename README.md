# Ceiling Watch


Wolkenbasis Sauerland, Siegerland & Westerwald.
Dashboard für die Lagebeurteilung der Wolkenuntergrenzen über Hochsauerland, Siegerland und Westerwald.

## Datenquellen

| Bereich | Quelle | Wie |
|---|---|---|
| Modell-Matrix (12 h) | DWD ICON-D2 über Open-Meteo | live im Browser |
| Bergstationen | DWD-Beobachtungen über Bright Sky | live im Browser |
| METAR/TAF | aviationweather.gov | GitHub Action alle 15 min → `data/metar.json` |
| Windy Cloud base | Windy-Embed (ECMWF) | iframe |
| Webcams, pc_met | Links | – |

METARs kommen über die Action, weil aviationweather.gov keinen Abruf direkt aus dem Browser zulässt (fehlende CORS-Header).

## Einrichten (wie beim Tankpunkt-Finder)

1. Neues Repo anlegen und alle Dateien hochladen, auch den Ordner `.github/workflows`.
2. Settings → Pages → Branch `main`, Ordner `/ (root)`.
3. Settings → Actions → General → Workflow permissions auf **Read and write** stellen.
4. Actions → „METAR aktualisieren“ → **Run workflow** (einmal von Hand, danach läuft es alle 15 min).

Hinweise: GitHub startet geplante Workflows oft mit einigen Minuten Verspätung. In inaktiven öffentlichen Repos werden sie nach 60 Tagen pausiert, dann unter Actions wieder aktivieren.

## Anpassen

Im `<script>` von `index.html`:
- `PTS`: Kammpunkte für die Matrix (Name, Koordinaten, Geländehöhe in m)
- `OBS`: Koordinaten der DWD-Stationen
- `RED`, `AMB`: Reserve-Schwellen in ft

In `scripts/fetch_metar.py`: `STATIONS` für die METAR-Plätze.

Hilfsmittel zur Lagebeurteilung, ersetzt kein offizielles Flugwetterbriefing.
