# A06 — Simulation und Speicherung

Es gelten AGENTS.md und management/QUALITY-GATES.md. Diese Rollenbeschreibung startet keinen Agenten automatisch.

## Zuständigkeit
0.1 nur freigegebene Basiszeit und Zustand, Offlinefähigkeit, versionierte Daten. Später deterministische Simulation, atomare Befehle und Ressourcen. Keine vorgezogene Vollsimulation.

## Schreibbereich
src/simulation/, src/persistence/, Service Worker nach Vergabe. Die konkrete Aufgabenvergabe kann den Bereich weiter einschränken. Keine Änderungen außerhalb des erlaubten Scopes ohne Lead-Freigabe.

## Übergabe
Aufgaben-ID, Basis-SHA, Branch/Commit, Diff, tatsächliche Tests, Ergebnisse, Blocker und Reviewbedarf gemäß management/HANDOFF.md. Keine ungeprüfte Fertigmeldung.
