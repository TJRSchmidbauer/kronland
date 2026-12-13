# Reliefatlas · Fortsetzung von Audit 001

Anwendungsstand f6513fc auf audit/001. [Sommer](07-atlas-uebersicht.jpg), [Herbst](10-atlas-herbst.jpg) und [Ortsdossier](08-atlas-dossier.jpg).

## Änderungen und unabhängige Prüfung

Die Gewässer wurden mit GDAL aus den in scripts/geodata/sources.json fixierten Natural-Earth-Archiven ausgeschnitten. A08 reproduzierte 184 Flusslinien, 15 Seeringe und 54 Ringe der nördlichen Adria exakt. Die geschlossene Geometrie und die Atlasgrenzen werden in Vitest geprüft. Historische Flussläufe oder Herrschaftsgrenzen bleiben ungeklärt.

Die Atlasplatten verbinden ein farbig schraffiertes Relief und Originalillustrationen. Im Herbst wechseln Bäume und Felder auf eigene Grafiken. Beide WebPs liegen bei jeweils etwa 2,1 MB. Auf Befund des unabhängigen Reviews wurde das Workbox-Limit pro Datei auf 4 MiB gesetzt. Beide Dateien stehen im Precache. Der Minikarten-Klick rechnet seit dem Review vom inneren Kartenrand aus. A08 prüfte Code und Daten. A00 führte die Browserläufe aus.

A03 und A02 lieferten lokale Zwischenstände für Geometrie und Grafik. Beide Arbeitsläufe wurden durch das Agentenlimit unterbrochen. A00 validierte und übernahm die Dateien in 0a74f3a. A01 konnte die begonnene historische Vertiefung bis zum Limit nicht als geprüfte Übergabe liefern.

## Tests

- npm run lint, npm test mit 13 Tests und npm run build einschließlich TypeScript erfolgreich. Der Service Worker enthält 34 Precache-Einträge mit rund 7,53 MiB.
- tests/e2e/atlas.py, Linux Chromium 156.0.8078.79, 1180 × 820, emulierter Touch, Exit 0. Sommer und Herbst ändern das Kartenbild. Der Minikarten-Tap verschiebt die Kamera. Alle 49 Dossiers öffnen, und Regensburg zeigt die Quellenangabe. WebGL-Kontextverlust und Wiederanlauf über die Oberfläche geprüft. Offline-Neustart und Wechsel zum Herbstatlas erfolgreich. [Netzwerkprotokoll](netzwerk.json) mit 34 lokalen URLs und ohne Ladefehler.
- tests/e2e/map.py unter denselben Bedingungen, Exit 0. 20 Pinch-Paare, 30 Panelzyklen, Kartenmodus, Pan, Orientierung, Pause und erneutes Offline-Öffnen. Reduzierter Modus mit rund 83,3 ms Median, 100 ms p95 und 116,7 ms Maximum bei 60 Browserintervallen. Das Leistungsziel auf dieser Umgebung bleibt offen.
- tests/e2e/stress.py, Exit 0. [350 synthetische Gebiete](stress.jpg) und 60 Zoomschritte. Zeit vom Klick bis zum nächsten requestAnimationFrame in ms für Median, p95 und Maximum 190,3 / 250,3 / 388,2. Der frühere Auditlauf lag bei 231,7 / 339 / 381,9 ms. Einzelmessungen in derselben Cloud-Umgebung erlauben keine Aussage zur iPad-Leistung. Der JavaScript-Heap lag bei 11,75 MB vor und 11,86 MB nach dem Lauf.
- Für den statischen Atlas hält Pixi den Ticker an und zeichnet nach Änderungen. Kantenglättung per WebGL-MSAA wurde deaktiviert. Die Rasterplatten bleiben hochauflösend.

iPad und Safari, Langzeitprofil, historisch geprüfte Geometrie sowie die historische Gesamtabnahme stehen aus. Der vorliegende Stand ist eine interne Karteniteration.
