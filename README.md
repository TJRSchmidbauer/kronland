# Kronland

Mittelalterliche Globalstrategie für Browser und iPad. Eigenständige animierte Kupferstichwelt, pausierbare Echtzeit, dynastische Herrschaft und delegierbare Verwaltung.

## Planungsgrundlagen

- [Game Design Document 1.0](docs/GDD.md)
- [Historische Kartenplanung 1250](docs/HISTORICAL-RESEARCH.md)
- [Grafikhandbuch](docs/ART-DIRECTION.md)
- [Technische Spezifikation](docs/TECHNICAL-SPEC.md)
- [Implementierungsplan 0.1](docs/IMPLEMENTATION-0.1.md)
- [Entscheidungsregister](docs/DECISIONS.md)

Interner Grafikprototyp mit drei Orten auf einer fiktiven Donaulandschaft und 49 auswählbaren Ortsdossiers im Testatlas. Historische Detailzuordnungen und Leistungsziele müssen validiert werden. Keine Übernahme von Originalmaterial aus Knights of Honor.

## Entwicklung mit Codex

1. Repository in Codex öffnen.
2. [AGENTS.md](AGENTS.md) und [Startauftrag](management/CODEX-START.md) lesen lassen.
3. Lead startet die erste Arbeitswelle nach [Masterplan](management/MASTERPLAN.md).

[Aufgaben](management/TASKS.md) · [Status](management/STATUS.md) · [Qualitätsprüfungen](management/QUALITY-GATES.md) · [Übergaben](management/HANDOFF.md) · [Risiken](management/KNOWN-ISSUES.md) · [Agentenrollen](agents/)

Die Rollen sind Arbeitsanweisungen, keine automatisch gestarteten Agenten. Der Lead prüft verfügbare Funktionen und dokumentiert echte Ergebnisse.

## Grafiktest lokal starten
Node 22.12+ innerhalb der 22er-Reihe oder Node 24 verwenden. Im Repository nacheinander ausführen.

```sh
npm ci
npm run lint
npm test
npm run build
npm run preview -- --host 127.0.0.1
```

Im Querformat http://127.0.0.1:4173/ öffnen. Die Karte mit einem Finger bewegen, mit zweien zoomen und eine Stadt antippen. Pause hält die Animationen an. Die farbigen Testgebiete sind frei erfunden. Es läuft keine strategische Simulation.

Für die Entwicklung gibt es `npm run dev`. Offlinebetrieb nur mit dem Produktionsbuild auf localhost oder HTTPS prüfen. Nach „Offline bereit“ im selben Browserprofil offline neu öffnen. Der Desktop-Test benötigt Python mit Playwright und Chromium unter /usr/bin/chromium. Bei laufender Vorschau im zweiten Terminal `python tests/e2e/map.py` ausführen. Der Lauf aktualisiert reports/qa/donau/.

[Prüfergebnisse und Grenzen](reports/AUDIT-001-RESULTS.md) · [Datenstatus](research/README.md)

Über „Atlas · 49 Orte“ zum schematischen Kartenblatt wechseln. Im Ortsregister einen Eintrag wählen und im Panel „Ortsbeleg“ öffnen. „Herbst“ und „Nacht“ schalten die jeweilige Farbstudie ein und aus. Die [Grafiktafeln](art/k004/) vergleichen Illustration und Blender-Render.

Bei laufender Vorschau prüft `python tests/e2e/atlas.py` zusätzlich alle Ortsdossiers und den Neustart nach WebGL-Verlust. Für beide Tests kann KRONLAND_URL die lokale Vorschauadresse ersetzen. `python tests/e2e/stress.py` baut einen separaten, temporären 350-Orte-Datensatz und startet einen eigenen lokalen Prüfserver.

Der Atlas zeigt Gelände und Gewässer auf Basis von Natural Earth. Über die Minikarte mit sichtbarem Ausschnitt lässt sich die Hauptkarte zentrieren. Die Erzeugung der lokalen Kartenplatten ist unter [scripts/plates](scripts/plates/README.md) beschrieben.

Im Atlas blendet **Wege** eine separate Ebene für drei Verkehrsverbindungen ein. Über die Liste lässt sich ein Korridor hervorheben und seine Fundstelle lesen. Die gezeichneten Linien sind schematisch. [Historische Recherche](research/verkehrsbelege.md)
