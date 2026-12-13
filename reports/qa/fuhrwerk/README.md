# Fuhrwerk am Donauweg

Die Originalgrafik fährt entlang eines südlichen Wegs im Donaublatt und kehrt am Ende um. Pause hält die Position an. Die Einstellung „Bewegung reduzieren“ blendet das Fuhrwerk aus. Das Atlasblatt bleibt in der vorhandenen statischen Darstellungsweise. Der Weg ist Teil der illustrierten Testkarte. Es gibt keine Waren- oder Fahrplansimulation.

[Standbild](bewegung.png) · [Grafikquelle und Reproduktion](../../../art/wagon/README.md)

A00 implementierte Grafik, Animation und Tests. Ein Luna-Agent führte das unabhängige Lesereview aus und meldete keinen konkreten Fehler.

- ESLint, TypeScript, 17 Unit-Tests, Produktionsbuild und git diff --check bestanden. Zwei Unit-Tests prüfen die Bewegung, die Wende und die nahtlose Wiederholung. Der Service Worker enthält 35 Einträge einschließlich des Fuhrwerks.
- Chromium mit SwiftShader und emuliertem Touch unter dem Projektpfad /kronland/. Pixelvergleich auf dem Straßenabschnitt bestätigt Bewegung nach „Weiter“, Stillstand bei Pause und Ausblenden bei reduzierter Bewegung. Das erneute Öffnen bei getrenntem Netz bestand.
- Die iPad-Abnahme steht aus.
