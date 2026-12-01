# Änderungsprotokoll – mcp-hunde

Was sich bei jedem Jahresupdate geändert hat und was dabei aufgefallen ist.
Das `git diff` auf `../data/` zeigt, **was** sich geändert hat – hier steht, **warum**.

Neueste Einträge oben.

---

## 2026-12-01 – Umstellung auf Notebook und `data/*.json`

Kein reguläres Jahresupdate, sondern der Umbau des Update-Wegs. Datenjahr bleibt 2025.

**Umgestellt**

- `update_data.py` entfernt, ersetzt durch `hunde_update.ipynb`.
- Die Zahlen stehen nicht mehr in `index.html`, sondern in `../data/*.json`
  (6 Dateien, 17 kB). Die Seite lädt sie beim Aufruf per `fetch`.
- Jahresgebackene Bezeichner beseitigt: `a25`/`a24` → `cur`/`prev`,
  `data-col="anzahl2025"` → `data-col="cur"`, fester Index `werte[11]` →
  letztes Element. Diese hätten beim nächsten Jahreswechsel still falsche
  Spalten sortiert.
- KPI-Kacheln, Untertitel und Tabellenköpfe werden aus `meta.json` befüllt
  statt per Regex im HTML ersetzt.
- Kreis-Dropdown und die Rassenauswahl je Kreis kommen aus den Daten, nicht
  mehr aus einer festen Liste im Code.
- Footer zeigt neu den Datenstand.

**Aufgefallen: das alte Script war bereits defekt**

Die in `update_data.py` hartcodierten Resource-IDs antworten mit HTTP 404:

| | hartcodiert (tot) | aktuell |
|---|---|---|
| Hundebestand | `f32e7c2a-2a37-4557-9cb4-38183ddf3f0d` | `c51195fd-e3a6-4673-b7d9-b8d22b5fe3bc` |
| Hundenamen | `79beb5d0-3bfd-46f6-96f5-82b5bff09c63` | `8b8d1af7-5b43-418c-8eef-d03f2a2fd777` |

Statistik Stadt Zürich hat die Datensätze neu publiziert, dabei ändert sich die
UUID. Das Notebook löst die IDs deshalb bei jedem Lauf über den Datensatz-Namen
auf (`package_show`) und schreibt sie nie fest.

**Aufgefallen: die Zahlen weichen über die ganze Reihe ab**

Die bisher publizierten Werte stimmen für **jedes** Jahr nicht mehr mit der
Quelle überein, nicht nur für das letzte:

| Jahr | bisher auf der Seite | aus der Quelle | Differenz |
|---|---|---|---|
| 2014 | 7 290 | 6 978 | −312 |
| 2020 | 8 764 | 8 574 | −190 |
| 2024 | 9 998 | 9 974 | −24 |
| 2025 | 10 241 | 10 091 | −150 |

Betroffen sind auch Rassen-, Namen- und Pyramidenzahlen (z. B. Labrador
Retriever 2025: 648 → 641; Luna 122 → 121).

**Ursache geklärt:** Statistik Stadt Zürich berechnet den Hundebestand anders als
bisher. Die neuen Werte sind die gültigen, die Abweichung ist kein Fehler des
Notebooks und nichts, was nachzufragen wäre. Auf der neuen Resource liefern
`COUNT(*)` und `SUM("AnzHunde")` identische Werte – an der Zählweise im Notebook
liegt es ebenfalls nicht.

Wichtig fürs nächste Jahr: eine solche Neuberechnung ändert auch **alte** Jahre.
Wenn das Diff Werte weit zurück anfasst, ist das also plausibel und kein Grund,
den Lauf abzubrechen – aber hier festzuhalten.

**Noch offen**

- Dass `_update/` auf GitHub Pages nicht ausgeliefert wird, ist nach dem
  nächsten Deploy zu prüfen (siehe `../../_update/JAHRESUPDATE.md`).
- Die Darstellung im Browser ist noch nicht kontrolliert – Schritt 5 im Notebook.

---

## Vorlage für künftige Einträge

```
## JJJJ-MM-TT – Jahresupdate <Datenjahr>

- Datenjahr: <alt> → <neu>, Bestand <alt> → <neu>
- Warnungen aus Schritt 3: <keine / welche>
- Auffälligkeiten: <Rangfolge, neue Rassen, Ausreisser, Schemaänderungen>
- Resource-IDs geändert: <ja/nein>
```
