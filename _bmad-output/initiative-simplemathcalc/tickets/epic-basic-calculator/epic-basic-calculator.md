---
type: epic
title: "Basic Calculator"
parent: initiative-simplemathcalc
covers: [R1, R2, R3, R4, R5, R6, R7, R8, R35, R37, R38, R39, R40, R41]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Basic Calculator

## Description

A user opens CalcHub and does everyday arithmetic with exact decimal results, from the keypad or the keyboard, in a colorful Simple view. Includes project scaffolding (Gradle backend, Vite frontend, API contract, Docker Compose, CI skeleton) as the first story.

## Outcome

A user opens CalcHub and does everyday arithmetic with exact decimal results, from the keypad or the keyboard, in a colorful Simple view. Includes project scaffolding (Gradle backend, Vite frontend, API contract, Docker Compose, CI skeleton) as the first story.

## Requirements

- R1 (parent R1): Four-function arithmetic. A user can add, subtract, multiply, and divide; `0.1 + 0.2` shows `0.3`.
- R2 (parent R2): Decimal input and sign toggle. One decimal point per number; `+/-` toggles the current entry.
- R3 (parent R3): Percent. After an operator, `%` is a percentage of the left operand (200 + 10% = 220); standalone it divides by 100.
- R4 (parent R4): Clear, clear entry, backspace. C resets display and pending operation (not Memory or History); CE keeps the pending operation and left operand.
- R5 (parent R5): Chained operations. Basic-mode keypad entry chains left to right as entered.
- R6 (parent R6): Error handling. Clear, non-technical errors for division by zero and invalid input; the user can continue without reloading.
- R7 (parent R7): Keyboard support and accessible layout. Every Basic-mode action is operable from the keyboard; buttons have accessible names and a logical focus order.
- R8 (parent R8): Exact decimal arithmetic. Arbitrary-precision decimal math, no floating-point artifacts.
- R9 (parent R35): Performance. Server-side evaluation p95 < 100 ms for expressions under 200 characters (indicative in Phase I, not a release gate).
- R10 (parent R37): Accuracy. Correct to the configured Precision (default 15 significant digits).
- R11 (parent R38): Accessibility. WCAG 2.1 AA; full keyboard operation including the Trace Panel.
- R12 (parent R39): Security. Expression length and complexity limits; safe parser, never executes input as code.
- R13 (parent R40): Observability. Structured logging, health endpoints, basic metrics.
- R14 (parent R41): Quality. At least 80% automated test coverage on the calculation and explainability capabilities.

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — Backend skeleton with enforced module boundaries | Backend skeleton with enforced module boundaries | R13 | — | — |
| 2 — Frontend skeleton with colorful light/dark theme | Frontend skeleton with colorful light/dark theme | — | — | — |
| 3 — Exact decimal evaluation engine | Exact decimal evaluation engine | R1, R8, R10, R12 | — | — |
| 4 — Evaluation API with a contract-first OpenAPI | Evaluation API with a contract-first OpenAPI | R1, R8, R9 | — | — |
| 5 — Keypad and display for digits, decimals and the four operations | Keypad and display for digits, decimals and the four operations | R1, R2, R5 | — | — |
| 6 — Sign toggle, clear, clear entry and backspace | Sign toggle, clear, clear entry and backspace | R2, R4 | — | — |
| 7 — Percent | Percent | R3 | — | — |
| 8 — Plain-language errors and recovery | Plain-language errors and recovery | R6, R12 | — | — |
| 9 — Keyboard operation and accessible keypad | Keyboard operation and accessible keypad | R7, R11 | — | — |
| 10 — One-command run and automated checks | One-command run and automated checks | R14 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
