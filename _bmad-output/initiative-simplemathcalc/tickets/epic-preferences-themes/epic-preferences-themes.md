---
type: epic
title: "Preferences & Themes"
phase: 3
parent: initiative-simplemathcalc
covers: [R27, R28, R37]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Preferences & Themes

## Description

A user sets theme (light, dark, system), precision, default angle unit and number grouping, and they persist across visits.

## Delivery phase

Phase 3 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A user sets theme (light, dark, system), precision, default angle unit and number grouping, and they persist across visits.

## Requirements

- R1 (parent R27): Set preferences. Theme (light/dark/system), Precision, default Angle Unit, number grouping.
- R2 (parent R28): Persist and apply preferences. Saved (browser storage in Phase I) and applied at load; System theme follows the OS.
- R3 (parent R37): Accuracy. Correct to the configured Precision (default 15 significant digits).

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — Settings sheet with a persisted theme | Settings sheet with a persisted theme | R1, R2 | — | — |
| 2 — Precision and number grouping | Precision and number grouping | R1, R2, R3 | — | — |
| 3 — Default angle unit preference | Default angle unit preference | R1, R2 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
