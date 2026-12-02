# Änderungsprotokoll – mcp-personenwagen

Was sich bei jedem Jahresupdate geändert hat und was dabei aufgefallen ist.
Das `git diff` auf `../data/` zeigt, **was** sich geändert hat – hier steht, **warum**.

Neueste Einträge oben.

---

## 2026-12-02 – Rechtsform-Filter im Bestandsdiagramm

Kein Datenupdate: die Zahlen sind dieselben wie am 2026-12-01, nur `stand` in
`meta.json` steht jetzt auf 2026-12-02, weil das Notebook nach dem Umbau einmal
komplett durchgelaufen ist (siehe unten).

Das Bestandsdiagramm hat den Filter Total / Natürliche Personen / Juristische
Personen bekommen, den die Neuzulassungen schon hatten. OD2001 und OD2004 haben
dieselben Spalten – inklusive `RechtsformHalterCd` –, der Bestand hatte die
Dimension bisher nur nicht ausgewertet.

**Eine Ladefunktion für beide Datensätze**

`lade_treibstoff` und `lade_neuzulassungen` unterschieden sich nur in der
Resource-ID. Sie sind zu `lade_nach_treibstoff(resource, jahre)` zusammengelegt;
die Aufrufe geben `ID["bestand"]` bzw. `ID["neu"]` mit. Die Warnung bei einer
neuen Treibstoffart gilt damit auch für die Neuzulassungen, wo sie vorher fehlte.

**Schemaänderung in `treibstoff.json`**

`arten` → `gruppen`, eine Ebene tiefer:

```
{"jahre": [...], "gruppen": {"total": {art: [...]}, "nat": {...}, "jur": {...}}}
```

Damit gleich geformt wie `neuzulassungen.json`. Gegengeprüft: die Totale sind
Reihe für Reihe identisch mit der bisherigen Datei, und `nat + jur = total` gilt
in allen 25 Jahren und allen sechs Treibstoffarten.

**Bestand 2026 nach Rechtsform**

| | Personenwagen |
|---|---|
| Total | 132'345 |
| Natürliche Personen | 103'550 |
| Juristische Personen | 28'795 |

**Y-Achse bleibt beim Umschalten stehen**

Wie bei den Neuzulassungen ist das Maximum am Total festgemacht
(`treibstoffYMax`, auf 10'000 aufgerundet = 140'000). Juristische Personen füllen
damit rund ein Fünftel der Höhe – das ist der Punkt: ohne feste Achse sähen sie
nach dem Umschalten so gross aus wie das Total.

**Prüfung erweitert**

Die Gegenprobe `nat + jur = total` läuft neu über beide Datensätze statt nur über
die Neuzulassungen. Schlägt sie an, hat die Quelle eine dritte Rechtsform
bekommen; dann ist nicht das Total falsch, sondern die Aufteilung unvollständig.

**Verifikationslauf am 2026-12-02**

Das Notebook ist nach dem Umbau einmal von oben bis unten durchgelaufen:
«Alle harten Prüfungen bestanden», keine Warnung, Abweichung des
Motorisierungsgrads unverändert bei 1.19 %. Von den acht JSON-Dateien wurde
einzig `meta.json` neu geschrieben – `treibstoff.json` kam byte-identisch
wieder heraus. Der Umbau ist damit end-to-end bestätigt, nicht nur statisch
geprüft.

In `meta.json` wechselten `stand` und alle fünf `aktualisiert` auf 2026-12-02.
Die Resource-IDs blieben gleich und kein einziger Wert hat sich geändert: der
Katalog bewegt `metadata_modified` also auch ohne neue Daten.

---

## 2026-12-02 – Aktuellste Zahlen zuerst

Kein Datenupdate, sondern eine Änderung an Aufbau und Reihenfolge der Seite.
Die Zahlen sind die vom 2026-12-01.

**Anlass**

Die Seite eröffnete mit den beiden einzigen Diagrammen, die Bevölkerungszahlen
brauchen – und die enden ein Jahr früher als alle anderen. Der Einstieg zeigte
also 2025, während vier Diagramme weiter unten bereits 2026 hatten.

**Kapitelreihenfolge nach Publikationskalender**

| | vorher | neu |
|---|---|---|
| 1 | Personenwagen-Bestand (2025) | Personenwagen nach Treibstoffart (2026) |
| 2 | Personenwagen nach Treibstoffart (2026) | Personenwagen nach Marke (2026) |
| 3 | Personenwagen nach Marke (2026) | Motorisierung der Bevölkerung (2025) |

