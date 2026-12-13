# Verbindliche Qualitätsprüfungen
## Je Paket
- Auftrag und bestätigte Entscheidungen abgeglichen; Scope/Pfade eingehalten.
- Diff geprüft, Build/Typecheck/Lint und relevante Tests ausgeführt, soweit anwendbar; Befehle und tatsächliche Exitcodes protokolliert.
- Unabhängiges Review mit Befunden nach Schwere; kritische und hohe Befunde korrigiert oder ausdrücklich als Releaseblocker dokumentiert.
- Historische Aussagen mit Quelle, Stichtag, Unsicherheit und Lizenz; Assets mit Herkunft/Rechten.
- UI-Änderungen praktisch im Browser geöffnet; alle aktiven Controls geprüft; Touch und Tastatur, sofern relevant; Screenshots mit Build-ID. Keine leeren Menüs als fertig.
- Keine externen Laufzeitrequests, kein Tracking, keine Geheimnisse.
## Integration
Lead prüft aktuellen main, Konflikte, Gesamtdiff und Regressionen; CI muss erfolgreich sein, sofern eingerichtet. Fehlende CI ist kein grüner Test. Keine Freigabe mit kritischen offenen Problemen.
## Version 0.1
Alle Abnahmekriterien und T01–T14 aus docs/IMPLEMENTATION-0.1.md. Drei Zoomstufen, drei Stadtgrößen, sichtbare Auswahl, politische/geografische Ansicht, Offline-Neustart nach vollständigem Cache. Ziel 60 FPS/30 FPS reduziert, zwei Stunden Stabilität; Messgerät, OS, Browser, SHA, Szene und Framezeiten dokumentieren. Reales iPad durch Nutzer oder tatsächlich verfügbares Gerät; sonst Status nicht abgenommen. Historische Freigabe separat von technischer Demo.
