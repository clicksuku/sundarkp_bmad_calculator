<!-- Verified 2026-12-27 against 2a89b718a3714b72e50111837b8f5e30adaf6682. -->

# simpleMathcalc (CalcHub)

CalcHub is planned as a modular Spring backend with a feature-sliced browser client. This repository currently contains planning artifacts but no application source. Product, architecture, and UX decisions live under `_bmad-output/planning-artifacts/`.

## Policy

- Keep implementation within Phase I scope in the PRD; flag additions as assumptions or open questions before building them.
- Keep the Phase I backend stateless: do not add a database, session, identity, or server-side user data. Memory, History, and Preferences remain browser-owned.

## Where things are

- Changing requirements, scope, or delivery order: read `_bmad-output/planning-artifacts/prds/prd-simpleMathcalc-2026-10-19/prd.md` and `addendum.md`.
- Changing backend modules, API contracts, or cross-layer data flow: read `_bmad-output/planning-artifacts/architecture/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md`.
- Changing UI behavior, accessibility, or styling: read `_bmad-output/planning-artifacts/ux-designs/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md` and `DESIGN.md`; these files override imported mockups.
- Breaking down or checking planned work: read `_bmad-output/planning-artifacts/epics.md`; it is a planning artifact, not the current v7 ticket queue.
- Treat `_bmad-output/implementation-artifacts/sprint-status.yaml` as a legacy ledger, not authoritative v7 ticket status.
- Keep BMad planning artifacts under `_bmad-output/`; the PRD explicitly rules out `/docs`.

## Running and verifying

- Application build and test commands are not present yet. Once implementation manifests or CI are added, verify commands there; do not treat future commands in planning artifacts as executable.

## Conventions that differ from defaults

- Run all calculator arithmetic in the backend; the browser builds expression strings and renders results. Serialize numeric values across the API as JSON strings.
- Use one hand-written safe evaluation pipeline; never use `eval`, a script engine, or a second evaluator for user expressions.
- Keep Phase I browser persistence behind `StoragePort`; feature code must not access `localStorage` or `indexedDB` directly.
