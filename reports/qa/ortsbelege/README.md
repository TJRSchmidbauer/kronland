# Vertiefte Ortsdossiers

Anwendungsstand 0c4826b auf audit/001. [Erfurter Ratsbefund](erfurt.jpg) · [Meißner Dombefund](meissen.jpg)

A01 dossiers wertete auf map/evidence die Erfurter Stadtchronik und zwei biografische Artikel zu Heinrich III. aus. A01 history ergänzte auf history/economy Wirtschaftsbelege für München, die Wachau bei Krems und Venedig. Die integrierten Nachweise stehen in 3ee8dec und 0566560. Für Erfurt sind Mainzer Stadtherrschaft und die Verwaltung durch einen autonomen Rat getrennt erfasst. Der Meißner Befund betrifft das Markgrafenamt. Die lokalen Rechte von Markgraf, Stadt und Bischof bleiben offen. Die voneinander abweichenden Angaben zum Beginn des gotischen Dombaus stehen mit Fundstellen im Dossier.

A08 audit_review verglich die neuen Behauptungen mit den gespeicherten Quellen, prüfte die Referenzen und korrigierte die Abschnittstitel des Meißner Baubelegs. A08 mapreview prüfte die Anzeige und wies darauf hin, dass die Datierung auch bei eingeklappten Befunden sichtbar sein muss. A00 setzte beide Korrekturen um. Das Dossier zeigt Befunde und Daten in der Überschrift. Quellen und Einschränkungen stehen in der aufklappbaren Erläuterung.

## Prüfungen

- ESLint, TypeScript, 13 Unit-Tests, Produktionsbuild und git diff --check erfolgreich. Vorhandene 49 Orts-IDs und Entwurfsstatus erhalten. Das Quellenregister zählt 71 Einträge.
- tests/e2e/atlas.py in Desktop-Chromium 156.0.8078.79 bei 1180 × 820 CSS-Pixeln mit emuliertem Touch und SwiftShader, Exit 0. Alle 49 Dossiers, die datierten Rechts- und Wirtschaftsbelege, Regensburgs Details, der Kontextverlust und ein Offline-Neustart wurden geprüft. 34 lokale URLs, keine Fremdhosts oder Ladefehler.
- Nach Korrektur der Meißner Fundstellen im abschließenden Build prüfte A00 zusätzlich das Aufklappen der Belege für Erfurt, Meißen, Krems und Venedig, Exit 0. Die Bilder oben stammen aus diesem Lauf.

Venedigs Privilegien sind für das 10. und 11. Jahrhundert belegt. Ihre Geltung im Jahr 1250 bleibt offen. Der Weinbau ist regional für die Wachau erfasst. Die gut belegte alte Erfurter Ratsverwaltung erlaubt weiterhin keine vollständige Zuordnung der Einzelbefugnisse am 1. Juli 1250. Historische Freigabe und iPad-Abnahme bleiben offen.
