# Open Data Stadt Zürich – Interaktive Auswertungen

Interaktive Auswertungen auf Basis von Open Government Data der Stadt Zürich. Alle Daten stammen von [data.stadt-zuerich.ch](https://data.stadt-zuerich.ch) (CC0-Lizenz).

**[dongoginho.github.io](https://dongoginho.github.io/)**

## MCP-Server-Beispiele

Erstellt mit [Claude](https://claude.ai) und dem [Zürich-Opendata-MCP](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten/open-government-data/anwendungen/anwendungen-2026/ckan-mcp-server.html). Der MCP-Server stellt Tools bereit, mit denen Claude direkt SQL-Abfragen auf die offenen Datensätze der Stadt Zürich ausführen kann.

| Beispiel | Beschreibung | Datenquelle |
|---|---|---|
| [Personenwagen](https://dongoginho.github.io/mcp-personenwagen/) | Bestand, Treibstoffarten, Marken und Motorisierungsgrad 2002–2025 | [OD2001](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_jahr_quartier_antriebsart_rechtsform_od2001), [OD2003](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_marke_quartier_od2003) u.a. |
| [Hunde](https://dongoginho.github.io/mcp-hunde/) | Hundebestand, Rassen, Alterspyramiden und Namen 2014–2025 | [OD1001](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundebestand_od1001), [OD1002](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundenamen_od1002) |
| [Gebäudebrüter](https://dongoginho.github.io/mcp-gebaeudebrueter/) | Nistplatzstandorte mit Karte, Vogelarten nach Stadtkreis | [Gebäudebrüter-Inventar](https://data.stadt-zuerich.ch/dataset/geo_gebaeudebrueter) |

## Projektstruktur

```
dongoginho.github.io/
├── index.html                 Landing Page
├── _config.yml                Jekyll: schliesst _update/ von der Publikation aus
├── assets/                    Gemeinsame Ressourcen
│   └── 2026_logo_mcp_server_alex.png
├── _update/                   Nur für die Pflege, nicht publiziert
│   └── JAHRESUPDATE.md        Ablauf des jährlichen Datenupdates
├── mcp-personenwagen/         Personenwagen-Beispiel
│   ├── index.html
│   ├── data/                  Die Zahlen als JSON (vom Notebook erzeugt)
│   ├── _update/
│   │   ├── personenwagen_update.ipynb
│   │   └── CHANGELOG.md
│   ├── README.md
│   └── LICENSE
├── mcp-hunde/                 Hunde-Beispiel
│   ├── index.html
│   ├── data/                  Die Zahlen als JSON (vom Notebook erzeugt)
│   ├── _update/
│   │   ├── hunde_update.ipynb Jahresupdate der Daten
│   │   └── CHANGELOG.md
│   └── README.md
└── mcp-gebaeudebrueter/       Gebäudebrüter-Beispiel
    ├── index.html
    ├── datencheck.ipynb       Jupyter Notebook zur Datenprüfung
    ├── README.md
    └── LICENSE
```

Jede Seite trennt zwei Dinge: **Output** (`index.html`, `data/`) ist das, was die
Nutzenden sehen; **Werkzeug** (`_update/`) ist das, was zur Pflege gehört.
Verzeichnisse mit `_`-Präfix publiziert der Jekyll-Build von GitHub Pages nicht.

## Technik

Alle Beispiele sind ohne Build-Tool umgesetzt: eine HTML-Datei je Seite, CSS und JS inline. Diagramme werden mit [Chart.js 4](https://www.chartjs.org/) gerendert, Karten mit [Leaflet](https://leafletjs.com/).

Bei den Daten gibt es zwei Wege. **Gebäudebrüter** lädt bei jedem Seitenaufruf live per WFS von [data.stadt-zuerich.ch](https://data.stadt-zuerich.ch) und ist damit immer aktuell. **Hunde** und **Personenwagen** zeigen Jahresdaten, die sich nur einmal jährlich ändern; sie werden per CKAN Datastore API abgefragt und als `data/*.json` neben der Seite mitgeliefert. Bei Personenwagen kann der Zeitraum je Diagramm abweichen, weil die Bevölkerungsstatistik später aktualisiert wird als die Fahrzeugdaten.

Das Design orientiert sich am Erscheinungsbild von [Statistik Stadt Zürich](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten.html) mit Farben aus [zuericolors](https://github.com/StatistikStadtZuerich/zuericolors) und UI-Styling nach [zuericssstyle](https://github.com/StatistikStadtZuerich/zuericssstyle). Für die Frontend-Entwicklung wird das Claude Code `/frontend-design` Skill eingesetzt.

### UI-Features (alle Seiten)

- **Header**: Gradient (Züriblau → Dark-Blue) mit radialem Lichtakzent, Fade-Up-Animation
- **Sticky-Navigation**: Frosted-Glass-Effekt (Backdrop-Blur), Scroll-Spy mit aktiver Kapitel-Hervorhebung
- **Cards & KPIs**: Hover-Lift mit blauem Schatten, KPI-Kacheln mit Züriblau-Top-Border
- **Scroll-Reveal**: Gestaffelte Einblendanimationen beim Scrollen (IntersectionObserver)
- **Filter-Buttons**: Hover-Hintergrund, aktiver Glow-Schatten
- **Tabellen**: Hellblaue Hover-Zeilen (#eff5ff)

## Daten aktualisieren

Die Seiten zeigen Jahresdaten und werden jährlich nachgezogen. Zu jeder Seite
gehört dafür ein Jupyter Notebook, das das Update vollständig und eigenständig
erledigt: Daten laden, prüfen, nach `data/*.json` schreiben.

| Seite | Datenhaltung | Update |
|---|---|---|
| `mcp-hunde` | `data/*.json` | [`_update/hunde_update.ipynb`](mcp-hunde/_update/hunde_update.ipynb) |
| `mcp-personenwagen` | `data/*.json` | [`_update/personenwagen_update.ipynb`](mcp-personenwagen/_update/personenwagen_update.ipynb) |
| `mcp-gebaeudebrueter` | live via WFS | `datencheck.ipynb` (Prüfung) |

Der Ablauf einer Jahresrunde steht in [`_update/JAHRESUPDATE.md`](_update/JAHRESUPDATE.md),
die Änderungen je Seite im jeweiligen `_update/CHANGELOG.md`.

Weil die umgestellten Seiten ihre Daten per `fetch` laden, funktioniert ein
Doppelklick auf `index.html` nicht mehr. Zum lokalen Prüfen:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
```
