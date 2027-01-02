---
type: epic
title: "Basic Calculator"
parent: initiative-simplemathcalc
covers: [R1, R6, R8, R39]
phase: 1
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

A user can enter a basic calculation with a keypad, evaluate addition, subtraction, multiplication, and division using exact decimal arithmetic, and recover from a clear error state.

## Delivery phase

Phase 1 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A small end-to-end calculator works locally. It handles the four arithmetic operations, displays exact decimal results, and keeps the keypad usable after an error.

## Requirements

- R1 (parent R1): Four-function arithmetic. A user can add, subtract, multiply, and divide; `0.1 + 0.2` shows `0.3`.
- R1 (parent R1): Four-function arithmetic entered from the keypad; ordinary chained keypad operations work left to right.
- R6 (parent R6): Division by zero and invalid input show a clear error, and the user can continue without reloading.
- R8 (parent R8): Decimal calculations use exact decimal arithmetic and show no binary floating-point artifacts.
- R39 (parent R39): User input is parsed safely and never executed as code.

## Story Coverage Matrix

| Story | Phase | Vertical slice | Requirements covered |
|---|---:|---|---|
| 1 — Backend skeleton | I | Minimal runnable calculation service | R1, R8 |
| 2 — Frontend skeleton | I | Minimal runnable keypad shell | R1 |
| 3 — Exact decimal evaluation engine | I | Four exact arithmetic operations | R1, R8, R39 |
| 4 — Evaluation API | I | Browser-to-service calculation | R1, R8, R39 |
| 5 — Keypad and display | I | Enter and calculate basic arithmetic | R1 |
| 8 — Plain-language errors and recovery | I | Clear errors and continued use | R6, R39 |
| 10 — One-command run and automated checks | I | Run and verify the small end-to-end slice | R1, R6, R8 |
| 6 — Sign, clear entry and backspace | II | Correct entry and clear pending work | R2, R4 (retained for Phase II) |
| 7 — Percent | II | Percentage calculations | R3 (retained for Phase II) |
| 9 — Keyboard operation and accessible keypad | II | Full keyboard operation and accessibility checks | R7, R38 (retained for Phase II) |

The epic frontmatter covers the current Phase I slice. Rows marked “retained for Phase II” keep the original story traceability in TOML so it is ready when the next gate opens.

## Done when

- Phase I stories meet their preserved Phase I acceptance criteria and are marked done.
- Later stories stay blocked until Phase II begins.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
