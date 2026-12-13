# Übergaben
Lead pflegt Index, Spezialisten erstellen eigene Berichte unter reports/handoffs/Pxx.md.
Vorlage: ID; Agent/Rolle (tatsächlich verwendet); Basis-SHA; Branch/Commit; Scope; erfüllte Kriterien; geänderte Dateien; Schnittstellenänderungen; Testbefehle/Exitcodes; Screenshots/Pfade; Reviewbefunde; Risiken/Blocker; nächste Abhängigkeiten.

## M01 · Basis e8bb7f8
| Paket | Worktree-Branch | Übergabestände | Einordnung |
|---|---|---|---|
| [P01](../reports/handoffs/P01.md) | task/P01 | 8a156c9, 47b42ec | Entwürfe mit vier Regensburger Belegen |
| [P02](../reports/handoffs/P02.md) | task/P02 | dbf39e4 | Lockfile dieses Commits maßgeblich. Lokales PWA-Downgrade-Experiment verworfen |
| [P03](../reports/handoffs/P03.md) | task/P03 | 1c9eb72 | Sechs Sprites, URLs bei Übernahme relativ gesetzt |
| [P06](../reports/handoffs/P06.md) | task/P06 | d39a99d | Kameravertrag mit Weltkoordinaten, 1536 × 1024 |
| A00 und A08 | dev/kupfer | [Bericht](../reports/M01.md) | Integration und unabhängiges Review, keine Freigabe |

Einzelübergaben protokollieren den Stand bei Abgabe. Spätere Korrekturen und Testergebnisse stehen im Meilensteinbericht.

## Audit 001 · PR #7
| Issue | Branch und Commits | Nachweis |
|---|---|---|
| [#1](https://github.com/TJRSchmidbauer/kronland/issues/1) | audit/001 fb003ee | [Sicherung und Schnittstellen](TASKS.md) |
| [#2](https://github.com/TJRSchmidbauer/kronland/issues/2) | audit/history 2545dc2 | [Dossiers](../reports/handoffs/K002.md) |
| [#3](https://github.com/TJRSchmidbauer/kronland/issues/3) | audit/build 38f2e7c | [CI](../reports/handoffs/K003.md) |
| [#4](https://github.com/TJRSchmidbauer/kronland/issues/4) | audit/art d382a0b | [Originale](../reports/handoffs/K004.md) |
| [#5](https://github.com/TJRSchmidbauer/kronland/issues/5) | audit/001 2e09ab8 und ca58d3f | [Integration](../reports/handoffs/K005.md) |
| [#6](https://github.com/TJRSchmidbauer/kronland/issues/6) | audit/qa 9c0b66c | [QA](../reports/qa/K006.md) und [Review](../reports/AUDIT-001-RESULTS.md) |

## Reliefatlas · Fortsetzung von PR #7
| Umfang | Commit | Nachweis |
|---|---|---|
| P03 und P04 | 0a74f3a | Sommer- und Herbstplatten, Originalvarianten und Naturdaten. [Reproduktion](../scripts/plates/README.md) |
| P05, P09 und P10 | f6513fc | Statischer Atlas, interaktive Minikarte und Offlineprüfung für beide Kartenplatten |
| P11 | siehe Bericht | [Atlasprüfung](../reports/qa/atlas-relief/README.md) |

## Vertiefte Ortsdossiers · Basis 260f8f4
A01 dossiers lieferte auf map/evidence den Commit 26b7973, A01 history lieferte auf history/economy 0c62b97. Änderungen beschränkten sich auf getrennte Ortsdatensätze, Quellenregister und Recherchebelege. A08 audit_review prüfte die Referenzen gegen die Quellen. A08 mapreview prüfte die Dossieransicht. A00 integrierte die Daten und die Anzeige. [Nachweise](../reports/qa/ortsbelege/README.md)

## Verkehrsverbindungen · Basis ff47d14
A01 history lieferte auf history/routes die Recherche a746ae8, übernommen als 4fab92a. A00 integrierte die spezifizierten Verbindungen in Atlas, Bedienung und Tests. A08 mapreview prüfte die Kartendarstellung und die Quellenhinweise. [Recherche](../research/verkehrsbelege.md) · [Nachweise](../reports/qa/verkehrswege/README.md)