Das ist eine feste Reihenfolge im Markup, keine Sortierung zur Laufzeit: der
Nachlauf ist gerichtet und dauerhaft. Die Fahrzeugdatensätze haben Stichtag
30. September, die Bevölkerungsstatistik 31. Dezember – die Fahrzeugdaten sind
damit immer mindestens so aktuell wie die Bevölkerungsdaten, nie umgekehrt.

Kapitel 1 hiess «Personenwagen-Bestand» und zeigte keinen Bestand, sondern zwei
Verhältnisse von Autos zu Menschen. Es heisst jetzt «Motorisierung der
Bevölkerung», der Anker wechselt von `#bestand` auf `#motorisierung`.

**KPI-Zeile oben**

Vier Kacheln aus dem aktuellsten Jahr, damit die neueste Zahl ganz oben steht –
unabhängig von der Reihenfolge der Diagramme:

| Kachel | Wert | Basis |
|---|---|---|
| Personenwagen im Jahr 2026 | 132'345 | Bestand per 30. September |
| Veränderung gegenüber 2025 | −1'595 | −1.2 % |
| Elektrisch im Bestand | 8.4 % | 11'082 von 132'345 |
| Elektrisch bei den Neuzulassungen | 33.2 % | 2'332 von 7'021 |

Die dritte Zeile war nicht von Anfang an da. Die Kachel hiess zuerst «Davon
elektrisch» – und «davon» las sich als Bezug auf die Kachel links daneben, also
auf die Veränderung statt auf den Bestand. Jede Kachel nennt ihre Bezugsgrösse
jetzt selbst, und kein Prozentwert steht ohne die absoluten Zahlen dahinter.

Das CSS für `.kpi-row` war bereits in `index.html` vorhanden, aber ungenutzt –
es gab kein Markup dazu. Dazugekommen sind die mobilen Regeln (2×2-Raster unter
600 px, wie auf der Hunde-Seite) und `.kpi .basis` für die dritte Zeile. Deren
Grau bleibt `#646464`: hellere Graustufen reissen bei 12 px den Kontrast von
4.5:1, die Hierarchie kommt deshalb allein über die Schriftgrösse.

**Schemaänderung in `meta.json`**

Neu ein `kpi`-Block mit acht Feldern: `bestand`, `bestand_diff`,
`bestand_diff_pct`, `elektro`, `elektro_pct`, `neu_total`, `neu_elektro`,
`neu_elektro_pct`. Die absoluten Zahlen gehören dazu, weil die Kacheln ihre
Basis zeigen. Schritt 5 des Notebooks berechnet den Block aus den Reihen, die es
ohnehin schon aufbaut, und gibt die Werte mitsamt Basis zur Kontrolle aus. Die Seite
rendert die Kacheln nur, wenn der Block vorhanden ist; fehlt er, bleiben die
Kacheln auf `–` und der Rest der Seite funktioniert weiter.

**Noch offen**

Die Darstellung im Browser ist weiterhin nicht kontrolliert – Schritt 6 im
Notebook, jetzt zusätzlich mit KPI-Kacheln und Kapitelreihenfolge auf der
Prüfliste.

---

## 2026-12-01 – Umstellung auf Notebook und `data/*.json`, Datenjahr 2026

Erstes Update überhaupt: bis hierher gab es für diese Seite **kein Werkzeug**, die
Zahlen standen von Hand im HTML.

**Umgestellt**

- Neu: `personenwagen_update.ipynb`. Vorher musste jede Zahl manuell nachgetragen
  werden – fünf Datensätze, sechs Diagramme, zwei Tabellen.
- Die Zahlen stehen nicht mehr in `index.html`, sondern in `../data/*.json`
  (8 Dateien, 22 kB). Die Seite lädt sie beim Aufruf per `fetch`.
- Jahresgebackene Bezeichner beseitigt: `v2002`/`v2025` → `von`/`bis`, auch in den
  `data-col`-Attributen und den `onclick`-Handlern der Tabellenköpfe.
- Die 13 Kreis-Buttons über dem Dual-Axis-Chart werden aus den Daten erzeugt,
  nicht mehr im Markup gepflegt.
- Die Top-10-Marken bekommen ihre Farbe über die Position, nicht über eine feste
  Zuordnung Marke → Farbe. Grund siehe unten.
- Footer zeigt neu den Datenstand, Untertitel nennen je Diagramm den Zeitraum.

**Datenjahr 2026 ist da – aber nicht überall**

