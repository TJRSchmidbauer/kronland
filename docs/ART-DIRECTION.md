# Kronland — Grafikhandbuch 1.0
## Leitbild
Ein lebendig gewordener kolorierter Kupferstich. Historische Atlanten und Städtepanoramen (z.B. Merian, Braun/Hogenberg) als Stilreferenz, nicht als unkritische historische Rekonstruktion oder kopierte Spielgrafik. Eigenständige Identität, keine Originalressourcen aus Knights of Honor. Natürlich kolorierte Landschaft, präzise Linien, Schraffuren und ruhige Bewegung. Kein greller Comiclook, kein sichtbares Hex-/Quadratraster, kein übermäßiger Sepiafilter.
## Farben
| Funktion | HEX |
|---|---|
| Pergament | #D8C9A6 |
| Tiefland | #B9AE83 |
| Wald | #788060 |
| Nadelwald | #5A634A |
| Gebirge | #A39987 |
| Gewässer | #78979C |
| Dachziegel | #A46F4E |
| Schraffur | #544B3B |
| Menüflächen | #262925 |
| Altgold | #C0A16B |
| Burgrot | #783E36 |
| Königsblau | #495F73 |
UI-Text helles Pergament #EEE2C8, sekundär #B9B2A0 (Entwurfswerte). Status nicht ausschließlich über Farbe; zusätzlich Symbole, Muster und Text. Textkontraste prüfen.
## Karte und Perspektive
Feste schräg aufsichtige/isometrisch inspirierte Ansicht, keine freie Kameradrehung. Physisch plausible Topografie, bewusst übergroße Gebäude und Armeen. Perspektive, Blickrichtung und Lichteinfall für alle Assets einheitlich (Vorschlag: Licht von links oben). Handkolorierte Reliefschraffuren, Baumgruppen, Felder, natürliche Küsten, blaue Flüsse und feine Wege. Keine heutige Straßen- oder Staatsgrenzenkarte. Politische Grenzen optional; Landschaftsansicht bleibt farblich natürlich. Politische, geografische und später Wirtschafts-/Militär-/Religionsansichten.
## Detailstufen
Kontinent: Namen, Herrschaften, wichtige Städte und Armeen; regionale Ansicht: Dörfer, Wälder, Straßen, Karawanen, Burgen; Stadtumland: zusätzliche Architektur, Bewohner, Felder und Tiere. Nahtlose Überblendung und Beschriftungsprioritäten. Stadtansicht als separate Detailansicht mit erhaltenem Kartenzustand. Auswahlflächen bleiben auch bei kleinen sichtbaren Symbolen gut bedienbar.
## Architektur
Mischverfahren ausdrücklich bestätigt: modulare 2D-Illustrationen plus vorberechnete 3D-Modelle mit Kupfersticheffekt; kein aufwendiges Echtzeit-3D als Pflicht. Alle Ausgabegrafiken einheitlich kolorieren und schraffieren, gemeinsame Schatten, Blickwinkel und Größenregeln. Regionale Architektur; keine späteren Gebäude in Szenarien vor Bauzeit. Städte wachsen deterministisch anhand Entwicklungszweigen, Bevölkerung und Spezialisierung; keine springende Zufallsanordnung bei jedem Laden. Individuelle Wahrzeichen großer Städte nur historisch geprüft.
Langfristige Asset-Ziele: 6–8 Architekturstile, 30–40 Wohnhaustypen, 20–30 Wirtschaftsgebäude, 15–20 Burgen, 12–16 Kirchen/Klöster, 20–25 Mauermodule, 30–50 Wahrzeichen, 40–60 Vegetationselemente, 15–25 Militärgrundmodelle. Umfang erst nach Prototyp validieren.
## Animation
Dezentes Wasser, Schiffe, Händler/Fuhrwerke, Soldatenverbände, Rauch, Feuer, Bewohner, Tiere, wehende Banner. Jahreszeiten verändern Felder, Vegetation und Schnee; Tag/Nacht separat vom schnellen Spielkalender. Wettereffekte transparent und sparsam; Schatten bevorzugt vorberechnet. Keine blinkenden Daueranimationen. Bei reduzierter Bewegung/Leistung Partikel und dekorative Animationen abschalten, relevante Bewegung sichtbar halten.
## UI
Dunkle Flächen, feine goldene Linien, historische Serifenschrift für Titel und moderne gut lesbare Schrift für Zahlen/Funktionstexte; konkrete lokal lizenzierte Fonts erst nach Vergleich auswählen. Keine externen Fonts/CDNs. Eigenes Logo und konsistentes Wappensystem. Kopfzeile: Reich, Gold, Nahrung, Ansehen, Stabilität, Datum, Pause/Geschwindigkeit. Untere Hauptnavigation: Hof, Reich, Militär, Diplomatie, Forschung, Chronik, Berater. Minikarte und Kartenmodus. Mindestens 80 % Kartenfläche im normalen Spielbetrieb als Ziel, Detailpanels einklappbar. Kein Hover-Zwang. Touchflächen mindestens 44×44 CSS-Pixel als Entwurfsziel, ausreichende Abstände, klarer Fokus und sichtbarer Auswahlzustand.
## Bedienung
Ein Finger verschiebt Karte; Tippen wählt; Zweifingerzoom um den Gestenmittelpunkt; Armee auswählen und Ziel bestätigen; sichtbare Kontextmenüs und Schließen-Schaltflächen; keine wesentliche Funktion ausschließlich per Langdruck. Querformat, System-Safe-Areas berücksichtigen. Optional Pencil/Tastatur. Rückgängig vor verbindlicher Befehlsausführung. Bei Hochformat verständlicher Hinweis statt kaputtem Layout.
## Asset-Pipeline
Originale getrennt von optimierten Runtime-Dateien; Quellen-/Lizenzmanifest, Versionsnummer, IDs, Pivot-/Ankerpunkt, Bounds, Detailstufe, Stilregion, Epoche und Varianten. PNG/WebP/SVG je nach geeigneter Darstellung, komprimierte Texturatlanten nach Laufzeittest; keine ungeprüften Fremdmaterialien. Transparenz und Farbsäume prüfen. Audio lokal, separate Lautstärke für Musik, Effekte und Ambiente.
## Abnahme
Mindestens drei Stadtgrößen; kohärentes Set aus Stadt, Burg, Dorf, Wald, Gebirge, Feld, Fluss und Heer. Vergleichscreenshots bei drei Zoomstufen, Tag/Nacht und mindestens zwei Jahreszeiten. Touch-Lesbarkeit, konsistente Schatten, keine Überlagerung wichtiger Labels, keine anachronistischen Wahrzeichen. Echte iPad-Screenshots und Leistungsmessung erforderlich. Ziel 60 FPS, reduzierter Modus stabile 30 FPS; nicht bereits nachgewiesen. Das Handbuch legt Stilregeln fest, enthält noch keine fertigen Grafikdateien.
