# Verkehrsverbindungen im Atlas

Anwendungsstand 2ca0027. [Alle Verbindungen](11-verkehrsverbindungen.jpg) · [Goldener Steig mit Fundstelle](12-goldener-steig.jpg)

A01 history trug die Belege im separaten Worktree history/routes zusammen. A00 integrierte die Recherche als 4fab92a und die Kartendarstellung als 2ca0027. Der Atlas zeigt drei Abschnitte des geplanten Verkehrsnetzes. Die gestrichelten Linien sind schematisch und unterscheiden Landkorridore vom Donauraum. Bei Auswahl einer einzelnen Verbindung bleiben die übrigen Linien abgeschwächt sichtbar. Das Panel nennt Quelle, Zeit und Grenzen des Belegs. Rhein und Brenner bleiben im Recherchebestand, bis die für die Karte vorgesehenen Etappen fachlich belastbar sind. Für ein Verkehrsnetz aller 49 Dossiers fehlen weitere Belege. [Quellen](../../../research/verkehrsbelege.md)

A08 mapreview reproduzierte in Pixi einen Fehler, bei dem der zweite Strich keine Pfadgeometrie enthielt. A00 zeichnet Kontur und Farbstrich separat und vergrößerte die Lücke, damit sich die abgerundeten Enden der Konturen nicht berühren. A08 bestätigte die Korrektur anhand der Pixi-Zeichenbefehle und führte beide neuen Unit-Tests aus.

## Tests

- npm run lint, npm test mit 15 Tests, npm run build einschließlich TypeScript und git diff --check erfolgreich. Der Service Worker enthält 34 Precache-Einträge. Vite weist auf den Hauptchunk von rund 503 kB vor Kompression hin.
- tests/e2e/atlas.py im Produktionsbuild, Linux, Chromium 156.0.8078.79, 1180 × 820, emulierter Touch. Exit 0. Das Einblenden der Wege änderte das Kartenbild außerhalb des Panels. Die Auswahl des Goldenen Steigs zeigte die Fundstelle. Rückkehr zur Donaustudie blendete das Steuerelement aus. Alle 49 Ortsdossiers und der Neustart nach WebGL-Kontextverlust blieben bedienbar.
- Nach dem Neustart wurde das Netzwerk abgeschaltet und der Atlas in einem neuen Tab geöffnet. Die Wege ließen sich einblenden und das Wiener Stadtrecht von 1221 war sichtbar. Das [Netzwerkprotokoll](netzwerk.json) enthält 34 lokale URLs ohne Ladefehler oder Fremdverbindungen.

Safari auf einem iPad, zweistündige Stabilitätsprüfung und historisch nachvollziehbarer Verlauf aller Etappen bleiben offen.
