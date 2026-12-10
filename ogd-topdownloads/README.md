# Downloads im Open-Data-Katalog der Stadt Zürich

Welche Dateien und Datensätze von [data.stadt-zuerich.ch](https://data.stadt-zuerich.ch)
am häufigsten heruntergeladen werden, wie stark sich die Nachfrage auf wenige
Dateien konzentriert und womit die Daten geholt werden.

**[dongoginho.github.io/ogd-topdownloads/](https://dongoginho.github.io/ogd-topdownloads/)**

Die Seite ist die einzige im Repo, die den Katalog nicht als Quelle benutzt,
sondern als Gegenstand: ausgewertet wird die Nachfrage nach den offenen Daten
selbst.

## Inhalt

| Kapitel | was |
|---|---|
| Kennzahlen | Abrufe, Abrufe pro Tag, nachgefragte Pfade und Datensätze, Clients |
| Rangliste | stärkste Dateien oder Datensätze, sortierbar und durchsuchbar |
| Konzentration | kumulierter Anteil nach Rang der Datei, logarithmische x-Achse |
| Verlauf | Abrufe pro Monat, dazu Dateiformat und Namensraum |
| Clients | die 50 stärksten User-Agents mit Abrufen, Datensätzen und Tagen, sortierbar |
| Methodik | was die Kennzahlen aussagen und was nicht |

Über der Seite steht eine Jahresauswahl; sie gilt für alle Kapitel. Neben den
einzelnen Jahren gibt es die Ansicht **Vergleich**, die alle Jahre auf dem
längsten gemeinsamen Zeitfenster gegenüberstellt.

## Zwei Ansichten, und warum es sie braucht

Die Jahresdatei des laufenden Jahres endet am Tag ihrer Erzeugung, nicht am
31. Dezember. Ein Vergleich der Jahresansichten würde deshalb elf Monate gegen
zwölf stellen.

| Ansicht | Zeitraum | wofür |
|---|---|---|
| Einzeljahr | der ganze von der Jahresdatei abgedeckte Zeitraum | Was in diesem Jahr passiert ist |
| Vergleich | 1. Januar bis zum letzten Tag, den **alle** Jahre abdecken | Wachstum |

In der Vergleichsansicht sind die Werte eines abgeschlossenen Jahres kleiner als
in seiner Jahresansicht, weil am Ende Tage fehlen. Das ist kein Fehler.

## Struktur

```
index.html                       Die Seite (HTML, CSS, JS inline, keine Build-Tools)
data/
├── meta.json                    Abfragedatum, Jahre, Fenster, Kennzahlen, Methodik, Quelle
├── jahre.json                   je Jahr der ganze abgedeckte Zeitraum
├── fenster.json                 je Jahr das gemeinsame Vergleichsfenster
└── vergleich.json               Vereinigung der Spitzengruppen, eine Spalte je Jahr
_update/                         Nicht publiziert
├── ogd_topdownloads_update.ipynb  Das Datenupdate, vollständig
├── CHANGELOG.md                 was sich je Lauf geändert hat
└── cache/                       Jahresdateien, reiner Cache, nicht im Git
```

Die Seite enthält **keine Daten** und rechnet nur Anteile und Veränderungen aus
fertigen Summen. Geladen werden rund 90 kB; die Jahresdateien dahinter sind
mehrere hundert MB.

## Daten aktualisieren

`_update/ogd_topdownloads_update.ipynb` öffnen und durchlaufen lassen. Das
Notebook erledigt alles: Jahresdateien holen, Spalten und Abdeckung prüfen, beide
Ansichten rechnen, Plausibilität prüfen, `data/*.json` schreiben. Es fasst
`index.html` nicht an.

Ein neues Jahr erscheint **von selbst** als zusätzlicher Jahreschip, sobald der
Katalog die Jahresdatei anbietet. Auch das Vergleichsfenster verschiebt sich
selbst. Im Code ist kein Datenjahr eingetragen.

Was von Hand bleibt: im Browser kontrollieren, Diff ansehen, Changelog ergänzen,
committen. Schritt 5 im Notebook sagt, worauf zu schauen ist. Der Ablauf über
alle Seiten steht in [`../_update/JAHRESUPDATE.md`](../_update/JAHRESUPDATE.md).

### Der Cache

Die Jahresdateien sind 250 bis 350 MB gross und liegen in `_update/cache/`, das
eine eigene `.gitignore` ausschliesst. Der Ordner kann jederzeit gelöscht werden.
Zwei Umgebungsvariablen steuern die Beschaffung:

| Variable | Wirkung |
|---|---|
| `OGD_DOWNLOADS_CACHE=<ordner>` | die Jahresdateien liegen woanders |
| `OGD_DOWNLOADS_NUR_CACHE=1` | nichts herunterladen, nur den Cache nutzen |

Das zweite ist nützlich, wenn nur Text oder Gestaltung geändert wird: dann läuft
der Lauf ohne Netz und ohne Wartezeit.

## Zur Datenquelle

Verwendet werden die publizierten Jahresdateien
`ogd_katalog_downloads_<Jahr>.csv` des Datensatzes
[prd_ssz_ogd_katalog_downloads](https://data.stadt-zuerich.ch/dataset/prd_ssz_ogd_katalog_downloads),
nicht der CKAN-Datastore desselben Datensatzes: der hinkte beim Umstellen zwei
Wochen nach (18. November gegenüber 2. Dezember in der Jahresdatei).

**Die Kennzahl ist eine Abholfrequenz, keine Beliebtheit.** `hit_count` zählt
HTTP-Requests auf einen Download-Pfad, je Tag, Ressource und User-Agent – keine
Personen und keine Sessions. Ein Dienst, der stündlich pollt, erzeugt 24 Abrufe
pro Tag. Die weiteren Vorbehalte stehen auf der Seite unter «Methodik» und in
`data/meta.json` unter `methodik`.

## Technik

Eine HTML-Datei, CSS und JS inline, Diagramme mit
[Chart.js 4](https://www.chartjs.org/). Farben nach
[zuericolors](https://github.com/StatistikStadtZuerich/zuericolors): die
Serienfarbe hängt am Jahr und nicht am Rang, damit bestehende Jahre ihre Farbe
behalten, wenn ein Jahr dazukommt. Bis sechs Jahre `qual6`, darüber `qual12`.

Weil die Seite ihre Daten per `fetch` lädt, funktioniert ein Doppelklick auf
`index.html` nicht. Zum lokalen Prüfen im Repo-Wurzelordner:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
```

Dann `http://localhost:8000/ogd-topdownloads/` öffnen.

## Lizenz

Daten: [Open Government Data der Stadt Zürich](https://data.stadt-zuerich.ch),
CC0. Verantwortlich für den Datensatz: Statistik Stadt Zürich,
Präsidialdepartement.
