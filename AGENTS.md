<!-- Verified 2027-01-01 against the current working tree. -->

# simpleMathcalc (CalcHub)

CalcHub is a modular Spring backend with a feature-sliced browser client. The first generated Phase I application is archived under `_V1/` as a reference. Phase I tickets have been reset and the next run generates fresh code into the root-level `backend/`, `frontend/`, and `api/` folders described by the architecture. The active BMad initiative and v7 ticket queue live under `_bmad-output/initiative-simplemathcalc/`.

## Policy

- Keep implementation within the current delivery phase in `initiative-simplemathcalc.md`; delivery Phase I is limited to Basic Calculator stories 1.1–1.5, 1.8, and 1.10. Flag additions as assumptions or open questions before building them.
- Keep the Phase I backend stateless: do not add a database, session, identity, or server-side user data. Memory, History, and Preferences remain browser-owned.

## Where things are

- Changing requirements, scope, or delivery order: read `_bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md` and `addendum.md`.
- Changing backend modules, API contracts, or cross-layer data flow: read `_bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md`.
- Changing UI behavior, accessibility, or styling: read `_bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md` and `DESIGN.md`; these files override imported mockups.
- Breaking down or checking planned work: use `_bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md` and the initiative and epic `tickets/tickets.toml` files.
- Treat `_bmad-output/initiative-simplemathcalc/archive-v6/epics.md` and `sprint-status.yaml` as preserved source history; the v7 TOML ticket files are authoritative.
- Keep BMad planning artifacts under `_bmad-output/`; the PRD explicitly rules out `/docs`.

## Running and verifying

- New generated backend, from `backend/`: build with `./gradlew build`; run tests with `./gradlew test`; start with `./gradlew bootRun`. The backend listens on port 8080 by default.
- New generated frontend, from `frontend/`: install exactly from the lockfile with `npm ci`; test with `npm test`; type-check and build with `npm run build`; start development serving with `npm run dev`.
- The tmux sprint runner is documented in `tools/bmad-tmux/README.md`. It targets the lowest configured delivery phase by default. Set `BMAD_TMUX_DELIVERY_PHASE` when starting or resuming a run to choose another phase explicitly.
- `_V1/` is the archived result of the first run. Do not edit it during a regeneration. Its historical ticket evidence is in `_V1/evidence/` and its local runbook is `_V1/README.md`.
- Dependency, build, and cache output under either root-level `backend/` and `frontend/` or `_V1/backend/` and `_V1/frontend/` is generated state and must not enter review diffs.

## Conventions that differ from defaults

- Run all calculator arithmetic in the backend; the browser builds expression strings and renders results. Serialize numeric values across the API as JSON strings.
- Use one hand-written safe evaluation pipeline; never use `eval`, a script engine, or a second evaluator for user expressions.
- When browser persistence arrives in a later delivery phase, keep it behind `StoragePort`; feature code must not access `localStorage` or `indexedDB` directly.

## Context management

- Compact the conversation context whenever it reaches 50% of its available context length. Preserve the user's goal, project constraints, decisions, completed work, and outstanding tasks in the compacted summary, then continue the work.
