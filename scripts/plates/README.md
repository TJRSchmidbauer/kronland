# Atlasplatten für Sommer und Herbst

Natural Earth liefert die moderne physische Grundlage. Das Atlasblatt verwendet den affinen Kartenausschnitt aus src/data/atlas.ts. Flussläufe sind generalisiert. Erntefelder, Waldgruppen und Bergsilhouetten sind illustrative Ergänzungen. Die Spielgebiete sind unabhängig davon aus Ortsankern berechnet.

## Reproduktion

1. Die vier Archive aus ../geodata/sources.json und das Reliefarchiv aus sources.json unverändert herunterladen. Die Archive bleiben außerhalb des Repositorys.
2. Mit Python und GDAL 3.10.3 aus dem Repository-Stamm `/usr/bin/python3 scripts/geodata/build.py <Archivordner> --check` ausführen. Ohne --check schreibt das Skript die Geometrie neu.
3. Mit Pillow 13 die beiden Varianten über `python art/autumn/plates.py` exportieren.
4. Mit Pillow, NumPy und SciPy `python scripts/plates/atlas.py <Pfad-zu-SR_50M.zip>` ausführen. Das Skript exportiert zwei lokale WebP-Dateien mit 3072 × 2048 Pixeln und verwendet einen festen Zufalls-Seed.

Die beiden Quelldateien für Wasser und Relief nennen Version, Lizenz, Download und SHA-256. Die Version der Originalvarianten steht im Assetmanifest unter public/assets/.
