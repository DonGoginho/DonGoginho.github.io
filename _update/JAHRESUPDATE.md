# Datenupdate – Stand und Ablauf

Wie die Daten der Seiten nachgezogen werden, was dabei automatisch läuft und
was von Hand bleibt. Dieses Dokument wird **nicht publiziert** (siehe
[Grundsatz](#grundsatz-output-und-werkzeug-getrennt)).

Der Dateiname ist historisch: nicht jede Seite hat einen Jahresrhythmus.
Gebäudebrüter hat gar kein Datenjahr, und die Download-Zahlen wachsen täglich.

## Aktueller Stand

| Seite | Zeitraum | Abfrage | Leitzahl | Stichtag der Quelle |
|---|---|---|---|---|
| `mcp-personenwagen` | 2002–2026 | 2026-12-02 | 132'345 Personenwagen | 30. September |
| `mcp-hunde` | 2014–2025 | 2026-12-01 | 10'091 Hunde | 31. Dezember |
| `mcp-gebaeudebrueter` | kein Datenjahr | 2026-12-02 | 3'626 Nistplatzstandorte | fortgeschriebenes Inventar |
| `ogd-topdownloads` | 2025–2026 | 2026-12-03 | 2'865'532 Abrufe 2026 | Tag der Dateierzeugung |

Bei `mcp-personenwagen` reichen zwei Diagramme nur bis **2025**: die
Doppelachsen-Grafik und der Motorisierungsgrad, beide brauchen die
Bevölkerungsstatistik OD3903 mit Stichtag 31. Dezember. Das ist kein Fehler,
sondern der Publikationskalender – siehe
[Reihenfolge](#reihenfolge-einer-runde).

Diese Tabelle ist eine Momentaufnahme. Verlässlich ist sie nur in den Daten
selbst, in `<seite>/data/meta.json` unter `stand` und `jahre`/`datenjahr`.
Abfragen statt nachlesen:

```
& "$env:LOCALAPPDATA\anaconda3\python.exe" _update\stand.py
```

Das liest alle `meta.json` und gibt Zeitraum, Abfragedatum und Leitzahl aus.
Gefunden wird jeder Ordner mit einer `index.html`, unabhängig vom Namenspräfix.
Weicht die Ausgabe von der Tabelle oben ab, gilt die Ausgabe.

## Grundsatz: Output und Werkzeug getrennt

| | wo | wer sieht es |
|---|---|---|
| **Output** | `index.html`, `data/*.json` | die Nutzenden der Webseite |
| **Werkzeug** | `_update/` | wer ins Repo schaut |

Verzeichnisse mit `_`-Präfix werden vom Jekyll-Build von GitHub Pages nicht in die
publizierte Seite kopiert. Deshalb liegen Notebooks und Changelogs in `_update/`.

**Kein `.nojekyll` anlegen** – das würde den Jekyll-Build abschalten und alles roh
ausliefern, auch `_update/`. `_config.yml` im Repo-Wurzelordner nennt den Ausschluss
zusätzlich explizit.

Das trennt Output von Werkzeug, **nicht** öffentlich von privat: das Repo ist
öffentlich, die Notebooks sind auf github.com lesbar. In `_update/` gehört
deshalb nichts, was nicht öffentlich sein darf – keine Zugangsdaten, keine
Personendaten, keine internen Notizen.

Nach einem Deploy einmal kontrollieren, dass der Ausschluss greift:

```
curl -o /dev/null -w "%{http_code}\n" https://dongoginho.github.io/mcp-hunde/_update/hunde_update.ipynb
```

Erwartet wird **404**. Kommt 200, greift der Ausschluss nicht – dann die
Jekyll-Einstellungen im Repo prüfen.

## Wie ein Update funktioniert

Alle Seiten folgen demselben Muster. Jede Seite hat ein Notebook in
`_update/`, das das Update **vollständig und eigenständig** erledigt: es braucht
weder Claude noch ein weiteres Skript. Das Notebook fasst `index.html` nie an –
es schreibt ausschliesslich `data/*.json`.

| Seite | Notebook | schreibt |
|---|---|---|
| `mcp-hunde` | `_update/hunde_update.ipynb` | 6 Dateien |
| `mcp-personenwagen` | `_update/personenwagen_update.ipynb` | 8 Dateien |
| `mcp-gebaeudebrueter` | `_update/gebaeudebrueter_update.ipynb` | 6 Dateien |
| `ogd-topdownloads` | `_update/ogd_topdownloads_update.ipynb` | 4 Dateien |

### Was das Notebook macht

**Konfiguration.** Oben stehen alle Stellschrauben als Konstanten: wie viele
Zeilen eine Tabelle hat, wie viele Reihen ein Diagramm, welche Kategorien
zusammengefasst werden. Wer die Seite inhaltlich ändern will, ändert hier und
lässt neu laufen. `finde_projekt()` findet den Projektordner, egal von wo das
Notebook gestartet wird.

**Schritt 1 – Quellen anbinden.** Bei den beiden CKAN-Seiten werden die
Resource-UUIDs bei jedem Lauf über den Datensatz-Namen aufgelöst
(`package_show`), nie festgeschrieben; danach prüft das Notebook, dass die
erwarteten Spalten noch da sind. Fehlt eine, bricht es ab, statt stillschweigend
leere Reihen zu schreiben. Bei Gebäudebrütern gibt es keine UUID und kein
Datastore-Schema – dort holt Schritt 1 den WFS und prüft stattdessen, dass die
Antwort nicht an `MAX_FEATURES` abgeschnitten ist.

**Schritt 2 – Daten laden und aufbereiten.** Eine Funktion je Diagramm. Die
beiden CKAN-Seiten aggregieren per SQL in der Quelle und laden nie Rohzeilen,
die sie anschliessend selbst summieren müssten. Gebäudebrüter kann das nicht –
WFS liefert die Rohfeatures –, dort rechnet das Notebook Zentroide, Stadtkreise
und Aggregate selbst. Ein `pandas`-Überblick zeigt danach, was angekommen ist.

**Schritt 3 – Plausibilität prüfen.** Der Kern. Jede Prüfung ist entweder **hart**
(Abbruch) oder **weich** (Warnung, Lauf geht weiter):

| Seite | Prüfungen | davon Warnungen |
|---|---|---|
| `mcp-hunde` | 21 | 5 |
| `mcp-personenwagen` | 25 | 8 |
| `mcp-gebaeudebrueter` | 16 | 5 |
| `ogd-topdownloads` | 24 | 4 |

Geprüft wird in allen drei Notebooks dasselbe Raster: lückenlose Jahresreihen,
gleiche Länge aller Reihen eines Diagramms, Teilsummen gegen die Gesamtsumme,
Wertebereiche, Sortierung der Ranglisten, 12 Stadtkreise, keine leeren
Bezeichnungen. **Bricht Schritt 3 ab, nicht weiterschreiben**, sondern die Ursache
klären – entweder hat sich die Quelle geändert oder das Notebook ist falsch.

**Schritt 4 – Schreiben.** Erst wenn die Prüfung durch ist. Das JSON ist
absichtlich lesbar formatiert: eine Zeile je Jahr, je Rasse, je Standort. So
zeigt `git diff` nachher Zahlen und nicht eine einzige geänderte Zeile.
`meta.json` trägt das Abfragedatum, den Zeitraum, die Kennzahlen für die
KPI-Kacheln, die Methodik abgeleiteter Werte und die Quellenangaben mit
`metadata_modified`.

### Was von Hand bleibt

1. **Im Browser kontrollieren.** Die Seiten laden ihre Daten per `fetch`; ein
   Doppelklick auf `index.html` funktioniert nicht. Im Repo-Wurzelordner:

   ```
   & "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
   ```

   Dann `http://localhost:8000/<seite>/` öffnen. Zu prüfen: KPI-Kacheln gefüllt
   (nicht `–`), Datenstand im Footer, Tabellen und Diagramme vorhanden,
   Jahreszahlen in den Tabellenköpfen korrekt, Konsole (F12) ohne Fehler.

   **Hart neu laden** (Ctrl+Shift+R). Der Browser hält die alten `data/*.json` im
   Cache; ohne das sieht man die alten Zahlen und sucht den Fehler am falschen
   Ort.

2. **Diff ansehen.** Zeigt nur Zahlen, kein Markup:

   ```
   git diff --stat <seite>/data/
   git diff <seite>/data/meta.json
   ```

3. **Changelog ergänzen.** `<seite>/_update/CHANGELOG.md`: neues Datenjahr,
   Auffälligkeiten, Warnungen aus der Prüfung. Das Diff zeigt, *was* sich geändert
   hat – der Changelog, *warum*.

4. **Committen.** Ein Commit pro Seite, Pfade immer explizit:

   ```
   git add <seite>/data <seite>/_update
   git diff --cached --name-only
   git commit -m "data(<seite>): Jahresupdate <jahr>"
   ```

## Die Seiten im Einzelnen

### `mcp-personenwagen`

Fünf Quellen über die CKAN Datastore API:

| Datensatz | wofür |
|---|---|
| OD2001 `…pw_bestand_jahr_quartier_antriebsart_rechtsform…` | Bestand nach Treibstoffart, Doppelachsen-Grafik, Motorisierungsgrad |
| OD2003 `…pw_bestand_marke_quartier…` | Marken, Elektromarken, Markenwandel |
| OD2004 `…pw_neuzulassungen_jahr_quartier_antriebsart_rechtsform…` | Neuzulassungen |
| OD2005 `…motorisierungsgrad_jahr_quartier…` | Gegenprobe zum selbst berechneten Motorisierungsgrad |
| OD3903 `bev_bestand_jahr_quartier_alter_herkunft_geschlecht…` | Wohnbevölkerung für beide Pro-Kopf-Grössen |

Schreibt `treibstoff`, `neuzulassungen`, `dual`, `motorisierung`, `marken`,
`elektromarken`, `markenwandel`, `meta`.

Besonderheiten:

- **Jeder Datensatz bringt seinen eigenen Zeitraum mit.** Schritt 1 fragt ihn ab
  (`jahresbereich`), statt ein Jahr vorzugeben. Wo zwei Quellen zusammenkommen,
  rechnet `schnittmenge()` – deshalb enden Doppelachsen-Grafik und
  Motorisierungsgrad ein Jahr früher. Jede JSON-Datei trägt ihren eigenen
  `jahre`-Vektor; die Seite liest die Jahreszahlen daraus und hat keine im
  Markup.
- **Ein Schritt mehr: eine Gegenprobe.** Nur hier gibt es sie, deshalb ist das
  Schreiben Schritt 5 und nicht Schritt 4.
  Der Motorisierungsgrad je Stadtkreis ist selbst berechnet, weil OD2005 ihn nur
  je Quartier publiziert. Das Notebook rechnet die amtlichen Quartierwerte nach
  und prüft gegen `MOTGRAD_TOLERANZ = 2 %`. Aktuell weicht es im Mittel um 1.19 %
  ab. Die Formel steht in `meta.json` unter `methodik`.
- **`ELEKTRO_MARKEN` ist von Hand zu pflegen.** OD2003 kennt keine Treibstoffart,
  also lässt sich «reine Elektromarke» nicht ableiten. Die Liste steht in der
  Konfiguration und gehört bei jeder Runde kurz angeschaut.
- **Rechtsform.** Bestand und Neuzulassungen werden zusätzlich nach natürlicher
  und juristischer Person getrennt geladen; `nat + jur = total` wird für jedes
  Jahr und jede Treibstoffart geprüft.

### `mcp-hunde`

Zwei Quellen über die CKAN Datastore API: OD1001 (Hundebestände) und OD1002
(Hundenamen). Schreibt `bestand`, `rassen`, `kreise`, `pyramiden`, `namen`,
`meta`.

Besonderheiten:

- **OD1002 ist voraggregiert.** Namen brauchen `SUM("AnzHunde"::int)`, nicht
  `COUNT(*)` – sonst zählt man Zeilen statt Hunde.
- **`KREIS_AUSSCHLUSS`** filtert «Unbekannt (Stadt Zürich)» aus den
  Kreisauswertungen; eine Prüfung stellt sicher, dass der Wert wirklich draussen
  ist. Die Gesamtsummen enthalten ihn weiter.
- **`MAX_ALTER = 18`** ist die oberste Altersklasse der Pyramiden («18+»), alles
  darüber wird dort eingerechnet.

### `mcp-gebaeudebrueter`

Zwei Quellen über **WFS** statt über die Datastore API, weil es Geodaten sind:
das Gebäudebrüter-Inventar und die Stadtkreise. CKAN wird nur noch für Titel und
Änderungsdatum in `meta.json` gefragt; fällt das aus, läuft das Update trotzdem.
Schreibt `standorte`, `arten`, `kreise`, `strassen`, `stadtkreise`, `meta`.

Besonderheiten:

- **Kein Datenjahr.** Das Inventar ist eine Erhebung, die fortgeschrieben wird
  (Grün Stadt Zürich, Aufnahme 2023–2025 durch die Orniplan AG). Ein Update ist
  fällig, wenn sich das Inventar geändert hat, nicht zu einem festen Termin.
  `meta.json` trägt deshalb nur `stand` als Abfragedatum.
- **Das Notebook rechnet Geometrie**, was die Seite vorher im Browser tat: den
  Zentroid je Gebäudepolygon und den Punkt-in-Polygon-Join gegen die Stadtkreise.
  Die Polygone selbst werden nie gezeichnet. Das spart pro Seitenaufruf 2.3 MB.
  Beide Formeln stehen in `meta.json` unter `methodik`.
- **`MAX_FEATURES = 20000`** ist die WFS-Grenze. Erreicht die Antwort sie, ist sie
  abgeschnitten – eine harte Prüfung bricht dann ab. Die Seite stand früher auf
  `maxFeatures=10000` ohne jede Prüfung.
- **Der Lauf vergleicht sich mit dem letzten `meta.json`**, nicht mit
  Erwartungswerten im Code. Genau daran war das abgelöste `datencheck.ipynb`
  veraltet: `REFERENZ = {'total': 863}` bei tatsächlich 3626 Standorten.
- **«Verschiedene Arteinträge» sind keine Arten.** Das Feld `vogelarten` enthält
  Kombinationen wie `"Mauersegler, Segler sp."`. Die Kennzahl zählt verschiedene
  Einträge – aktuell 53 –, genannt werden darin 16 verschiedene Dinge, inklusive
  «andere Vogelart» und «Fledermaus». In den Diagrammen gilt nur ein Eintrag, der
  genau einer Hauptart entspricht, als diese Art; jede Kombination fällt unter
  «Übrige».

### `ogd-topdownloads`

Eine Quelle, aber nicht über die Datastore-API: die publizierten Jahresdateien
`ogd_katalog_downloads_<Jahr>.csv` des Datensatzes
`prd_ssz_ogd_katalog_downloads`. Schreibt `meta`, `jahre`, `fenster`,
`vergleich`.

Besonderheiten:

- **Kein Datenjahr im Code.** Das Notebook sucht alle Jahresdateien ab
  `ERSTES_JAHR` bis heute; jede gefundene wird ein Jahreschip auf der Seite. Ein
  neues Jahr erscheint von selbst, ohne Codeänderung.
- **Zwei Ansichten je Jahr.** Die Jahresdatei des laufenden Jahres endet am Tag
  ihrer Erzeugung. Ein Vergleich der Jahresansichten würde elf Monate gegen
  zwölf stellen. Das Notebook rechnet deshalb zusätzlich das längste Zeitfenster,
  das **alle** Jahre abdecken (`fenster.json`); nur darauf beruht die
  Vergleichsansicht. Das Fenster verschiebt sich mit jedem Lauf selbst.
- **Der Datastore wird nicht benutzt.** Dieselben Daten liegen auch als
  Datastore-Tabelle vor, hinkten am 2026-12-03 aber zwei Wochen nach
  (18. November gegenüber 2. Dezember in der Jahresdatei).
- **Die Rohdaten gehören nicht ins Repo.** 250–350 MB je Jahr, im Cache
  `ogd-topdownloads/_update/cache/` mit eigener `.gitignore`. Der Ordner kann
  jederzeit gelöscht werden. `OGD_DOWNLOADS_NUR_CACHE=1` lässt den Lauf ohne Netz
  durchlaufen — nützlich, wenn nur Text oder Gestaltung geändert wird.
- **Die Kennzahl ist eine Abholfrequenz, keine Beliebtheit.** `hit_count` zählt
  HTTP-Requests je Tag, Ressource und User-Agent. «Verschiedene Clients» ist nach
  oben verzerrt, weil Bots ihre Versionsnummer variieren: 2026 das Vierfache von
  2025 bei nur der Hälfte mehr Abrufen.
- **«Abruf» heisst nicht «Download».** Die Spalte `url` kennt genau zwei Arten:
  Requests auf `…/dataset/<name>/download/<datei>` (2026: 91.9 %) und Abfragen
  auf `…/api/3/action/datastore_search_sql` (8.1 %). Eine Statusspalte gibt es
  nicht, Fehlabrufe zählen also mit. Downloads pro Tag, wenn nur die
  Download-URLs zählen: 2026 7'841, 2025 5'145 — gegenüber 8'528 und 5'668
  Abrufen. In Texten deshalb «Abrufe» schreiben, nicht «Downloads», und keine
  Aussage über Nachfrage daraus bauen: über die Hälfte des Zuwachses 2026 kommt
  von drei Polling-Diensten (`Vert.x-WebClient`, `OGDLinkVerifier`,
  `Blackbox Exporter`).
- **`stand` in `meta.json` ist die Änderungszeit der jüngsten Jahresdatei**, nicht
  das Tagesdatum des Laufs. Nur so weist ein Lauf mit
  `OGD_DOWNLOADS_NUR_CACHE=1` keinen Datenstand aus, den der Cache nicht
  hergibt.
- **Der Umfang der Tabellen steht im Notebook**, nicht im HTML: `TOP_DATEIEN`,
  `TOP_DATENSAETZE`, `TOP_NAMENSRAEUME`, `TOP_CLIENTS` (seit 2026-12-10 50
  Zeilen). Mehr Zeilen heisst neu laufen lassen, nicht HTML anfassen.

## Reihenfolge einer Runde

Daten erscheinen nicht alle gleichzeitig. Sinnvolle Reihenfolge, sobald
Statistik Stadt Zürich das neue Jahr publiziert hat:

1. **`mcp-personenwagen`** – Stichtag 30. September, erscheint im Spätherbst.
   Achtung: die vier PW-Datensätze kommen **vor** der Bevölkerungsstatistik. Zwei
   Diagramme enden deshalb zeitweise ein Jahr früher als die anderen; das ist
   kein Fehler, sondern wird auf der Seite benannt.
2. **`mcp-hunde`** – Stichtag 31. Dezember, erscheint im Frühjahr.
3. **`mcp-gebaeudebrueter`** – jederzeit, wenn sich das Inventar geändert hat.
   Der Lauf sagt selbst, ob sich die Standortzahl bewegt hat.
4. **`ogd-topdownloads`** – jederzeit; das laufende Jahr wächst täglich. Sinnvoll
   ist ein Lauf im Januar, sobald das Vorjahr abgeschlossen ist: dann steht das
   Vergleichsfenster auf einem ganzen Jahr.

## Abschluss der Runde

Wenn alle Seiten durch sind:

```
git tag jahresupdate-<jahr>
git push && git push --tags
```

Damit bleibt jeder Jahresstand abrufbar, und `git log --grep="Jahresupdate"` ist
die Geschichte des Datenbestands.

## Wiederkehrende Stolpersteine

- **Resource-IDs ändern sich.** Die UUID einer Datastore-Tabelle wechselt, wenn
  SSZ den Datensatz neu publiziert. Die Notebooks lösen sie deshalb bei jedem Lauf
  über den Datensatz-Namen auf (`package_show`). Nie eine UUID festschreiben – genau
  daran ist das alte `update_data.py` gescheitert.
- **`CAST()` ist auf der CKAN-API gesperrt** (HTTP 403). Stattdessen
  `"Spalte"::int` verwenden.
- **Tabellenname in SQL ist die UUID**, nicht der CSV-Dateiname (sonst HTTP 409).
- **Voraggregierte Datensätze** brauchen `SUM("AnzHunde"::int)`, nicht `COUNT(*)`.
- **Rückwirkende Revisionen.** Die Quelle kann auch alte Jahre ändern. Wenn das
  Diff Werte weit zurück anfasst, ist das kein Fehler des Notebooks – aber im
  Changelog festzuhalten. Beide Jahresdaten-Seiten waren davon betroffen.
- **Nicht jede Quelle liegt im Datastore richtig.** Bei
  `prd_ssz_ogd_katalog_downloads` hinkt die Datastore-Tabelle den publizierten
  Jahresdateien nach. Wo es beides gibt, lohnt der Vergleich des letzten
  abgedeckten Tags, bevor man sich für einen Bezugsweg entscheidet.
- **`metadata_modified` ist kein Signal für neue Daten.** Am 2026-12-02 stand das
  Feld bei allen fünf Personenwagen-Quellen auf dem aktuellen Tag, während kein
  einzelner Wert sich geändert hatte. Ob neue Daten da sind, sagt nur der
  Jahresbereich aus Schritt 1 – oder das Diff auf `data/`.
- **Keine Erwartungswerte im Code.** Prüfwerte, die von Hand gepflegt werden,
  veralten unbemerkt, sobald das Notebook eine Runde nicht läuft. Die Notebooks
  vergleichen deshalb gegen das bestehende `data/meta.json`.
- **Kein Datenstand in der Prosa.** Jahreszahlen und Kennzahlen stehen in
  `meta.json`; die Seiten lesen sie zur Laufzeit (`js-jahr-*`), die Dokumentation
  leitet sie mit `_update/stand.py` ab. Was von Hand in einem Text steht,
  veraltet – im README stand lange «2002–2025», während die Daten schon bis 2026
  reichten.
- **Die Kapitelreihenfolge folgt dem Publikationskalender.** Reihen, die
  hinterherlaufen, gehören nach hinten, damit die Seite mit den aktuellsten
  Zahlen beginnt. Auf `mcp-personenwagen` ist das das Kapitel «Motorisierung
  der Bevölkerung». Die Richtung des Nachlaufs steht fest, deshalb ist das eine
  feste Reihenfolge im Markup und keine Sortierung zur Laufzeit.
- **Abgeleitete Kennzahlen gehören dokumentiert.** Wo eine Zahl nicht direkt
  publiziert ist – etwa der Motorisierungsgrad je Kreis – steht die Formel in
  `meta.json` unter `methodik`, und das Notebook prüft sie gegen die amtlichen
  Werte, soweit es die gibt.
