# Aufgabenbestand
Status: OPEN, READY, ACTIVE, REVIEW, BLOCKED, DONE. DONE nur mit Nachweisen. Lead pflegt diese Datei; Branch/Commit/Issue je Paket ergänzen.
| ID | Owner | Status | Abhängigkeit | Schreibbereich | Ergebnis |
|---|---|---|---|---|---|
| P01 | A01 Historiker | ACTIVE | — | research/, data/history/ | 49 Ortsdossiers mit Belegen, Unsicherheiten und Rechten |
| P02 | A04 Technik | DONE | Schnittstellen A00 | package*, tsconfig*, vite*, src/app/, .github/workflows/ | lokaler Build, Testgerüst, keine Fremdrequests |
| P03 | A02 Art | ACTIVE | Grafikhandbuch | art/, public/assets/ | kohärentes Original-Stilmuster, Assetmanifest, 2D/3D-Vergleich |
| P04 | A03 Welt | ACTIVE | P01/P02 | scripts/geodata/, public/scenarios/ | validierte Geometrie, 49 Kandidaten, Routen |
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
2. Die historische P04-Freigabe wartet auf geprüfte Daten. P05 und P07–09 verwenden bis dahin ausschließlich eine Testszene. P06 auf Safari prüfen und den CI-Starttest beibehalten.
3. P10 Aktualisierungen, Storage-Verlust und Offline-Abbruch testen. P11 begleitet jede Integration und sperrt die Freigabe bis zur Geräteabnahme.

A00 besitzt zusätzlich tests/unit/fixtures.test.ts, tests/e2e/map.py, public/seal*.png, src/persistence/offline.ts, README.md, docs/HISTORICAL-RESEARCH.md und die Übernahmekorrekturen an P01/P03 nach Übergabe. Nachweise im [Meilensteinbericht](../reports/M01.md).

## Audit 001 · K001 bis K006
Basis b96331b plus bce6f8e, Integration audit/001. K001 #1 A00 sicherte alle Refs in pre-audit.bundle und den uncommitteten P02-Downgradeversuch als separaten Patch. P06 node_modules ist nur ein Arbeitslink. Sol 6.2 in drei isolierten Worktrees, Node 24, Python/Pillow, Git, Chromium und Playwright vorhanden. Unabhängiges Review lesend.

| Issue | Paket und Branch | Zusätzliche Pfade und Vertrag | Abnahme |
|---|---|---|---|
| #2 | K002 P01 audit/history | research/, data/history/, tests/unit/history*, reports/handoffs/K002.md. Schema 1 und stabile places[].id, position.longitude/latitude, reviewStatus erhalten | belegte Aussagen per sourceId, 49 Entwürfe validiert |
| #3 | K003 P02 audit/build | package*, .github/workflows/, tests/unit/build*, reports/handoffs/K003.md. npm-Skripte stabil | sauberer Checkout, CI, lokale Ressourcen |
| #4 | K004 P03 audit/art | art/ und public/assets/ ohne Altdateien, tests/unit/art*, reports/handoffs/K004.md. Transparente PNGs, Mitte als Anker, Dateinamen forest, mountain, water, terrain, keep3d | drei Vergleichsgrößen, Manifest, echter 3D-Export |
| #5 | K005 A00 nach Vorleistungen | src/, index.html, public/scenarios/, scripts/geodata/, tests/unit/atlas*, reports/handoffs/K005.md. camera(canvas, change, tap), CSS-Pixel zu Welt 1536 × 1024, unveränderte Rückgabe zoom/center | Testatlas und P04–10 einzeln bewerten |
| #6 | K006 A07/A08 nach Build | tests/e2e/, reports/qa/, lesendes Review | T01–14, drei Zoomstufen, Tag/Nacht und zwei Jahreszeiten sind verbindliche Freigabekriterien |

Stand nach PR #7. K001 nachgewiesen. K002 in Arbeit. K003 für das technische Grundgerüst abgenommen. K004 Stilnachweis erbracht, Produktgrafik offen. K005 interner Testatlas. K006 Release blockiert. P04 ACTIVE umfasst ausschließlich die Testgeometrie. A00 ergänzt tests/unit/fixtures.test.ts, tests/e2e/map.py und stress.py, reports/qa/donau/, stress.jpg und den Ergebnisbericht. A07 besitzt tests/e2e/atlas.py und die übrigen QA-Nachweise.

## Reliefatlas · Basis b306a8e
| ID | Zuständigkeit und Pfade | Abhängigkeit | Ergebnis |
|---|---|---|---|
| P04a | A03 hydro und A00 · scripts/geodata/, src/data/physical.json | Natural Earth und gültige Projektion | 184 Flusslinien, 15 Seeringe, 54 Ringe der nördlichen Adria reproduziert |
| P03b | A02 season und A00 · art/autumn/, öffentliche Varianten und Manifest | Originalgrafiken aus P03 | Zwei Herbstgrafiken und Vergleichstafel |
| P05a | A00 · scripts/plates/, src/render/, src/app/, src/ui/, Offlinekonfiguration und Tests | P04a, P03b | Beide Atlasplatten, Auswahl der Jahreszeit, Minikarte und Offlineprüfung |
| P01b | A01 sources | institutionelle und datierte Ortsbelege | Nach Agentenlimit ausstehend |
| P11a | A08 mapreview und A00 | integrierter Build | Unabhängige Geometrie- und Diffprüfung, Chromium-Läufe |

## P01b · Vertiefte Ortsdossiers
| Arbeitspaket | Zuständigkeit und Pfade | Abhängigkeit | Ergebnis |
|---|---|---|---|
| P01b-Recht | A01 dossiers · Erfurt und Meißen in data/history/, research/ | Stadtchronik und Biografien | 26b7973, örtliche Rechte und Dombau weiter offen |
| P01b-Wirtschaft | A01 history · München, Krems und Venedig in data/history/ | Institutionelle Orts- und Regionalbelege | 0c62b97, vier eingeschränkte Wirtschaftsbelege |
| P09a | A00 · src/ui/dossier.ts, src/app/, index.html, tests/e2e/atlas.py | Quellenregister und vorhandene Dossiers | 5a193ed, datierte Befunde mit einsehbaren Fundstellen |

## P04b · Verkehrsverbindungen im Atlas
| Arbeitspaket | Zuständigkeit und Pfade | Abhängigkeit | Ergebnis |
|---|---|---|---|
| P04b-Quellen | A01 history · research/verkehrsbelege.md | Institutionelle Orts- und Verkehrsbelege | Fünf Korridore quellenkritisch eingeordnet |
| P05b | A00 · data/history/corridors.json, src/data/, src/render/, src/ui/, index.html und src/app/ | P04b-Quellen, Atlasprojektion | Drei zuschaltbare Korridore, Unterscheidung nach Land und Flussraum, sichtbare Fundstellen |
| P11b | A08 mapreview und A00 · QA und tests/ | Geprüfter Produktionsbuild | Datenvalidierung, unabhängiges Rendering-Review und Chromium-Prüfung |
