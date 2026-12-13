# Audit 001 · Ergebnis der Korrekturrunde
13.12.2026 · [PR #7](https://github.com/TJRSchmidbauer/kronland/pull/7) · Anwendungsstand ca58d3f · [CI bestanden](https://github.com/TJRSchmidbauer/kronland/actions/runs/49091228839)

![Donaublatt](qa/01-sommer-tag-uebersicht.jpg)

## Nachvollziehbarkeit
A00 sicherte vor dem Abruf von bce6f8e die vorhandenen lokalen Commits einschließlich b96331b und aller Fachbranches als verifiziertes Git-Bundle. Der uncommittete Versuch eines Paket-Downgrades blieb separat als Patch erhalten. Ein node_modules-Link enthielt keine weiteren Quelländerungen. Die gesicherte Entwicklung wurde mit dem Auditstand zusammengeführt. [Paketgrenzen](../management/TASKS.md) und [Übergabeindex mit Commits](../management/HANDOFF.md).

Drei Sol-6.2-Agenten arbeiteten parallel ab fb003ee. A01 dossiers übernahm K002, A04 ci K003 und A02 plates K004. A00 integrierte K005. A08 audit_review prüfte lesend, A07 qa testete K006 im eigenen Worktree. Die Änderungen an Code und Daten enden bei ca58d3f. Nachfolgende Commits ergänzen Tests, Bilder und Berichte. Dateiliste über git diff --stat bce6f8e HEAD.

- [K002](handoffs/K002.md) · 49 datierte Ortsbefunde und 64 Quellenregistereinträge. Viele Belege sind Sekundärdarstellungen aus Wikipedia. Nur drei Felder zur tatsächlichen Kontrolle, ein Wirtschaftsprofil und keine vollständige Oberherrschaft. Forschungsmaterial bleibt Entwurf.
- [K003](handoffs/K003.md) · Neuinstallation, Lint, Typecheck, Tests, Build und Chromium-Start lokal bestanden. npm audit nach eingegrenztem Workbox-Override ohne Befund. CI unter Node 22 mit Browserstart grün.
- [K004](handoffs/K004.md) · Modulare Illustration und Blender-Render bei [64](../art/k004/comparison-overview.jpg), [128](../art/k004/comparison-regional.jpg) und [240 Pixeln](../art/k004/comparison-detail.jpg). Stilentscheidung vor Serienproduktion offen.
- [K005](handoffs/K005.md) · P04–P10 als Teststand. Historische Gesamtgeometrie, Minikarte und weitere Animationen offen.
- [K006](qa/K006.md) · Unabhängige Browserprüfung mit Netzwerkprotokoll, drei Zoomstufen, Tag und Nacht, Sommer und Herbst. A00 bestätigt diese Bildvergleiche als verbindliches Gate. Farbstudien ersetzen keine saisonalen Landschaftsvarianten.

## Unabhängiges Review und Nachprüfung
A08 identifizierte einen blockierenden CSS-Vorrangfehler im WebGL-Dialog. Die explizite Regel für den ausgeblendeten Dialog und der CI-Klick auf Pause sichern den Start. A08 validierte außerdem PNG-Prüfsummen, Alphagrenzen, Anker, die 49 IDs und alle Quellenreferenzen, prüfte die Mehrdeutigkeit Friedrichs II. in Graz und bestätigte die Präzisierung. Kein kritischer Befund für den internen Teststand blieb offen. Die externe Quellenprüfung von A01 wurde nicht vollständig unabhängig wiederholt.

A07 reproduzierte eine hängende Offline-Anzeige nach erneutem Laden. ca58d3f verwendet die vorhandene Registrierung und prüft Aktualisierungen im Hintergrund. A07 wiederholte den kompletten Ablauf erfolgreich. A00 korrigierte die Pinch-Prüfung, die nach einem Pan fälschlich das Weltzentrum erwartete. Sie vergleicht jetzt mit dem tatsächlich sichtbaren Ausgangspunkt.

## Testmatrix
Debian 13, Desktop-Chromium 156.0.8078.79, SwiftShader aktiviert, 1180 × 820 CSS-Pixel, Touch emuliert. PASS gilt nur für den genannten Desktopumfang. A00 führte tests/e2e/map.py aus, A07 tests/e2e/atlas.py, jeweils auf ca58d3f, Exit 0. Lokale Endprüfung mit 12 Unit-Tests, Lint und Typecheck jeweils Exit 0. Die letzten zwei Tests erweitern die Quellen- und Manifestprüfung.

| Test | Status | Nachweis und Grenze |
|---|---|---|
| T01 | PASS | 20 Pinch-Paare, Anker beim Hineinzoomen unter einer Welteinheit Abweichung, Rückkehr zur Zoomstufe ohne Auswahl |
| T02 | PASS | Linker Rand nach Touch-Pan sowie Kameragrenzen im Unit-Test |
| T03 | PASS | Regensburg nach Pan gewählt |
| T04 | PASS | Politische Ansicht umgeschaltet und Stadt an erwarteter Bildschirmposition ausgewählt |
| T05 | PASS | 30 Öffnungs- und Schließzyklen ohne funktionale Auffälligkeit, keine Langzeitmessung der Listener |
| T06 | PASS | Synthetisches visibilitychange pausiert, realer Safari-Lifecycle offen |
| T07 | PASS | Neuer Offline-Tab nach WebGL-Neustart, Status und Atlas bedienbar |
| T08 | PASS | Bewegungsoption und reduzierte Darstellung im Desktoplauf, Leistungsziel verfehlt |
| T09 | PASS | Erzwungener Kontextverlust, Pause und funktionierender Neustart |
| T10 | PASS | Alle 49 Dossiers über die Ortsliste, Entwurfsstatus und Regensburger Quellenanzeige |
| T11 | PASS | Geometrie und separater Produktionsrenderer mit 350 Ankern, 60 Zoomschritte, siehe unten |
| T12 | PASS | [30 lokale HTTP-Adressen](qa/netzwerk.json), keine fremden Hosts oder Ladefehler |
| T13 | BLOCKED | Kein reales iPad verfügbar. Zweistündige Geräteprüfung nicht ausgeführt |
| T14 | BLOCKED | Automatische Struktur-, Hash- und Quellenprüfungen bestanden. Endgültige Lizenzentscheidung und historische Datenfreigabe offen |

## Messwerte
A00 maß im reduzierten Modus 60 Browserintervalle mit Median rund 133,3 ms, p95 250 ms, Maximum 316,6 ms. Das Ziel von 30 Bildern/s wurde hier verfehlt. Keine iPad-Messung.

Der ergänzende Lauf mit python tests/e2e/stress.py nutzt eine temporäre Kopie von ca58d3f mit 301 zusätzlichen künstlichen Ankern. [Bild](qa/stress.jpg). Exit 0, politischer Modus, Auswahl Test 300, 60 Zoomschritte. Zeit vom Klick bis zum nächsten requestAnimationFrame-Aufruf in ms für p50/p95/Maximum 231,7 / 339 / 381,9. V8-Heap vorher 16.870.804 und danach 13.526.576 Bytes. Die beiden Momentaufnahmen erlauben keine Aussage über Speicherlecks oder GPU-Speicher.

Nächste Schritte sind GPU-Profiling und Stabilität auf einem realen iPad, historische Einzelnachweise, physische Geodaten und saisonale Grafikvarianten. Keine Freigabe für 0.1.
