# Masterplan
Ziel: Kronland 0.1 gemäß docs/IMPLEMENTATION-0.1.md. Keine Spielmechanik vor überzeugender Kartenbasis.
## Welle 1
Lead A00 legt Schnittstellen und Projektgerüst P02 fest. A01 recherchiert P01; A02 entwickelt P03-Stilmuster; A04 implementiert P02 als dritter Spezialist. Maximal drei schreibende Spezialisten; P01/P03 unabhängig, keine geteilten Dateien. Lead prüft Resultate vor Integration.
## Welle 2
P04 Geodaten (A03) nach validiertem Schema; P05 Renderer (A04) nach P02/P03/P04; P06 Input (A05) auf vereinbarter Kamera-Schnittstelle. Bei Blockade klar markierte Fixtures statt erfundener Historie. Kein ungeprüfter Datensatz als historisch freigegeben.
## Welle 3
P07 Siedlungen, P08 Animationen, P09 HUD; P10 Offline/Basiszustand; P11 QA und Performance. A06 Simulation nur für ausdrücklich freigegebene Basiszeit und Zustandsverträge, keine Vollsimulation.
## Integration
Review je Arbeitspaket, integrierter Browser-Test nach jeder Welle. Lead führt geprüfte Änderungen über PR oder kontrollierten Merge zusammen. Reale iPad-Abnahme durch Auftraggeber. P11 blockiert Release, nicht interne Testbuilds. Roadmap danach gemäß Implementierungsplan.

## Prüfplan für die erste Iteration
Priorität innerhalb einer Welle hat die visuelle Testkarte. P01/P04 → T14 und historische Freigabekriterien. P02 → reproduzierbarer Build, T12. P03/P05/P07 → Grafikhandbuch Abnahme, T04/T10. P06 → T01–03. P08 → T08. P09 → T04–06 sowie jedes aktive Bedienelement. P10 → T06–07. P11 → unabhängiger Gesamtlauf T01–14 einschließlich T09/T11/T13. Die konkreten Sollwerte stehen in docs/IMPLEMENTATION-0.1.md. Testbilder dürfen keine historischen Ansprüche implizieren.
