# Jahresupdate – Ablauf

Die Seiten dieses Repos zeigen Jahresdaten und müssen jährlich nachgezogen werden.
Dieses Dokument beschreibt den Ablauf. Es wird **nicht publiziert** (siehe unten).

## Grundsatz

Zwei Dinge sind getrennt:

| | wo | wer sieht es |
|---|---|---|
| **Output** | `index.html`, `data/*.json` | die Nutzenden |
| **Werkzeug** | `_update/` | nur der Ersteller |

Verzeichnisse mit `_`-Präfix werden vom Jekyll-Build von GitHub Pages nicht in die
publizierte Seite kopiert. Deshalb liegen Notebooks und Changelogs in `_update/`.

**Kein `.nojekyll` anlegen** – das würde den Jekyll-Build abschalten und alles roh
ausliefern, auch `_update/`. `_config.yml` im Repo-Wurzelordner nennt den Ausschluss
zusätzlich explizit.

Nach dem nächsten Deploy einmal kontrollieren, dass die Trennung greift:

```
curl -o /dev/null -w "%{http_code}\n" https://dongoginho.github.io/mcp-hunde/_update/hunde_update.ipynb
```

Erwartet wird **404**. Kommt 200, greift der Ausschluss nicht – dann die
Jekyll-Einstellungen im Repo prüfen.

## Stand der Umstellung

| Seite | Daten | Update-Notebook | Status |
|---|---|---|---|
| `mcp-hunde` | `data/*.json` | `_update/hunde_update.ipynb` | umgestellt (2026-12-01) |
| `mcp-personenwagen` | `data/*.json` | `_update/personenwagen_update.ipynb` | umgestellt (2026-12-01) |
| `mcp-gebaeudebrueter` | live via WFS | `datencheck.ipynb` (nur Prüfung) | offen |

## Reihenfolge

Daten erscheinen nicht alle gleichzeitig. Sinnvolle Reihenfolge, sobald
Statistik Stadt Zürich das neue Jahr publiziert hat:

1. **`mcp-personenwagen`** – Stichtag 30. September, erscheint im Spätherbst.
   Achtung: die vier PW-Datensätze kommen **vor** der Bevölkerungsstatistik. Zwei
   Diagramme enden deshalb zeitweise ein Jahr früher als die anderen; das ist
   kein Fehler, sondern wird auf der Seite benannt.
2. **`mcp-hunde`** – Stichtag 31. Dezember, erscheint im Frühjahr
3. **`mcp-gebaeudebrueter`** – lädt live, braucht nur die Prüfung

## Je Seite

1. **Notebook laufen lassen.** In Jupyter öffnen, alle Zellen von oben nach unten:

   ```
   & "$env:LOCALAPPDATA\anaconda3\python.exe" -m jupyter lab
   ```

   Die Plausibilitätsprüfung bricht ab, wenn etwas nicht stimmt. Dann **nicht**
   weiterschreiben, sondern die Ursache klären.

2. **Im Browser kontrollieren.** Die Seiten laden ihre Daten per `fetch`; ein
   Doppelklick auf `index.html` funktioniert nicht. Im Repo-Wurzelordner:

   ```
   & "$env:LOCALAPPDATA\anaconda3\python.exe" -m http.server 8000
   ```

   Dann `http://localhost:8000/<seite>/` öffnen. Zu prüfen: KPI-Kacheln gefüllt
   (nicht `–`), Datenstand im Footer, Tabellen und Diagramme vorhanden,
   Jahreszahlen in den Tabellenköpfen korrekt, Konsole ohne Fehler.

3. **Diff ansehen.** Zeigt nur Zahlen, kein Markup:

   ```
   git diff --stat <seite>/data/
   git diff <seite>/data/bestand.json
   ```

4. **Changelog ergänzen.** `<seite>/_update/CHANGELOG.md`: neues Datenjahr,
   Auffälligkeiten, Warnungen aus der Prüfung. Das Diff zeigt, *was* sich geändert
   hat – der Changelog, *warum*.

5. **Committen.** Ein Commit pro Seite, Pfade immer explizit:

   ```
   git add <seite>/data <seite>/_update
   git diff --cached --name-only
   git commit -m "data(<seite>): Jahresupdate <jahr>"
   ```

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
  Betrifft z. B. die Hundenamen.
- **Rückwirkende Revisionen.** Die Quelle kann auch alte Jahre ändern. Wenn das
  Diff Werte weit zurück anfasst, ist das kein Fehler des Notebooks – aber im
  Changelog festzuhalten. Beide bisher umgestellten Seiten waren davon betroffen.
- **`metadata_modified` ist kein Signal für neue Daten.** Am 2026-12-02 stand das
  Feld bei allen fünf Personenwagen-Quellen auf dem aktuellen Tag, während kein
  einzelner Wert sich geändert hatte. Ob neue Daten da sind, sagt nur der
  Jahresbereich aus Schritt 1 – oder das Diff auf `data/`.
- **Die Kapitelreihenfolge folgt dem Publikationskalender.** Reihen, die
  hinterherlaufen, gehören nach hinten, damit die Seite mit den aktuellsten
  Zahlen beginnt. Auf `mcp-personenwagen` ist das das Kapitel «Motorisierung
  der Bevölkerung». Die Richtung des Nachlaufs steht fest, deshalb ist das eine
  feste Reihenfolge im Markup und keine Sortierung zur Laufzeit.
- **Nicht alle Datensätze sind gleich weit.** Bevölkerungszahlen kommen später
  als Fahrzeugzahlen. Jede JSON-Datei trägt deshalb ihren eigenen `jahre`-Vektor,
  statt einen gemeinsamen Zeitraum für die ganze Seite zu erzwingen.
- **Abgeleitete Kennzahlen gehören dokumentiert.** Wo eine Zahl nicht direkt
  publiziert ist – etwa der Motorisierungsgrad je Kreis – steht die Formel in
  `meta.json` unter `methodik`, und das Notebook prüft sie gegen die amtlichen
  Werte, soweit es die gibt.
