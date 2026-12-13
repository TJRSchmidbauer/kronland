# Kronland — Technische Spezifikation 1.0
Status: Architekturentscheidung, noch keine Implementierung oder iPad-Messung.
## Plattform
Browser, primär Safari auf iPad im Querformat, installierbare PWA. Statisches HTTPS-Hosting, keine Serverlogik, Konten, Telemetrie, externe Laufzeitdienste oder CDN-Ressourcen. Alle Bibliotheken, Fonts, Audio, Grafik- und Szenariodaten lokal im Build. TypeScript, Vite, PixiJS 8 mit WebGL als Kompatibilitätsbasis; HTML/CSS für UI. Versionen bei Projektinitialisierung prüfen und per Lockfile fixieren. WebGPU nicht voraussetzen.
## Module
- app: Start, Szenariowahl, Einstellungen, Lifecycle und Fehlerbehandlung.
- renderer: Kamera, Detailstufen, Kacheln, Sprite-Batching, Layer, Auswahl, Animationen, Kartenmodi.
- ui: Touch-first HUD, Detailpanels, Dialoge, Tutorial, barrierearme DOM-Controls.
- simulation: deterministischer Spielkern im Web Worker, Kalender, Befehle, Wirtschaft, Städte, Charaktere, Diplomatie, Militär, Forschung, Ereignisse.
- ai: zielorientierte lokale Planung, Bewertung von Handlungsoptionen, Berater und Statthalter.
- data: Szenario-/Asset-Schemas, Validierung, Quellenregister und Versionsmigration.
- persistence: IndexedDB, rotierende Sicherungen, Import/Export und Wiederherstellung.
- audio: Web Audio API, Nutzerinteraktion vor Tonstart, Musik/Ambiente/Effekte getrennt.
## Datenmodell
IDs stabil und unabhängig von sichtbaren Namen. Historische Ausgangsdaten getrennt von dynamischem Spielzustand und visuellen Assets.
Scenario: id, date, schemaVersion, mapBounds, seed, provinces, realms, characters, routes, historicalSources.
Province: id, polygon, center, ownerId, settlements, terrain, culture, religion, resourceBase, stockpile, population, stability, buildings, governorId.
Settlement: id, provinceId, kind, position, legalOwnerId, occupyingRealmId, development, assetVariant.
Realm: id, rulerId, treasury, uniformTaxRate, policies, budgets, relations, technologies, vassalOf.
Character: id, birthDate, deathDate?, familyLinks, skills, traits, loyalty, office, realmId.
Army: id, realmId, commanderId, position, route, regiments, supply, morale, fatigue.
Route: id, endpoints, type, capacity, travelCost, blocked, seasonalModifiers.
Relation: realmPair, trust, sympathy, economicInterest, threat, treaties, memoryEvents.
Event: id, date, type, actors, targets, payload, importance, visibility.
HistoricalSource: id, urlOrBibliography, locator, validity, confidence, license, reviewStatus.
KnowledgeRecord: observerId, targetId, field, knownValueOrRange, lastObservedDate, certainty.
All external imports validated against versioned schema and size limits. Unknown references, invalid polygons, duplicated IDs, non-finite quantities, cycles in prohibited links and negative inventories rejected.
## Simulation contract
Single authoritative worker. Fixed simulation steps independent of frame rate. Seeded PRNG; no wall-clock randomness in rules. One game day per second at 1×; month = 30 days, year = 360 days. UI sends versioned typed commands with unique IDs; worker validates and returns result/event. Atomic cost reservation and state updates. Save only at consistent tick boundary. Rendering consumes read-only snapshots and interpolates movement; no game-state mutations from renderer. AI work staggered across ticks; no frame-dependent decisions.
Suggested monthly ordering: expire commitments and update calendar/season → production → local civilian demand → allocate remaining reachable supply to armies and construction/export → taxation and expenses → process funded projects → update population/stability → strategic AI and advisor reports. Daily movement, combat and urgent events; exact phase ordering versioned and tested. Trade conserve quantities; blocked/unreachable graph edges unavailable. Use fixed-point/integer accounting where feasible to avoid floating-point drift; rounding rules documented.
## Graphics
World-space coordinates, unified world-to-screen transform and inverse hit testing. Fixed orientation; zoom anchored at pinch midpoint, bounded panning. Layer order: paper/terrain → water/relief → roads → political overlay → settlements → moving units → labels → selection → weather (non-interactive). Separate UI DOM. Tile visible world, use spatial index/culling, pooled sprites, atlases, label decluttering, LOD hysteresis. DPR/resolution cap adjustable; graceful WebGL context recovery or restart from last save. No need to render offscreen simulation. City detail scene preserves camera. Assets follow ART-DIRECTION.md.
## Persistence and offline
Service Worker caches versioned complete asset manifests; install status visible; only claim offline-ready after essential files cached and verified. Updates staged; do not activate incompatible build mid-session; previous save schema migrated transactionally, retain backup. IndexedDB stores versioned save envelope: gameVersion, schemaVersion, scenarioId, seed and PRNG state, tick, world state, timestamp, checksum. Autosave every 60 real seconds while active (initial proposal), three rotating slots, manual saves subject to quota, portable JSON or compressed file export/import, corruption and quota handling. Pause and attempt checkpoint on visibilitychange; do not rely solely on unload callbacks. iOS storage eviction possible; encourage exported backups. No simulation while closed/backgrounded.
## Input and UX
Pointer Events; track active pointers, distinguish pan/tap/pinch, cancel on pointercancel and lifecycle changes; prevent page scroll only over game canvas. No accidental command when completing pinch. DOM controls 44 CSS px target, visible focus, labels, keyboard optional, safe-area insets. Landscape layout with orientation hint rather than relying on unsupported lock. Pause always reachable; undo pending commands, not elapsed simulation. No hover-only controls. Respect reduced motion; audio starts after gesture.
## Security and privacy
No secrets in client, no user tracking, no external requests at runtime. Restrictive CSP compatible with local assets and workers; do not execute imported content, avoid innerHTML for names, sanitize user strings, limit import size and validate structure. Dependencies locked and audited; asset license manifest and attribution. Public repository does not imply a chosen source-code license; owner must decide.
## Performance targets
60 FPS preferred, stable 30 FPS reduced mode, first installation target <50 MB, full world <250 MB, save <10 MB, 49 province first scenario and synthetic 300–400 province scale test, two-hour stability test. These are engineering budgets, not measured results. Record device/model, OS/Safari, build SHA, resolution, scenario, duration and frame-time percentiles. Test on actual target iPad; desktop emulation is insufficient.
## Testing
Unit: deterministic replay, calendar, resource conservation, atomic budgets, route blocking, diplomacy memory, succession, knowledge visibility, save migrations. Integration: command validation, worker snapshots, PWA offline/update, imports, interrupted writes. Browser E2E: pan/pinch/tap, orientation, dialogs, background/resume, context recovery, save/load; accessibility and contrast. Static checks: TypeScript, lint, asset and historical schema validation, no external network requests. CI build and tests on commits; GitHub Pages or own static HTTPS server after approval. No claim of production readiness without passed gates.
