# Open Data Stadt Zürich – Anwendungsfälle

Anwendungsfälle für offene Verwaltungsdaten der Stadt Zürich. Alle Daten stammen von [data.stadt-zuerich.ch](https://data.stadt-zuerich.ch) (CC0-Lizenz).

**[dongoginho.github.io](https://dongoginho.github.io/)**

## Anwendungsfälle

Erstellt mit [Claude](https://claude.ai) und dem [Zürich-Opendata-MCP](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten/open-government-data/anwendungen/anwendungen-2026/ckan-mcp-server.html). Der MCP-Server stellt Tools bereit, mit denen Claude direkt SQL-Abfragen auf die offenen Datensätze der Stadt Zürich ausführen kann.

| Anwendungsfall | Was er zeigt | Datenquelle |
|---|---|---|
| [Personenwagen](https://dongoginho.github.io/mcp-personenwagen/) | Mehrere Datensätze, verknüpft zu abgeleiteten Kennzahlen | [OD2001](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_jahr_quartier_antriebsart_rechtsform_od2001), [OD2003](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_marke_quartier_od2003) u.a. |
| [Hunde](https://dongoginho.github.io/mcp-hunde/) | Ein Datensatz, vielfältig ausgewertet und mit einer Fremdquelle angereichert | [OD1001](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundebestand_od1001), [OD1002](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundenamen_od1002) |
| [Gebäudebrüter](https://dongoginho.github.io/mcp-gebaeudebrueter/) | Geodaten, räumlich verknüpft und auf einer Karte | [Gebäudebrüter-Inventar](https://data.stadt-zuerich.ch/dataset/geo_gebaeudebrueter) |
| [Downloads](https://dongoginho.github.io/ogd-topdownloads/) | Grosse Logdateien, zu Ranglisten und Kennzahlen verdichtet | [prd_ssz_ogd_katalog_downloads](https://data.stadt-zuerich.ch/dataset/prd_ssz_ogd_katalog_downloads) |

## Projektstruktur

```
dongoginho.github.io/
├── index.html                 Landing Page
├── _config.yml                Jekyll: schliesst _update/ von der Publikation aus
├── assets/                    Gemeinsame Ressourcen
│   └── 2026_logo_mcp_server_alex.png
├── _update/                   Nur für die Pflege, nicht publiziert
│   ├── JAHRESUPDATE.md        Stand und Ablauf der Datenupdates
│   └── stand.py               Liest den Datenstand aus den data/meta.json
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
├── mcp-gebaeudebrueter/       Gebäudebrüter-Beispiel
│   ├── index.html
│   ├── data/                  Die Daten als JSON (vom Notebook erzeugt)
│   ├── _update/
│   │   ├── gebaeudebrueter_update.ipynb
│   │   └── CHANGELOG.md
│   ├── README.md
│   └── LICENSE
└── ogd-topdownloads/          Download-Zahlen des Katalogs
    ├── index.html
    ├── data/                  Die Zahlen als JSON (vom Notebook erzeugt)
    ├── _update/
    │   ├── ogd_topdownloads_update.ipynb
    │   ├── CHANGELOG.md
    │   └── cache/             Jahresdateien, reiner Cache, nicht im Git
    └── README.md
```

Der Ordnername sagt, woher die Daten kommen: `mcp-*` steht für die Seiten, die
mit dem Zürich-Opendata-MCP entstanden sind, `ogd-*` für die übrigen. Für den
Aufbau einer Seite macht das keinen Unterschied.

Jede Seite trennt zwei Dinge: **Output** (`index.html`, `data/`) ist das, was die
Nutzenden sehen; **Werkzeug** (`_update/`) ist das, was zur Pflege gehört.
Verzeichnisse mit `_`-Präfix publiziert der Jekyll-Build von GitHub Pages nicht.

## Texte auf den Seiten

Die Inhalte wachsen über die Zeit. Damit kein Text angefasst werden muss, wenn
ein Kapitel oder eine Seite dazukommt, beschreibt jede Textstelle die **Gattung**
und nicht den heutigen Bestand. Drei Stellen, drei feste Aufgaben:

| Stelle | Aufgabe | Bauform |
|---|---|---|
| Untertitel unter dem Seitentitel | Was zeigt die Seite | Dimensionen des Gegenstands, z. B. «Bestand, Zusammensetzung und Entwicklung der Hunde im Zeitverlauf» |
| Karte auf der Übersicht | Welchen Anwendungsfall führt die Seite vor | Thema, dann die Art der Datennutzung in einem Halbsatz |
| Footer | Herkunft und Werkzeug | Datensätze einzeln verlinkt, verantwortliche Stelle, Lizenz; darunter MCP-Server, Claude, Farbreferenz; darunter der Datenstand |

Daraus folgt:

- **Keine Kapitelliste im Untertitel.** Sie veraltet beim nächsten Kapitel.
- **Keine Mengenangabe** wie «drei Beispiele». Sie veraltet bei der vierten Seite.
- **Keine Jahreszahlen in den Texten.** Der Zeitraum steht in den
  Diagrammuntertiteln und im Footer und kommt dort aus `meta.json`.
- **Keine Entstehungsgeschichte im Untertitel.** MCP-Server und Claude stehen im
  Footer, auf jeder Seite gleich.
- **Seitentitel, `<title>` und Kartentitel sind identisch**, in der Form
  «<Gegenstand> der Stadt Zürich».

Eine neue Seite füllt diese drei Stellen nach demselben Muster und braucht
sonst keinen erklärenden Text.

## Technik

Alle Beispiele sind ohne Build-Tool umgesetzt: eine HTML-Datei je Seite, CSS und JS inline. Diagramme werden mit [Chart.js 4](https://www.chartjs.org/) gerendert, Karten mit [Leaflet](https://leafletjs.com/).

Alle Seiten laden ihre Zahlen aus `data/*.json`, die ein Notebook erzeugt – keine Seite fragt beim Aufruf eine API an. **Hunde** und **Personenwagen** holen ihre Jahresdaten per CKAN Datastore API, **Gebäudebrüter** das Inventar per WFS, **Downloads** die publizierten Jahresdateien eines Datensatzes. Bei Personenwagen kann der Zeitraum je Diagramm abweichen, weil die Bevölkerungsstatistik später aktualisiert wird als die Fahrzeugdaten; bei Gebäudebrütern gibt es gar kein Datenjahr, sondern ein Abfragedatum; bei Downloads reicht das laufende Jahr nur bis zum Tag, an dem die Jahresdatei erzeugt wurde, weshalb die Seite zusätzlich eine Vergleichsansicht auf gleich langem Zeitfenster hat.

Das Design orientiert sich am Erscheinungsbild von [Statistik Stadt Zürich](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten.html) mit Farben aus [zuericolors](https://github.com/StatistikStadtZuerich/zuericolors) und UI-Styling nach [zuericssstyle](https://github.com/StatistikStadtZuerich/zuericssstyle). Für die Frontend-Entwicklung wird das Claude Code `/frontend-design` Skill eingesetzt.

### UI-Features (alle Seiten)

- **Header**: Gradient (Züriblau → Dark-Blue) mit radialem Lichtakzent, Fade-Up-Animation
- **Sticky-Navigation**: Frosted-Glass-Effekt (Backdrop-Blur), Scroll-Spy mit aktiver Kapitel-Hervorhebung
- **Cards & KPIs**: Hover-Lift mit blauem Schatten, KPI-Kacheln mit Züriblau-Top-Border
- **Scroll-Reveal**: Gestaffelte Einblendanimationen beim Scrollen (IntersectionObserver)
- **Filter-Buttons**: Hover-Hintergrund, aktiver Glow-Schatten
- **Tabellen**: Hellblaue Hover-Zeilen (#eff5ff)

## Datenstand

| Seite | Zeitraum | Stichtag der Quelle | zuletzt abgefragt |
|---|---|---|---|
| `mcp-personenwagen` | 2002–2026 | 30. September | 2026-12-02 |
| `mcp-hunde` | 2014–2025 | 31. Dezember | 2026-12-01 |
| `mcp-gebaeudebrueter` | kein Datenjahr | fortgeschriebenes Inventar | 2026-12-02 |
| `ogd-topdownloads` | 2025–2026 | Tag der Dateierzeugung | 2026-12-03 |

Bei Personenwagen reichen zwei Diagramme nur bis 2025 – beide brauchen die
Bevölkerungsstatistik, die später erscheint als die Fahrzeugdaten. Jede Seite
weist ihren Stand im Footer selbst aus.

Die Tabelle oben ist eine Momentaufnahme. Verbindlich ist der Stand in den Daten
selbst, in `<seite>/data/meta.json`. Abfragen statt nachlesen:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" _update\stand.py
```

## Daten aktualisieren

Zu jeder Seite gehört ein Jupyter Notebook, das das Update vollständig und
eigenständig erledigt: Quellen auflösen, Schema prüfen, Daten laden, auf
Plausibilität prüfen, `data/*.json` schreiben. Die Prüfung bricht ab, wenn etwas
nicht stimmt – dann wird nichts geschrieben. Kein Notebook fasst `index.html` an.

| Seite | Update-Notebook | Quelle | Rhythmus |
|---|---|---|---|
| `mcp-hunde` | [`hunde_update.ipynb`](mcp-hunde/_update/hunde_update.ipynb) | CKAN Datastore API | jährlich, im Frühjahr |
| `mcp-personenwagen` | [`personenwagen_update.ipynb`](mcp-personenwagen/_update/personenwagen_update.ipynb) | CKAN Datastore API | jährlich, im Spätherbst |
| `mcp-gebaeudebrueter` | [`gebaeudebrueter_update.ipynb`](mcp-gebaeudebrueter/_update/gebaeudebrueter_update.ipynb) | WFS (GeoJSON) | wenn sich das Inventar ändert |
| `ogd-topdownloads` | [`ogd_topdownloads_update.ipynb`](ogd-topdownloads/_update/ogd_topdownloads_update.ipynb) | Jahresdateien (CSV) | jederzeit, das laufende Jahr wächst täglich |

Was jedes Notebook im Einzelnen tut und was von Hand nachzuziehen bleibt, steht im
README der jeweiligen Seite. Der Ablauf über alle Seiten steht in
[`_update/JAHRESUPDATE.md`](_update/JAHRESUPDATE.md), die Änderungen je Seite und
Lauf im jeweiligen `_update/CHANGELOG.md`.

Weil die Seiten ihre Daten per `fetch` laden, funktioniert ein
Doppelklick auf `index.html` nicht mehr. Zum lokalen Prüfen:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
```
