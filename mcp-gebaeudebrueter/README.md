# Gebäudebrüter der Stadt Zürich

Interaktive Auswertung der Nistplatzstandorte von Gebäudebrütern in der Stadt Zürich. Die Webseite zeigt Karte, Diagramme und Tabellen auf Basis von Open Government Data.

**[Live-Demo](https://dongoginho.github.io/mcp-gebaeudebrueter/)**

## Datenquellen

- [Gebäudebrüter – Inventar Nistplatzstandorte](https://data.stadt-zuerich.ch/dataset/geo_gebaeudebrueter) (Grün Stadt Zürich, CC0) — [Metadaten (geocat.ch)](https://www.geocat.ch/geonetwork/srv/ger/catalog.search#/metadata/0bd44405-438a-81ea-103a-d8a244a4f34f/formatters/xsl-view?root=div&view=advanced)
- [Stadtkreise](https://data.stadt-zuerich.ch/dataset/geo_stadtkreise) (Stadt Zürich, CC0)

Beide Datensätze werden per WFS (Web Feature Service) als GeoJSON geholt –
nicht von der Seite, sondern vom Update-Notebook. Die Seite lädt fertige
`data/*.json`.

## Inhalte

- **Hintergrund** – Einführung zum Gebäudebrüter-Inventar mit Referenzen zu [Grün Stadt Zürich](https://www.stadt-zuerich.ch/de/umwelt-und-energie/natur/naturschutz-und-stadtoekologie/kartierungen-und-inventare.html), [Orniplan AG](https://orniplan.ch) und dem [Gebäudebrüter-Inventar](https://www.stadt-zuerich.ch/de/planen-und-bauen/bauberatung-und-dienstleistungen/bauberatung/gruenraeume-freiraeume/gebaeudebrueter-und-schutz-vor-vogelschlag/gebaeudebrueter-inventar.html)
- **Kennzahlen** – KPI-Kacheln (Anzahl Standorte, verschiedene Arteinträge,
  häufigste Art, KSO-Objekte)
- **Karte** – Interaktive Leaflet-Karte mit Vogelarten-Filter, Stadtkreis-Grenzen und Top-20-Strassen-Tabelle
- **Vogelarten** – Balkendiagramm nach Vogelart und Stacked Bar nach Stadtkreis (Spatial Join)

## Dateien

```
mcp-gebaeudebrueter/
├── index.html                    Die Seite (CSS + JS inline)
├── data/                         Die Daten (vom Notebook erzeugt)
│   ├── meta.json                 Abfragedatum, Kennzahlen, Methodik, Quellen
│   ├── standorte.json            3626 Standorte, eine Zeile je Standort
│   ├── arten.json                Standorte je Vogelart
│   ├── kreise.json               Vogelart × Stadtkreis
│   ├── strassen.json             Top-20-Strassen samt Kartenausschnitt
│   └── stadtkreise.json          Umrisse für die Karte, vereinfacht
└── _update/                      Nur für die Pflege, nicht publiziert
    ├── gebaeudebrueter_update.ipynb
    └── CHANGELOG.md
```

## Daten aktualisieren

Anders als die beiden anderen Seiten hat diese kein Datenjahr. Das Inventar ist
eine Erhebung, die fortgeschrieben wird – Grün Stadt Zürich hat sie 2023–2025
durch die Orniplan AG aufnehmen lassen. Ein Update ist deshalb fällig, wenn sich
das Inventar geändert hat, nicht zu einem festen Termin. `meta.json` trägt das
Abfragedatum, kein Jahr.

`_update/gebaeudebrueter_update.ipynb` erledigt das Update vollständig: WFS
abfragen, Zentroide und Stadtkreise berechnen, prüfen, `data/*.json` schreiben.
Abhängigkeiten: `requests`, `pandas`, `shapely` (alle in Anaconda `base`).

Der Lauf vergleicht sich mit dem bestehenden `data/meta.json`, nicht mit
Erwartungswerten im Code. Das alte `datencheck.ipynb` hatte `REFERENZ =
{'total': 863}` eingetragen, während das Inventar längst bei 3626 Standorten
stand – niemandem aufgefallen, weil das Notebook nie wieder lief.

Weil die Seite ihre Daten per `fetch` lädt, funktioniert ein Doppelklick auf
`index.html` nicht. Zum Prüfen aus dem Repo-Wurzelordner:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
```

## Zwei Dinge, die man wissen muss

**«Verschiedene Arteinträge» sind nicht Arten.** Das Feld `vogelarten` enthält
Kombinationen wie `"Mauersegler, Segler sp."`. Die Kennzahl zählt verschiedene
Einträge – aktuell 53 –, nicht verschiedene Arten; genannt werden über alle
Einträge hinweg 16 verschiedene Dinge, darunter «andere Vogelart» und
«unbekannte Art». In den Diagrammen gilt nur ein Eintrag, der genau einer
Hauptart entspricht, als diese Art; jede Kombination fällt unter «Übrige».

**Die Stadtkreis-Umrisse sind vereinfacht.** Für die Karte auf rund 5 m
reduziert, das macht aus 475 kB etwa 62 kB. Der Punkt-in-Polygon-Join im
Notebook rechnet mit den vollen Polygonen.

## Technik

- Einzelne HTML-Datei (CSS + JS inline), keine Build-Tools
- [Chart.js 4](https://www.chartjs.org/) für Diagramme
- [Leaflet 1.9](https://leafletjs.com/) für die Karte
- Die Seite rechnet nichts aus Geometrien: Zentroide und Stadtkreis-Zuordnung
  stehen in den Daten. Vorher lud sie dafür 2.6 MB WFS bei jedem Aufruf und
  rechnete beides im Browser; jetzt sind es 331 kB statische Dateien.

## Entstehung

Diese Webseite wurde mit Hilfe des [Zürich-Opendata-MCP](https://www.stadt-zuerich.ch/de/politik-und-verwaltung/statistik-und-daten/open-government-data/anwendungen/anwendungen-2026/ckan-mcp-server.html) und [Claude](https://claude.ai) erstellt.

## Weitere Beispiele

Weitere MCP-Server-Beispiele: [dongoginho.github.io](https://dongoginho.github.io/)
