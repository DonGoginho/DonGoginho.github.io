# Änderungsprotokoll – mcp-gebaeudebrueter

Was sich bei jedem Datenupdate geändert hat und was dabei aufgefallen ist.
Das `git diff` auf `../data/` zeigt, **was** sich geändert hat – hier steht, **warum**.

Neueste Einträge oben.

---

## 2026-12-02 – Umstellung auf Notebook und `data/*.json`

Die Seite lud ihre Daten bisher bei jedem Aufruf live per WFS. Jetzt kommen sie
aus `../data/*.json`, erzeugt von `gebaeudebrueter_update.ipynb`.

**Warum überhaupt umstellen**

Die Seite holte pro Aufruf 2.18 MB Inventar und 436 kB Stadtkreise und rechnete
daraus im Browser die Zentroide der 3626 Gebäudepolygone sowie den
Punkt-in-Polygon-Join gegen die zwölf Stadtkreise. Die Polygone selbst werden
nie gezeichnet – die Karte setzt Kreismarker auf die Zentroide. Es wurden also
2.6 MB geladen, um 3626 Koordinatenpaare zu bekommen.

| | vorher | neu |
|---|---|---|
| Übertragen | 2.63 MB | 331 kB |
| Zentroide | im Browser, bei jedem Aufruf | einmal im Notebook |
| Spatial Join | im Browser (Ray-Casting, nur erster Ring) | im Notebook (shapely, volle Polygone) |
| Datenstand | nicht ausgewiesen | im Footer |

Preis dafür: die Seite ist nicht mehr automatisch aktuell. Bei einem Inventar,
das Grün Stadt Zürich 2023–2025 erheben liess, fällt das kaum ins Gewicht – ein
Update ist fällig, wenn sich das Inventar ändert, nicht jährlich.

**Dateien**

| Datei | Inhalt | Grösse |
|---|---|---|
| `meta.json` | Abfragedatum, Kennzahlen, Methodik, Quellen | 1.4 kB |
| `standorte.json` | 3626 Standorte, eine Zeile je Standort | 228 kB |
| `arten.json` | Standorte je Vogelart, für das Balkendiagramm | 0.3 kB |
| `kreise.json` | Vogelart × Stadtkreis, für das gestapelte Diagramm | 0.7 kB |
| `strassen.json` | Top-20-Strassen samt Kartenausschnitt | 3.0 kB |
| `stadtkreise.json` | Umrisse für die Karte, vereinfacht | 62 kB |

`standorte.json` speichert Vogelart, Stadtkreis und KSO-Kennzeichen als Index in
Nachschlagelisten statt als Text in jeder Zeile – das halbiert die Datei. Ein
Standort bleibt eine Zeile, damit das Diff zeigt, welche Standorte dazukommen
und welche wegfallen.

Die Stadtkreis-Umrisse sind auf rund 5 m vereinfacht, 475 kB werden so zu 62 kB.
Auf Stadtübersicht ist das nicht zu sehen. Der Spatial Join rechnet weiter mit
den unvereinfachten Polygonen.

**Aufgefallen: das alte Prüf-Notebook war weit veraltet**

`datencheck.ipynb` hatte seine Erwartungswerte im Code:

```python
REFERENZ = {'total': 863, 'arten': 12, ...}
```

Tatsächlich sind es **3626 Standorte und 53 verschiedene Arteinträge**. Das
Inventar ist also auf mehr als das Vierfache gewachsen, und es ist niemandem
aufgefallen, weil das Notebook nie wieder gelaufen ist. Die Seite selbst zeigte
die richtigen Zahlen, weil sie live lud.

Das neue Notebook vergleicht deshalb gegen `../data/meta.json` aus dem letzten
Lauf. Es gibt keine Erwartungswerte im Code mehr, die veralten können.

**Aufgefallen: «Vogelarten» zählte keine Arten**

Das Feld `vogelarten` enthält Kombinationen – `"Mauersegler, Segler sp."`,
`"Alpensegler, Dohle, Mauersegler, Turmfalke"`. Die Kennzahl zählte verschiedene
*Einträge* und zeigte deshalb 53 unter der Beschriftung «Vogelarten». Über alle
Einträge hinweg werden 16 verschiedene Dinge genannt, darunter «andere
Vogelart», «unbekannte Art» und «Fledermaus».

Die Zahl bleibt, die Beschriftung heisst jetzt **«Verschiedene Arteinträge»**.
`meta.json` erklärt die Zählweise unter `methodik.vogelarten`.

Dasselbe betrifft die Diagramme: ein Standort mit `"Mauersegler, Segler sp."`
fällt unter «Übrige», nicht unter Mauersegler. Die 415 «Übrigen» im
Artendiagramm sind deshalb überwiegend Kombinationen, keine exotischen Arten.
Das ist unverändert gegenüber vorher und bewusst nicht angetastet – eine
Mehrfachzählung je genannter Art wäre eine inhaltliche Änderung.

**Prüfungen im neuen Notebook**

Neu gegenüber dem Datencheck:

- **Abgeschnittene WFS-Antwort.** Erreicht die Antwort `MAX_FEATURES`, bricht der
  Lauf ab. Vorher stand die Grenze bei 10'000 und wäre stillschweigend gerissen.
- **Aggregate gegen die Standortliste.** Artensumme und Kreissumme müssen die
  Standortzahl ergeben.
- **Standorte ohne Stadtkreis**: Warnung ab einem, Abbruch über 1 %. Aktuell: 0.
- Koordinaten im Stadtgebiet, erwartete Werte in `kso_objekt`, Hauptarten kommen
  noch vor.

**Lauf vom 2026-12-02**

Erster Lauf, deshalb kein Vergleich. 0 Fehler, 1 Warnung: 18 Standorte mit
gleicher Adresse und gleichem Eintrag. Das sind plausibel mehrere Nistplätze am
selben Gebäude und kein Grund einzugreifen.

| Kennzahl | |
|---|---|
| Nistplatzstandorte | 3626 |
| Verschiedene Arteinträge | 53 |
| Häufigste Art | Mauersegler (2808) |
| An KSO-Objekten | 541 |
| Ohne Stadtkreis | 0 |

**Darstellung kontrolliert**

Schritt 5 ist erledigt: KPI-Kacheln, Karte mit Markern und Kreisumrissen,
Artenfilter, Zoom auf eine Strasse aus der Tabelle, beide Diagramme und der
Datenstand im Footer stimmen.

---

## Vorlage für künftige Einträge

```
## JJJJ-MM-TT – Inventarstand <Datum>

- Standorte: <alt> → <neu>
- Warnungen aus Schritt 3: <keine / welche>
- Auffälligkeiten: <neue Arten, neue Strassen in der Top-20, Schemaänderungen>
- Felder im WFS geändert: <ja/nein>
```
