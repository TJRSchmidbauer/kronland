# Implementierungsplan 0.1 — Der lebendige Kupferstich
## Auftrag
Erster Meilenstein ist eine optisch überzeugende, flüssige und bedienbare Karte; keine vollständige Wirtschaft, Kampf-, Dynastie- oder Diplomatiesimulation. Das erste geplante Szenario umfasst 49 Provinzkandidaten eines größeren Mitteleuropa-Ausschnitts. Ein kleiner interner Grafiktestausschnitt ist zulässig, ersetzt aber nicht das Szenarioziel. Historisch ungeprüfte Testdaten explizit markieren.
## Vorgesehene Repository-Struktur
```
docs/
src/app/
src/render/
src/ui/
src/input/
src/simulation/
src/data/
src/persistence/
src/audio/
public/assets/{terrain,settlements,units,ui,fonts,audio}/
public/scenarios/central-europe-1250/
tests/{unit,e2e,fixtures}/
scripts/
```
## Arbeitspakete (Reihenfolge und Abhängigkeiten)
| ID | Aufgabe | Ergebnis/Abnahme |
|---|---|---|
| P01 | Historische Recherche vertiefen | 49 Kandidaten, Quellenregister, Datums- und Statusprüfung; ungeklärte Punkte separat; siehe HISTORICAL-RESEARCH.md |
| P02 | Projektgrundlage | TypeScript/Vite/PixiJS lokal, Lockfile, Build, Tests und CI; leere lauffähige App ohne externe Requests |
| P03 | Grafikstil-Muster | Originale Terrain-, Gebäude- und Heeressprites, einheitliche Schraffur/Farbgebung/Perspektive; Vergleich von handgezeichnet und vorberechnet |
| P04 | Geodatenpipeline | Lizenzierte Physikdaten, Projektion, vereinfachte Flüsse/Relief, 49 Kandidatenpolygone, Karten- und Quellenmanifest; Validierung |
| P05 | Kartenrenderer | Terrainlayer, Flüsse, Wälder, Berge, Straßen, Kacheln und Culling; politische/geografische Ansicht |
| P06 | Kamera und Touch | Pan, Pinch um Mittelpunkt, Tap, Bounds, keine versehentliche Auswahl, Keyboard optional; Safari-Tests |
| P07 | Siedlungsdarstellung | Mindestens drei Stadtgrößen, Burg, Dorf, regionale Varianten, label collision, Auswahl; sichtbare Datenherkunft |
| P08 | Bewegte Welt | Repräsentative Heeresanimation, Karawane, Wasser/Rauch; dekorative Animationen abschaltbar; keine vorgetäuschte KI |
| P09 | HUD und Panels | Dunkel/Gold, Reich/Datum/Tempo, Minikarte, Ortsinfo, Kartenmodus, sichtbare Pause; nur implementierte Controls aktiv, andere eindeutig als später kennzeichnen |
| P10 | PWA und Basiszustand | Offline-Manifest, Installationsstatus, lokale Kamera/Einstellungen, Pausieren bei Hintergrund, versionierte Daten |
| P11 | Performance und Abnahme | Realgerät iPad, Touch-E2E, 30/60-FPS-Ziele, Speicher- und Netzwerktests, mindestens 2h Test, Screenshots und Befundliste |
P01–P03 können parallel vorbereitet werden; P04 benötigt Datenfreigabe, P05/P06 Grundlage, P07/P08 Grafikpipeline, P09 echte Rendererzustände, P10/P11 integrierten Build. Historische Freigabe und Grafikqualität sind getrennte Gates.
## Definition of done 0.1
- Stimmige kolorierte Kupferstich-Landschaft, keine sichtbaren Raster, keine fremden Spielgrafiken.
- Größerer Mitteleuropa-Ausschnitt; geografisch plausible Flüsse/Gebirge und Spielprovinzen. Ungeprüfte historische Zuordnungen sichtbar als Entwurf gekennzeichnet.
- Fließende Kartenbewegung und zuverlässiger Zweifingerzoom; wiederholte Wechsel zwischen Zoomstufen ohne Sprünge oder Fehlauswahl.
- Drei unterscheidbare Stadtgrößen, Burgen, Wälder, Berge, Felder, Flüsse und animierte Truppenverbände; Wasser/Rauch; einheitliche Beleuchtung.
- Geografischer und politischer Modus; einzelne Orte auswählbar; Ortspanel mit realen Daten des Szenarios.
- Alle sichtbaren aktiven Schaltflächen erfüllen ihre Funktion. Keine leeren Menüs als vermeintlich fertige Features.
- Lokale Assets und Fonts, nachvollziehbare Lizenzen, keine externen Laufzeitrequests; Offline-Neustart nach abgeschlossener Installation.
- iPad-Querformat und sichere Touchflächen; Grafikqualität an mindestens drei Zoomstufen dokumentiert.
- Ziel 60 FPS, reduzierter Modus stabile 30 FPS auf dem Zielgerät, zweistündiger Stabilitätstest; Messprotokoll mit Build-SHA und Gerät.
- CI grün, dokumentierter Start/Build, keine kritischen offenen Fehler. Abweichungen ausdrücklich dokumentieren, keine Freigabe allein anhand Desktop-Tests.
## Testfälle
T01 20× Pinch in beide Richtungen; Zentrum bleibt stabil. T02 Pan über Kartenrand, kein leerer Weltbereich außerhalb erlaubter Grenzen. T03 Tap Stadt nach Pan; keine falsche Auswahl. T04 Kartenmodi umschalten, Kamera bleibt erhalten. T05 30× Panel öffnen/schließen ohne Event-Leak. T06 Hintergrundwechsel, Pause und Rückkehr. T07 Flugmodus nach Offline-Ready, Neustart. T08 niedrige Grafikstufe, reduzierte Partikel. T09 WebGL-Kontextverlust, verständliche Wiederherstellung. T10 49 Orte vollständig auswählbar und Datenstatus sichtbar. T11 synthetische 350-Provinzen-Karte als Skalierungstest. T12 Netzwerkprotokoll ohne fremde Hosts. T13 zwei Stunden Kartenbetrieb mit Profiling. T14 Lizenz- und Schema-Validierung.
## Roadmap nach 0.1
0.2 bewohnbare Karte und kleine eigenständige Simulation; 0.3 Wirtschaft/Statthalter; 0.4 Hof/Dynastie/Berater/Forschung; 0.5 KI/Diplomatie/Spionage; 0.6 Armeen/automatische Schlachten/Frieden; 0.7 taktische Schlachten/Vasallen/Wiederaufstieg; 0.8 Europa 300+ Provinzen; 0.9 Atmosphäre, Tutorial, weitere Szenarien; 1.0 Balancing, Stabilität, Offline und vollständiger Spielkreislauf. Versionsnummern sind Meilensteine, keine Zeitversprechen. GDD 1.0 bezeichnet Dokumentversion, nicht fertige Spielversion.
## Risiken
Historische Genauigkeit (Quellenlücken, überlagerte Herrschaft), Asset-Konsistenz und Aufwand, Safari-Speicher/Rendering, Touch-Fehler, späteres Balancing. Gegenmaßnahmen: Datenstatus und Quellenregister, kleiner Stiltest vor Massenproduktion, LOD/Atlanten, reale Gerätetests, getrennte deterministische Simulation. Noch keine Grafiken, App oder Messungen vorhanden.
