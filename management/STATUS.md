# Projektstatus · 13.12.2026
[PR #7](https://github.com/TJRSchmidbauer/kronland/pull/7) enthält die gesicherten lokalen Ergebnisse aus M01 und die Korrekturen zum [Audit 001](../reports/AUDIT-001.md). Auf audit/001 läuft der geprüfte Anwendungsstand ca58d3f mit zwei Kartenblättern. GitHub Actions hat den [Build mit Chromium-Prüfung](https://github.com/TJRSchmidbauer/kronland/actions/runs/49091228839) bestanden.

49 datierte Ortsbefunde, 33 historische Namensformen, 49 erste politische Befunde und 43 Bauwerkseinträge für 39 Orte. Die Ortsanker sind Annäherungen. Für übergeordnete Herrschaft fehlen alle 49 vollständigen Zuordnungen. P04 bleibt für historische Geometrie gesperrt. Der Testatlas verwendet eigens berechnete Spielzellen.

Keine Freigabe für 0.1. Die nächsten Schritte sind iPad-Profiling und Touchabnahme, quellenkritische Vertiefung der Rechtsverhältnisse und physische Geodaten. [Prüfbericht](../reports/AUDIT-001-RESULTS.md) · [Aufgaben](TASKS.md) · [Risiken](KNOWN-ISSUES.md) · [Übergaben](HANDOFF.md)

## Reliefatlas
Der Anwendungsstand f6513fc ergänzt moderne physische Orientierung aus Natural Earth, eigenständige Herbstgrafiken und eine Minikarte. Der Atlas rendert bei Bedarf. Der Donauausschnitt animiert weiterhin im laufenden Modus. Die Spielgebiete bleiben schematisch. [Testnachweise](../reports/qa/atlas-relief/README.md)

## Vertiefte Ortsdossiers
Die fünf überarbeiteten Dossiers betreffen Erfurt, Meißen, München, Krems und Venedig. Der Atlas zeigt datierte Namens-, Rechts-, Wirtschafts- und Baubefunde mit aufklappbaren Fundstellen. Die Prüfung umfasst die Quellen, die Dossieranzeige und den Offline-Neustart. Die historische Gesamtfreigabe bleibt offen. [Quellenarbeit](../research/erfurt-und-meissen.md) · [Prüfprotokoll](../reports/qa/ortsbelege/README.md)

## Verkehrsverbindungen
Drei quellenbasierte Verbindungen sind als eigene Ebene zuschaltbar. Die Linien zeigen schematische Verkehrsräume. Bei Rhein und Brenner fehlen für die vorgesehenen Strecken noch ausreichende ortsbezogene Belege zum Stichtag. Das Netz bleibt in Arbeit. [Recherche](../research/verkehrsbelege.md) · [Prüfprotokoll](../reports/qa/verkehrswege/README.md)

## Fuhrwerk auf dem Donaublatt
Das Fuhrwerk folgt einer illustrierten Straße und reagiert auf Pause und „Bewegung reduzieren“. Die PNG-Datei liegt im Offline-Cache und ist mit Pillow reproduzierbar. [Prüfprotokoll](../reports/qa/fuhrwerk/README.md)
