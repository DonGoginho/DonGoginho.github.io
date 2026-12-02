# Personenwagen der Stadt Zürich

Interaktive Auswertung des Personenwagenbestands der Stadt Zürich seit 2002. Die Webseite zeigt Trends, Marken, Treibstoffarten und Motorisierungsgrad auf Basis von Open Government Data. Der angezeigte Zeitraum steht je Diagramm im Untertitel und wird beim Jahresupdate automatisch mitgezogen.

**[Live-Demo](https://dongoginho.github.io/mcp-personenwagen/)**

## Datenquellen

Resource-IDs stehen hier mit Absicht nicht: die UUID einer Datastore-Tabelle
wechselt, sobald Statistik Stadt Zürich den Datensatz neu publiziert. Das
Notebook löst sie bei jedem Lauf über den Datensatz-Namen auf und schreibt die
verwendete ID nach `data/meta.json`.

- [Bestand der Personenwagen nach Treibstoffart, Rechtsform und Stadtquartier (OD2001)](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_jahr_quartier_antriebsart_rechtsform_od2001) (Statistik Stadt Zürich, CC0)
- [Bestand der Personenwagen nach Marke und Stadtquartier (OD2003)](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_bestand_marke_quartier_od2003) (Statistik Stadt Zürich, CC0)
- [Neuzulassungen nach Treibstoffart (OD2004)](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_pw_neuzulassungen_jahr_quartier_antriebsart_rechtsform_od2004) (Statistik Stadt Zürich, CC0)
- [Motorisierungsgrad nach Stadtquartier (OD2005)](https://data.stadt-zuerich.ch/dataset/prd_ssz_fz_motorisierungsgrad_jahr_quartier_od2005) (Statistik Stadt Zürich, CC0)
- [Bevölkerung nach Alter, Herkunft und Geschlecht (OD3903)](https://data.stadt-zuerich.ch/dataset/bev_bestand_jahr_quartier_alter_herkunft_geschlecht_od3903) (Statistik Stadt Zürich, CC0)

## Inhalte

Die Kapitel folgen dem Publikationskalender der Quellen: was am aktuellsten
ist, steht oben. Die Reihen mit Bevölkerungsbezug laufen der Fahrzeugstatistik
immer nach und stehen deshalb am Schluss.

- **Kennzahlen** – vier KPI-Kacheln aus dem aktuellsten Jahr: Bestand,
  Veränderung zum Vorjahr, Anteil elektrisch im Bestand, Anteil elektrisch bei den
  Neuzulassungen. Jede Kachel nennt ihre Bezugsgrösse in einer dritten Zeile,
  damit kein Prozentwert ohne seine Basis dasteht.
- **Treibstoffart** – Bestand und Neuzulassungen nach Antriebsart (Elektro, Benzin,
  Diesel etc.), beide mit Filter nach Rechtsform der haltenden Person
- **Marken** – Top-10-Marken, Top-5-Elektromarken, grösste Gewinner und Verlierer
- **Motorisierung der Bevölkerung** – Personenwagen und Wohnbevölkerung ab 18 Jahren
  im Vergleich, Motorisierungsgrad pro 1'000 Einwohner nach Stadtkreis

## Dateien

```
mcp-personenwagen/
├── index.html                    Die Webseite (HTML, CSS, JS inline)
├── data/                         Die Zahlen – werden vom Notebook erzeugt
│   ├── meta.json                 Datenstand, Zeitraum je Reihe, Methodik, Quellen
│   ├── treibstoff.json           Bestand nach Treibstoffart und Rechtsform
│   ├── dual.json                 PW nach Rechtsform + Bevölkerung, Total und je Kreis
│   ├── motorisierung.json        Motorisierungsgrad je Kreis
│   ├── neuzulassungen.json       Neuzulassungen nach Treibstoffart und Rechtsform
│   ├── marken.json               Top-10-Marken und Übrige
│   ├── elektromarken.json        Top-5-Elektromarken
│   └── markenwandel.json         Grösste Zu- und Abnahmen
├── _update/                      Nur für die Pflege, wird nicht publiziert
│   ├── personenwagen_update.ipynb
│   └── CHANGELOG.md
└── README.md
```

`index.html` enthält keine Zahlen mehr – nur Markup, Styling und die
Darstellungslogik. Die Daten liegen in `data/*.json` (zusammen rund 22 kB) und
werden beim Seitenaufruf per `fetch` geladen. Damit zeigt `git diff data/` beim
Jahresupdate nur Zahlen, keine Layout-Änderungen.

## Technik

- Eine HTML-Datei je Seite (CSS + JS inline), keine Build-Tools
- [Chart.js 4](https://www.chartjs.org/) für Diagramme
- Daten via CKAN Datastore SQL API, vorberechnet nach `data/*.json`

## Daten aktualisieren

`_update/personenwagen_update.ipynb` erledigt das komplette Update. Anaconda
`base` genügt:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m jupyter lab
```

Alle Zellen von oben nach unten ausführen. Das Notebook löst die Resource-IDs
auf, prüft die Schemas, lädt die Daten, prüft sie auf Plausibilität und schreibt
`data/*.json`. Die Prüfung bricht ab, wenn etwas nicht stimmt – dann wird nichts
geschrieben.

Zum Kontrollieren im Browser braucht es einen lokalen Server, weil die Seite ihre
Daten per `fetch` lädt:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
```

Dann `http://localhost:8000/mcp-personenwagen/` öffnen. Ablauf einer Jahresrunde:
[`../_update/JAHRESUPDATE.md`](../_update/JAHRESUPDATE.md).

### Zwei Dinge, die man wissen muss

**Die Diagramme enden nicht alle im selben Jahr.** Die vier
Personenwagen-Datensätze werden vor der Bevölkerungsstatistik aktualisiert. Wo
Bevölkerungszahlen gebraucht werden – Dual-Axis und Motorisierungsgrad – endet
die Reihe deshalb ein Jahr früher. Jede JSON-Datei trägt ihren eigenen
Jahresvektor, der Footer benennt den Unterschied. Weil der Nachlauf
strukturell ist – Stichtag 30. September gegen 31. Dezember – stehen diese
beiden Diagramme im letzten Kapitel, statt die Seite zu eröffnen.

**Der Motorisierungsgrad ist selbst berechnet.** OD2005 publiziert ihn nur pro
Quartier, die Seite zeigt ihn pro Kreis. Das Notebook rechnet

```
Motorisierungsgrad(Kreis) = Σ Personenwagen(Kreis) / Σ Wohnbevölkerung(Kreis) × 1000
```

und vergleicht dieselbe Formel auf Quartierebene mit den publizierten Werten.
Die Abweichung liegt bei rund 1 % und wird bei jedem Lauf ausgewiesen; über 2 %
bricht das Notebook ab.

### Was manuell nachzuziehen ist

Nur die Liste reiner Elektromarken (`ELEKTRO_MARKEN` in der Konfigurationszelle).
OD2003 enthält keine Treibstoffart, diese Zuordnung lässt sich nicht aus den
Daten ableiten. Kommt eine neue reine E-Marke dazu, hier ergänzen – die
Schreibweise ist egal. Das Notebook warnt, wenn ein Eintrag im Datensatz nicht
vorkommt.

Alles andere zieht sich selbst nach: Top-10-Marken, Top-5-Elektromarken,
Kreis-Buttons, Achsenmaxima, Jahreszahlen in Untertiteln und Tabellenköpfen.

## Entstehung

Diese Webseite wurde mit Hilfe des [Zürich-Opendata-MCP](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten/open-government-data/anwendungen/anwendungen-2026/ckan-mcp-server.html) und [Claude](https://claude.ai) erstellt.

## Weitere Beispiele

Weitere MCP-Server-Beispiele: [dongoginho.github.io](https://dongoginho.github.io/)
