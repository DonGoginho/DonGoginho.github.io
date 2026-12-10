# Änderungsprotokoll – ogd-topdownloads

Was sich bei jedem Datenupdate geändert hat und was dabei aufgefallen ist.
Das `git diff` auf `../data/` zeigt, **was** sich geändert hat – hier steht, **warum**.

Neueste Einträge oben.

---

## 2026-12-10 – Client-Tabelle auf 50 Zeilen, sortierbar

Die Tabelle «Stärkste Clients» zeigte 15 Zeilen und war damit eine Momentaufnahme
der Spitze. `TOP_CLIENTS` steht jetzt auf 50; die Tabelle läuft im bestehenden
Scroll-Container (`max-height: 620px`, sticky Kopfzeile) und die Spaltenköpfe
sortieren – Client, Abrufe, Anteil, Datensätze, Tage. Erst damit lässt sich die
Tabelle überhaupt befragen: nach Tagen sortiert stehen die Dauerläufer oben, nach
Datensätzen die breiten Abholer.

Umgesetzt mit derselben Mechanik wie die Rangliste (`th.sortable`, `data-feld`,
`.sort-arrow`), aber mit eigenem Sortierzustand, damit die zwei Tabellen
unabhängig bleiben. Neu ist nur eine CSS-Regel: ein sichtbarer Fokusrahmen auf
sortierbaren Spaltenköpfen, der beiden Tabellen zugutekommt.

Die Top-50 decken 2026 79.4 % aller Abrufe ab (2025: 93.8 %) – der Katalog
verteilt sich auf mehr Clients als im Vorjahr.

Nachgeführt sind auch die Beschreibungen: das Notebook (neuer Abschnitt «Ein
Abruf ist kein Download», `OGD_DOWNLOADS_NUR_CACHE=1` in Schritt 1, die
Client-Tabelle in der Abnahme-Checkliste in Schritt 5), `../README.md`,
`CLAUDE.md` und `../../_update/JAHRESUPDATE.md`.

Dabei korrigiert: `meta.json` übernahm als `stand` das Tagesdatum des Laufs.
Ein Lauf mit `OGD_DOWNLOADS_NUR_CACHE=1` – also Arbeit an Text oder Gestaltung,
ohne neuen Download – wies damit einen Datenstand aus, den die Dateien im Cache
nicht hergaben. `STAND` kommt jetzt aus der Änderungszeit der jüngsten
Jahresdatei. Bei einem Lauf mit Download ändert das nichts.

## 2026-12-03 – Schriftmaßstab der Vorlage übernommen

Die Seite startete mit dem Maßstab der Geschwisterseiten (16px Grundschrift,
Kartentitel 1.25rem, Labels 0.85rem). Darin brach die fünfte Kennzahlkachel in
eine zweite Zeile um, und die Seite trug deutlich weniger Zahlen pro Bildschirm
als die Vorlage `ogd_top_downloads.html`.

Übernommen ist jetzt deren Maßstab: 15px Grundschrift bei `line-height: 1.55`,
Kartentitel 0.95rem/700 statt 1.25rem/900, Kapiteltitel 1.3rem, Labels, Notizen
und Tabellen 0.72–0.82rem, dazu engere Innenabstände in Karten und Kacheln.
Nicht übernommen ist die Schriftfamilie: Inter bleibt, weil die
Design-Vorgabe und die übrigen Seiten darauf stehen.

Die Kachelzeile ist dafür von `grid` mit `auto-fit, minmax(180px, 1fr)` auf
`flex` mit `nowrap` und `flex: 1 1 0` umgestellt. Damit steht sie auf einer
Reihe, unabhängig davon, wie viele Kacheln eine Ansicht hat; unter 760px bricht
sie auf zwei Spalten, unter 430px auf eine.

Offen geblieben ist die Breite: die Vorlage läuft auf 1180px, diese Seite auf den
888px, die für alle Seiten hier gelten.

---

## 2026-12-03 – Erster Lauf, Seite neu

Neue Seite. Datengrundlage sind die Jahresdateien 2025 und 2026 des Datensatzes
`prd_ssz_ogd_katalog_downloads`; 2025 ist abgeschlossen, 2026 reicht bis zum
2. Dezember. Alle harten Prüfungen bestanden, keine Warnungen.

| | 2025 | 2026 |
|---|---|---|
| abgedeckt bis | 31.12. | 02.12. |
| Tage mit Daten | 365 | 336 |
| Abrufe | 2'068'681 | 2'865'532 |
| Abrufe pro Tag | 5'668 | 8'528 |
| Nachgefragte Pfade | 6'461 | 8'271 |
| Nachgefragte Datensätze | 1'559 | 1'936 |
| Verschiedene Clients | 6'410 | 25'980 |

Auf dem gemeinsamen Fenster (1. Januar bis 2. Dezember) stehen 1'902'707 Abrufe
in 2025 gegen 2'865'532 in 2026, also **+51 %** bei gleich langem Zeitraum.

**Was auffällt**

- **Die Zahl der Clients hat sich vervierfacht**, von 6'410 auf 25'980, während die
  Abrufe nur um die Hälfte zugenommen haben. Das ist mit hoher
  Wahrscheinlichkeit keine Zunahme an Nutzenden, sondern an Bots, die ihre
  Versionsnummer variieren – jede Variante zählt als eigener User-Agent. Die
  Kennzahl steht deshalb auf der Seite mit diesem Vorbehalt.
- **Die Spitze ist eine einzelne Messreihe.** Stärkste Datei 2026 ist
  `messwerte_tiefenbrunnen_seit2007-heute.parquet` aus
  `sid_wapo_wetterstationen` mit 182'214 Abrufen, 6.4 % des ganzen Katalogs.
  Deren Monatsreihe hat im April einen Ausschlag auf 126'891 – ein einzelner
  Monat trägt zwei Drittel des Jahreswerts dieser Datei. Das sieht nach einem
  Dienst aus, der zeitweise sehr kurz getaktet gepollt hat.
- **Die Nachfrage ist stark konzentriert.** Die 50 stärksten von 8'271 Pfaden
  machen 35 % aller Abrufe, die stärksten 500 zwei Drittel.
- **Rund 0.3 % der Logzeilen tragen eine UUID statt eines Datensatznamens.**
  Sie erscheinen in der Rangliste unter dieser UUID und fehlen in der
  Namensraum-Auswertung, weil sie keinen Unterstrich enthalten. Die Grössenordnung
  ist gering; der Vorbehalt steht in der Methodik.

**Nicht übernommen**

Die Seite ist eine Überarbeitung einer freistehenden Auswertung, die mit einem
Generator (`build.py` plus `body.html`, `style.css`, `app.js`) eine einzelne
grosse HTML-Datei erzeugte. Übernommen wurden Auswertung und Texte, nicht die
Technik:

| | vorher | hier |
|---|---|---|
| Aufbau | Generator mit vier Quelldateien | Notebook schreibt `data/*.json`, eine Seite liest sie |
| Daten | im HTML eingebettet | vier JSON-Dateien, rund 90 kB |
| Diagramme | selbst gezeichnetes SVG | Chart.js 4, wie die übrigen Seiten |
| Gestaltung | eigenes Theme mit Hell-/Dunkelmodus | zuericssstyle und zuericolors, kein Dunkelmodus |
| Strukturprüfung | `check_page.py` | entfällt, die Seite hat keine Platzhalter mehr |

Der Dunkelmodus ist bewusst weggefallen: keine der übrigen Seiten hat einen, und
das Erscheinungsbild von Statistik Stadt Zürich ist hell.
