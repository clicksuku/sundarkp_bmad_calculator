---
type: epic
title: "Pipeline Trace Visualizer"
phase: 4
parent: initiative-simplemathcalc
covers: [R29, R30, R31, R32, R33, R34, R36, R38, R41]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Pipeline Trace Visualizer

## Description

A workshop learner sees how any expression is really evaluated, step by step, grouped under the BMAD phase names, beside the calculator.

## Delivery phase

Phase 4 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A workshop learner sees how any expression is really evaluated, step by step, grouped under the BMAD phase names, beside the calculator.

## Requirements

- R1 (parent R29): Generate a real Trace. Tokenize, parse (AST), plan, evaluate; steps reflect the real evaluation order, no simulated steps.
- R2 (parent R30): Per-step detail. Tokens, AST node, or intermediate value per Trace Step.
- R3 (parent R31): Trace metrics. Step count and total duration.
- R4 (parent R32): BMAD phase grouping. Steps grouped under Analysis, Planning, Solutioning, Implementation; a notice states BMAD is a development-time workflow, not a runtime component.
- R5 (parent R33): Split-pane layout. Calculator left, Trace Panel right; collapses on small screens.
- R6 (parent R34): Keyboard-accessible Trace Panel. All controls operable by keyboard with visible focus.
- R7 (parent R36): Trace overhead. Trace generation adds < 30 ms p95 for typical expressions under 50 characters (indicative in Phase I).
- R8 (parent R38): Accessibility. WCAG 2.1 AA; full keyboard operation including the Trace Panel.
- R9 (parent R41): Quality. At least 80% automated test coverage on the calculation and explainability capabilities.

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — The engine reports what it actually does | The engine reports what it actually does | R1 | — | — |
| 2 — Assemble the trace from events | Assemble the trace from events | R1, R2, R3, R4, R9 | — | — |
| 3 — Return the trace with the result | Return the trace with the result | R1, R7 | — | — |
| 4 — Trace Panel beside the calculator | Trace Panel beside the calculator | R5 | — | — |
| 5 — Phases, steps, detail and metrics in the panel | Phases, steps, detail and metrics in the panel | R2, R3, R4 | — | — |
| 6 — Keyboard and screen-reader access to the Trace Panel | Keyboard and screen-reader access to the Trace Panel | R6, R8 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
