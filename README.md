# Kronland

Mittelalterliche Globalstrategie für Browser und iPad. Eigenständige animierte Kupferstichwelt, pausierbare Echtzeit, dynastische Herrschaft und delegierbare Verwaltung.

## Planungsgrundlagen

- [Game Design Document 1.0](docs/GDD.md)
- [Historische Kartenplanung 1250](docs/HISTORICAL-RESEARCH.md)
- [Grafikhandbuch](docs/ART-DIRECTION.md)
- [Technische Spezifikation](docs/TECHNICAL-SPEC.md)
- [Implementierungsplan 0.1](docs/IMPLEMENTATION-0.1.md)
- [Entscheidungsregister](docs/DECISIONS.md)

Interner Grafikprototyp mit drei auswählbaren Orten auf einer fiktiven Donaulandschaft. Historische Detailzuordnungen und Leistungsziele müssen validiert werden. Keine Übernahme von Originalmaterial aus Knights of Honor.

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

Für die Entwicklung gibt es `npm run dev`. Offlinebetrieb nur mit dem Produktionsbuild auf localhost oder HTTPS prüfen. Nach „Offline bereit“ im selben Browserprofil offline neu öffnen. Der Desktop-Test benötigt Python mit Playwright und Chromium unter /usr/bin/chromium. Bei laufender Vorschau im zweiten Terminal `python tests/e2e/map.py` ausführen. Er aktualisiert die Vergleichsbilder in reports/screens/.

[Prüfergebnisse und Grenzen](reports/M01.md) · [Datenstatus](research/README.md)