Die vier Personenwagen-Datensätze (OD2001, OD2003, OD2004, OD2005) haben
bereits 2026, Stichtag 30. September. Die Bevölkerungsstatistik (OD3903) reicht
nur bis 2025.

| Reihe | Zeitraum neu | begrenzt durch |
|---|---|---|
| Treibstoffart | 2002–2026 | – |
| Neuzulassungen | 2002–2026 | – |
| Marken, Elektromarken | 2002–2026 | – |
| Dual-Axis (PW vs. Bevölkerung) | 2002–2025 | OD3903 |
| Motorisierungsgrad | 2002–2025 | OD3903 |

Jede JSON-Datei trägt deshalb ihren eigenen `jahre`-Vektor, und der Footer
benennt den Unterschied. Beim nächsten Update sollten die beiden
bevölkerungsbezogenen Reihen aufholen.

**Motorisierungsgrad: Methode festgelegt**

Die bisher auf der Seite stehenden Kreis-Werte liessen sich mit **keiner** von
vier geprüften Methoden reproduzieren (mittlere Abweichung 13–40 Punkte bei
Werten um 300). Ursache dürfte die Neupublikation der PW-Datensätze vom
2026-12-01 sein; die alten Zahlen sind nicht mehr nachrechenbar.

Dazu kommt: **OD2005 publiziert den Motorisierungsgrad nur pro Quartier**, nicht
pro Kreis. Die Kreis-Werte waren also immer schon abgeleitet.

Festgelegt wurde deshalb:

```
Motorisierungsgrad(Kreis) = Σ Personenwagen(Kreis) / Σ Wohnbevölkerung(Kreis) × 1000
```

Schritt 4 des Notebooks rechnet dieselbe Formel auf Quartierebene und vergleicht
sie mit OD2005. Ergebnis für 2025: **mittlere absolute Abweichung 1,19 %**,
Spanne −5,43 % bis +2,63 %. Der Nenner von SSZ bezieht sich auf einen anderen
Stichtag als die Bevölkerungsstatistik per 31. Dezember. Die Toleranz im
Notebook steht auf 2 %; wird sie überschritten, bricht der Lauf ab.

Nebeneffekt: 2002 hat jetzt einen Wert. Vorher begann die Reihe mit `null` und
der Untertitel nannte 2003.

**Top-10-Marken haben sich verschoben**

Die Auswahl wird neu aus dem aktuellsten Jahr abgeleitet statt fest hinterlegt.
Dabei zeigte sich, dass die alte Liste nicht mehr stimmte:

- **neu in den Top 10:** Skoda (Rang 5), Volvo, Fiat
- **herausgefallen:** Opel, Peugeot

Deshalb die Umstellung auf positionsbasierte Farben – eine feste Zuordnung
Marke → Farbe hätte Skoda und Fiat ohne Farbe gelassen.

**Elektromarken: Liste korrigiert**

OD2003 enthält keine Treibstoffart, die Auswahl reiner Elektromarken ist deshalb
manuell (`ELEKTRO_MARKEN` in der Konfigurationszelle). Zwei Dinge dabei:

- Der Datensatz schreibt **`Byd` und `Nio` in Title-Case**, nicht `BYD`/`NIO`.
  Die Auflösung ist jetzt unabhängig von der Gross-/Kleinschreibung, und das
  Notebook warnt, wenn ein Kandidat nicht im Datensatz vorkommt.
- **Smart ist bewusst nicht in der Liste.** Die Marke ist erst seit etwa 2020
  rein elektrisch; ihre Reihe enthält davor Benziner und wäre in einem Diagramm
  über reine Elektromarken irreführend.

Top 5 für 2026: Tesla, Polestar, Byd, Leapmotor, Micro – dieselben fünf wie
vorher. Tesla geht erstmals zurück (2864 → 2739).

**Grössere Veränderungen 2002 → 2026**

- grösste Abnahme: Opel (−11 472)
- grösste Zunahme: Skoda (+7 258)

**Noch offen**

Die Darstellung im Browser ist noch nicht kontrolliert – Schritt 6 im Notebook.

---

## Vorlage für künftige Einträge

```
## JJJJ-MM-TT – Jahresupdate <Datenjahr>

- Datenjahr je Reihe: <welche Reihen haben aufgeholt, welche nicht>
- Warnungen aus Schritt 3: <keine / welche>
- Abweichung Motorisierungsgrad (Schritt 4): <x,xx %>
- Top-10-Marken: <Veränderungen in der Rangfolge>
- Elektromarken: <neue Marken, die in ELEKTRO_MARKEN gehören>
- Resource-IDs geändert: <ja/nein>
```
