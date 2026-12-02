# -*- coding: utf-8 -*-
"""Datenstand aller Seiten aus den data/meta.json auslesen.

Die Dokumentation soll den Stand nicht von Hand tragen muessen – sonst veraltet
sie, ohne dass es auffaellt. Dieses Skript liest ihn aus den Daten selbst.

    & "$env:LOCALAPPDATA\\anaconda3\\python.exe" _update\\stand.py
"""
import json
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent


def zeitraum(meta: dict) -> str:
    """Abgedeckter Zeitraum, je nach Form der meta.json."""
    if "datenjahr" in meta:                      # eine Reihe fuer die ganze Seite
        return f'{meta["startjahr"]}-{meta["datenjahr"]}'
    if "jahre" in meta:                          # Zeitraum je Datensatz
        bis = {k: v["bis"] for k, v in meta["jahre"].items()}
        von = min(v["von"] for v in meta["jahre"].values())
        neuste = max(bis.values())
        nachlauf = sorted(k for k, j in bis.items() if j < neuste)
        text = f"{von}-{neuste}"
        if nachlauf:
            text += f' (nur bis {min(bis[k] for k in nachlauf)}: {", ".join(nachlauf)})'
        return text
    return "kein Datenjahr, fortgeschriebenes Inventar"


def kennzahl(meta: dict) -> str:
    """Die eine Zahl, an der man die Seite wiedererkennt."""
    kpi = meta.get("kpi", {})
    if "bestand" in kpi:
        return f'Bestand {kpi["bestand"]:,}'.replace(",", "'")
    if "standorte" in kpi:
        return f'{kpi["standorte"]:,} Standorte'.replace(",", "'")
    return ""


zeilen = []
for ordner in sorted(WURZEL.glob("mcp-*")):
    pfad = ordner / "data" / "meta.json"
    if not pfad.exists():
        zeilen.append((ordner.name, "keine data/meta.json", "", ""))
        continue
    meta = json.loads(pfad.read_text(encoding="utf-8"))
    zeilen.append((ordner.name, zeitraum(meta), meta["stand"], kennzahl(meta)))

breite = [max(len(z[i]) for z in zeilen) for i in range(4)]
kopf = ("Seite", "Zeitraum", "Abfrage", "Leitzahl")
breite = [max(b, len(k)) for b, k in zip(breite, kopf)]
trenner = "  ".join("-" * b for b in breite)

print()
print("  ".join(k.ljust(b) for k, b in zip(kopf, breite)))
print(trenner)
for z in zeilen:
    print("  ".join(w.ljust(b) for w, b in zip(z, breite)))
print()
print("Quelle: <seite>/data/meta.json, Feld `stand` und `jahre`/`datenjahr`.")
print("Aenderungen je Seite: <seite>/_update/CHANGELOG.md")
