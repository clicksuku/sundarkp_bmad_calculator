---
type: epic
title: "Expressions & Scientific Functions"
phase: 2
parent: initiative-simplemathcalc
covers: [R9, R10, R11, R12, R13, R39]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Expressions & Scientific Functions

## Description

A user types full expressions with parentheses and operator precedence, uses scientific functions and constants with a DEG/RAD/GRAD toggle, and sees the exact position of any syntax error.

## Delivery phase

Phase 2 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A user types full expressions with parentheses and operator precedence, uses scientific functions and constants with a DEG/RAD/GRAD toggle, and sees the exact position of any syntax error.

## Requirements

- R1 (parent R9): Evaluate expressions with precedence. Standard precedence, associativity, parentheses, unary minus (`2 + 3 * (4 - 1)^2` = 29).
- R2 (parent R10): Syntax errors with position. Invalid expressions report the 1-based character position; unbalanced parentheses are reported.
- R3 (parent R11): Scientific functions. sin, cos, tan, asin, acos, atan, log10, ln, sqrt, x^y, x^2, 1/x, n!, abs; domain errors give an Error, not NaN.
- R4 (parent R12): Constants. `pi` and `e`.
- R5 (parent R13): Angle Unit toggle. DEG, RAD, GRAD, with the current unit visible.
- R6 (parent R39): Security. Expression length and complexity limits; safe parser, never executes input as code.

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — Evaluate expressions with precedence and parentheses | Evaluate expressions with precedence and parentheses | R1, R6 | — | — |
| 2 — Syntax errors that show where the problem is | Syntax errors that show where the problem is | R2 | — | — |
| 3 — Type or paste a full expression into the display | Type or paste a full expression into the display | R1 | — | — |
| 4 — Scientific view with core functions and constants | Scientific view with core functions and constants | R3, R4 | — | — |
| 5 — Trigonometry with a DEG/RAD/GRAD toggle | Trigonometry with a DEG/RAD/GRAD toggle | R3, R5 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
