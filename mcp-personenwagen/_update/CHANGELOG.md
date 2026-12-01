# Änderungsprotokoll – mcp-personenwagen

Was sich bei jedem Jahresupdate geändert hat und was dabei aufgefallen ist.
Das `git diff` auf `../data/` zeigt, **was** sich geändert hat – hier steht, **warum**.

Neueste Einträge oben.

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
