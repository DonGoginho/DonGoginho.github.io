# Hundebestand Stadt Zuerich - Interaktive Webseite

> Beispielanwendung, erstellt mit dem Zürich-Opendata-MCP, Claude und offenen Verwaltungsdaten.

**[Zur Anwendung](https://dongoginho.github.io/mcp-hunde/)**

Interaktive Webseite mit Grafiken und Tabellen zum Hundebestand der Stadt Zuerich. Alle Daten stammen ausschliesslich vom [Open-Data-Katalog der Stadt Zürich](https://data.stadt-zuerich.ch) (CC0-Lizenz, Hundekontrolle der Stadtpolizei Zürich).

## Inhalt der Webseite

Die Seite ist in Kapitel gegliedert, erreichbar ueber eine Sticky-Navigation:

### Kapitel 1 – Entwicklung des Hundebestands
- **Kennzahlen**: Aktueller Bestand, Zuwachs seit 2014, Anzahl Rassen
- **Zeitlicher Verlauf**: Hundebestand 2014-2025 als Liniendiagramm
- **Geschlechterverteilung**: Maennliche vs. weibliche Hunde im Zeitverlauf

### Kapitel 2 – Beliebteste Hunderassen
- **Top-Rassen nach Stadtkreis**: Interaktive Grafik mit Kreisauswahl (Dropdown)
- **Alterspyramiden**: 25 Kleindiagramme (5x5 Grid) fuer die beliebtesten Rassen
- **Rassentabelle**: Top 40 Rassen, sortier- und filterbar, mit Wikipedia-Links und Vorschaubildern beim Hovern

### Kapitel 3 – Beliebteste Hundenamen
- **Top 25 Huendinnen-Namen**: Sortier- und filterbare Tabelle mit Vorjahresvergleich
- **Top 25 Rueden-Namen**: Sortier- und filterbare Tabelle mit Vorjahresvergleich

## Dateien

```
mcp-hunde/
├── index.html              Die Webseite (HTML, CSS, JS inline)
├── data/                   Die Zahlen – werden vom Notebook erzeugt
│   ├── meta.json           Datenstand, Datenjahr, Kennzahlen, Quellen
│   ├── bestand.json        Jahresreihe, Total, Geschlecht
│   ├── rassen.json         Top 40 Rassen mit Vorjahreswert
│   ├── kreise.json         Top 5 Rassen je Stadtkreis im Zeitverlauf
│   ├── pyramiden.json      Altersverteilung der Top 25 Rassen
│   └── namen.json          Top 25 Namen je Geschlecht
├── _update/                Nur für die Pflege, wird nicht publiziert
│   ├── hunde_update.ipynb  Jahresupdate der Daten
│   └── CHANGELOG.md        Was sich pro Jahr geändert hat
└── README.md               Diese Datei
```

`index.html` enthält kein einziges Datum mehr – nur Markup, Styling und die
Darstellungslogik. Die Zahlen liegen in `data/*.json` (zusammen rund 17 kB) und
werden beim Seitenaufruf per `fetch` geladen.

Damit ist `git diff data/` beim Jahresupdate lesbar: es zeigt nur Zahlen, keine
Layout-Änderungen.

## Datenquellen

| Datensatz | Dataset-ID |
|---|---|
| [Hundebestand](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundebestand_od1001) | `sid_stapo_hundebestand_od1001` |
| [Hundenamen](https://data.stadt-zuerich.ch/dataset/sid_stapo_hundenamen_od1002) | `sid_stapo_hundenamen_od1002` |

Aktualisierung: jährlich (Stichtag 31. Dezember), Zeitraum: 2014 bis heute. Lizenz: CC0.

**Keine Resource-IDs in dieser Tabelle, und das mit Absicht.** Die UUID einer
Datastore-Tabelle wechselt, sobald Statistik Stadt Zürich den Datensatz neu
publiziert – beide bisher hier dokumentierten IDs antworten inzwischen mit
HTTP 404. Das Notebook löst sie bei jedem Lauf über den Datensatz-Namen auf
(`package_show`) und schreibt die aktuell verwendete ID nach `data/meta.json`.

## Daten aktualisieren

Sobald die Stadt Zürich ein neues Jahr veröffentlicht (nach dem 31. Dezember),
erledigt das Notebook `_update/hunde_update.ipynb` das komplette Update – ohne
dass dafür Code angepasst werden muss.

### Voraussetzungen

Anaconda `base` genügt; `requests` und `pandas` sind dort installiert:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m jupyter lab
```

### Ablauf

1. **Notebook öffnen** (`_update/hunde_update.ipynb`) und alle Zellen von oben
   nach unten ausführen. Es löst die Resource-IDs auf, prüft das Schema, lädt die
   Daten, prüft sie auf Plausibilität und schreibt `data/*.json`.

   Die Prüfung bricht ab, wenn etwas nicht stimmt – Jahreslücken, Sprünge über
   20 %, unsortierte Ranglisten, fehlende Kreise. Dann wird **nichts** geschrieben.

2. **Seite kontrollieren.** Die Seite lädt die JSON-Dateien per `fetch`; ein
   Doppelklick auf `index.html` funktioniert deshalb **nicht** mehr. Stattdessen
   im Repo-Wurzelordner einen lokalen Server starten:

   ```
   & "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
   ```

   Dann `http://localhost:8000/mcp-hunde/` öffnen.

3. **Diff ansehen**, Changelog ergänzen, committen – siehe Schritt 5 im Notebook
   und `../_update/JAHRESUPDATE.md`.

### Was das Notebook erzeugt

| Datei | Inhalt |
|---|---|
| `meta.json` | Datenstand, Datenjahr, Vorjahr, Startjahr, die vier Kennzahlen, Quellen inkl. verwendeter Resource-IDs |
| `bestand.json` | Jahresreihe, Gesamtbestand, Bestand nach Geschlecht |
| `rassen.json` | Top 40 Rassen mit aktuellem und Vorjahreswert |
| `kreise.json` | Top 5 Rassen je Stadtkreis als Zeitreihe |
| `pyramiden.json` | Altersverteilung nach Geschlecht für die Top 25 Rassen |
| `namen.json` | Top 25 Namen je Geschlecht mit Vorjahreswert |

Kennzahlen, Diagramm-Untertitel und Tabellenköpfe werden aus `meta.json` gesetzt.
Jahreszahlen stehen nirgends mehr im Markup.

### Was manuell nachzuziehen ist

Nur noch die beiden Wikipedia-Zuordnungen in `index.html`, falls eine **neue
Rasse** in die Top 40 aufsteigt:

- `wikiLinks` – Link auf den deutschen Wikipedia-Artikel
- `wikiMap` – englischer Artikeltitel für das Vorschaubild (oder ein Eintrag in
  `commonsQueries`, wenn der Artikel kein Seitenbild hat)

Die Rassenauswahl für die Kreisgrafik ist **nicht** mehr manuell zu pflegen: das
Notebook ermittelt je Kreis die Top 5 des aktuellen Jahres aus den Daten.

## Techstack

- Reines HTML/CSS/JS (kein Build-Tool, kein Framework)
- [Chart.js 4](https://www.chartjs.org/) via CDN fuer alle Grafiken
- Wikipedia API und Wikimedia Commons API fuer Rassenfotos
- Responsive Design (Desktop, Tablet, Mobile)
- Farbschema: [zuericolors](https://github.com/StatistikStadtZuerich/zuericolors) (Corporate Design Stadt Zuerich)

## Weitere Beispiele

Alle MCP-Server-Beispiele: [dongoginho.github.io](https://dongoginho.github.io/)
