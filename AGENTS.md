<!-- Verified 2026-12-28 against 37b42e1b85df15099e84134664cc25d8745496ed. -->

# simpleMathcalc (CalcHub)

CalcHub is planned as a modular Spring backend with a feature-sliced browser client. This repository currently contains planning artifacts but no application source. The active initiative and its v7 ticket queue live under `_bmad-output/initiative-simplemathcalc/`.

## Policy

- Keep implementation within Phase I scope in the PRD; flag additions as assumptions or open questions before building them.
- Keep the Phase I backend stateless: do not add a database, session, identity, or server-side user data. Memory, History, and Preferences remain browser-owned.

## Where things are

- Changing requirements, scope, or delivery order: read `_bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md` and `addendum.md`.
- Changing backend modules, API contracts, or cross-layer data flow: read `_bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md`.
- Changing UI behavior, accessibility, or styling: read `_bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md` and `DESIGN.md`; these files override imported mockups.
- Breaking down or checking planned work: use `_bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md` and the initiative and epic `tickets/tickets.toml` files.
- Treat `_bmad-output/initiative-simplemathcalc/archive-v6/epics.md` and `sprint-status.yaml` as preserved source history; the v7 TOML ticket files are authoritative.
- Keep BMad planning artifacts under `_bmad-output/`; the PRD explicitly rules out `/docs`.

## Running and verifying

- Application build and test commands are not present yet. Once implementation manifests or CI are added, verify commands there; do not treat future commands in planning artifacts as executable.

## Conventions that differ from defaults

- Run all calculator arithmetic in the backend; the browser builds expression strings and renders results. Serialize numeric values across the API as JSON strings.
- Use one hand-written safe evaluation pipeline; never use `eval`, a script engine, or a second evaluator for user expressions.
- Keep Phase I browser persistence behind `StoragePort`; feature code must not access `localStorage` or `indexedDB` directly.
