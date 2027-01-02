---
type: epic
title: "Programmer Mode"
phase: 5
parent: initiative-simplemathcalc
covers: [R24, R25, R26]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Programmer Mode

## Description

A developer converts between BIN, OCT, DEC and HEX and uses bitwise operations at a chosen word size.

## Delivery phase

Phase 5 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A developer converts between BIN, OCT, DEC and HEX and uses bitwise operations at a chosen word size.

## Requirements

- R1 (parent R24): Base conversion. Enter a value in BIN, OCT, DEC, or HEX and see all four bases.
- R2 (parent R25): Bitwise operations. AND, OR, XOR, NOT, left/right shift (unsigned in Phase I).
- R3 (parent R26): Word Size selection. 8, 16, 32, or 64 bits constrain results (overflow semantics deferred to Phase II).

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — Programmer view with four-base display | Programmer view with four-base display | R1 | — | — |
| 2 — Word size selection | Word size selection | R3 | — | — |
| 3 — Bitwise operations | Bitwise operations | R2 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
