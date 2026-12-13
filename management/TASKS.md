# Aufgabenbestand
Status: OPEN, READY, ACTIVE, REVIEW, BLOCKED, DONE. DONE nur mit Nachweisen. Lead pflegt diese Datei; Branch/Commit/Issue je Paket ergänzen.
| ID | Owner | Status | Abhängigkeit | Schreibbereich | Ergebnis |
|---|---|---|---|---|---|
| P01 | A01 Historiker | ACTIVE | — | research/, data/history/ | 49 Ortsdossiers mit Belegen, Unsicherheiten und Rechten |
| P02 | A04 Technik | REVIEW | Schnittstellen A00 | package*, tsconfig*, vite*, src/app/, .github/workflows/ | lokaler Build, Testgerüst, keine Fremdrequests |
| P03 | A02 Art | ACTIVE | Grafikhandbuch | art/, public/assets/ | kohärentes Original-Stilmuster, Assetmanifest, 2D/3D-Vergleich |
| P04 | A03 Welt | BLOCKED | P01/P02 | scripts/geodata/, public/scenarios/ | validierte Geometrie, 49 Kandidaten, Routen |
| P05 | A04 Renderer | ACTIVE | P02/P03/P04 | src/render/ | Layer, Culling, LOD, Kartenmodi |
| P06 | A05 UX | REVIEW | P02, Kameravertrag | src/input/ | Pan/Pinch/Tap, Cancel, Bounds |
| P07 | A04 Renderer | ACTIVE | P05/P03 | src/render/settlements/ | drei Stadtgrößen, Labels, Auswahl |
| P08 | A04 Renderer | ACTIVE | P05/P03 | src/render/animation/ | Wasser, Rauch, Heer, reduzierte Bewegung |
| P09 | A05 UX | ACTIVE | P05/P06 | src/ui/ | funktionales HUD, Ortspanel, Pause |
| P10 | A06 Engine | ACTIVE | P02/P09 | src/persistence/, src/simulation/, public/sw* | Offline, Basiszeit und Zustand |
| P11 | A07 QA | ACTIVE | P04–P10 | tests/, reports/ | T01–T14, echte Gerätedaten oder Blocker |
A08 Reviewer: read-only Reviews je Paket, keine Selbstfreigabe. Lead darf Pfade vor Vergabe präzisieren; Überschneidungen explizit auflösen. Testdateien pro Spezialist nur im zugewiesenen Unterordner; QA besitzt übergreifende Tests.

Startbasis e8bb7f8, Branches task/P01 bis task/P03 und task/P06. P02 zusätzlich .gitignore, index.html, eslint.config.js und tests/unit/bootstrap*. P03 ohne art/terrain/. P06 zusätzlich tests/unit/camera*. A00 integriert auf dev/kupfer und übernimmt dort Terrainmuster (art/terrain/, public/terrain/), P05/P07–10 als internen Testausschnitt einschließlich src/app/, index.html, vite.config.ts und P11 Desktopprüfungen. Kein historischer P04-Ersatz.

## Reihenfolge nach dem ersten Grafiktest
1. P01 und P03 parallel weiterführen. Belegprüfung für Kelheim und Straubing, Abgleich der Stadtbilder mit datierten Bautypen und vorberechneter 3D-Variante.
2. P04 wartet auf geprüfte Daten und Geometrieschema. P05 und P07–09 verwenden bis dahin ausschließlich eine Testszene. P06 auf Safari prüfen, P02 in CI bestätigen.
3. P10 Aktualisierungen, Storage-Verlust und Offline-Abbruch testen. P11 begleitet jede Integration und sperrt die Freigabe bis zur Geräteabnahme.

A00 besitzt zusätzlich tests/unit/fixtures.test.ts, tests/e2e/map.py, public/seal*.png, src/persistence/offline.ts, README.md, docs/HISTORICAL-RESEARCH.md und die Übernahmekorrekturen an P01/P03 nach Übergabe. Nachweise im [Meilensteinbericht](../reports/M01.md).
