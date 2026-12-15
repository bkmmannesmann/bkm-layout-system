# YouTube-Dashboard

Kanalanalyse aus YouTube Studio im BKM-Design. Das Dashboard rechnet und zeichnet alles selbst.
Befüllt wird nur `daten.js`.

| Datei | Inhalt |
|:---|:---|
| `index.html` | Dashboard: Übersicht, Inhalte, Zielgruppe, Verlauf. Farben nur aus `brand.json`. |
| `daten.js` | Alle Erfassungen, älteste zuerst. Die einzige Datei, die regelmäßig geändert wird. |
| `export/` | Gebündelte Einzeldatei zum Weitergeben. Wird erzeugt, nicht eingecheckt. |

## Öffnen

`index.html` direkt im Browser öffnen. Chrome und Edge laden Schriften und Daten auch ohne Server.
Firefox sperrt Schriften aus übergeordneten Ordnern; dort über einen lokalen Server öffnen:

```bash
python3 -m http.server 8000
```

Dann `http://localhost:8000/dashboards/youtube/` aufrufen.

## Neue Erfassung

Vorschlag: einmal im Monat, im Studio immer mit dem Zeitraum **90 Tage**.

1. Im Dashboard auf **Daten erfassen**.
2. Werte aus YouTube Studio eintragen. Grau steht der zuletzt erfasste Wert; leere Felder bleiben leer.
3. Optional: Aufrufe pro Tag als CSV laden (Studio, *Erweiterter Modus*, *Aktuelle Ansicht exportieren*,
   Datei `Diagrammdaten.csv`). Damit wird die abgelesene Näherung durch echte Tageswerte ersetzt.
4. **Im Browser speichern** zeigt die Erfassung sofort, aber nur in diesem Browser.
5. **daten.js herunterladen** und die Datei in diesem Ordner ersetzen, dann committen. Erst dann sehen
   alle die Erfassung.

## Regeln für die Daten

- **Werte wie im Studio.** Nicht runden, nicht schätzen. Was das Studio nicht zeigt, ist `null` und
  erscheint als „fehlt“.
- **Zeitraum immer mitführen.** Das Studio mischt auf einer Seite 28 und 90 Tage. Jede Kennzahl und
  jede Verteilung trägt deshalb `tage`.
- **Näherungen kennzeichnen.** Aus einem Diagramm abgelesene Reihen tragen `genauigkeit: "naeherung"`
  und werden im Dashboard so markiert. Der CSV-Export setzt `"export"`.
- **Abgeschnittene Titel bleiben abgeschnitten**, bis jemand den vollen Titel aus der Videoliste einträgt.
- **Befunde sind abgeleitet.** Die Karten unter „Befunde“ rechnen aus den erfassten Werten und nennen
  ihre Rechnung. Sie werden nicht von Hand geschrieben.

## Stand der ersten Erfassung (14.12.2026)

Aus sieben Screenshots übernommen. Offen und im Dashboard als fehlend oder Näherung markiert:

- Altersgruppe 65+ war nicht sichtbar. Die übrigen Gruppen ergeben 94,7 %.
- Aufrufe pro Tag und Zuschauer pro Monat sind aus den Diagrammen abgelesen und auf die Summen
  normiert, die das Studio nennt: 328.052 für 90 Tage, 86.084 für 28 Tage.
- Die Aktivitäts-Heatmap zeigt im Studio nur Farbstufen. Die fünf Stufen sind abgelesen.
- Die Upload-Empfehlung stammt aus TubeBuddy, nicht aus YouTube Studio.
- Abonnenten: Die Übersicht nennt +7 für 90 Tage, die Inhalte-Seite +8 für 28 Tage. Beides steht so
  im Studio und wird nicht abgeglichen.

## Weitergeben

```bash
python3 scripts/build_youtube_dashboard.py
```

Erzeugt `dashboards/youtube/export/youtube-dashboard.html` mit eingebetteten Schriften, Logo und Daten.
Vor der Weitergabe außerhalb von BKM die Schriftlizenz klären, siehe `assets/fonts/README.md`.

Vor dem Commit:

```bash
python3 scripts/check_brand_drift.py dashboards/youtube/
```
