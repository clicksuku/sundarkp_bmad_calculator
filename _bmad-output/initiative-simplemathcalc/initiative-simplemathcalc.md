---
type: initiative
title: CalcHub
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# CalcHub

## Description

CalcHub is a fast, accurate, keyboard-friendly web calculator that grows from four-function arithmetic into scientific and utility tools. Its Pipeline Trace Visualizer shows the real steps used to evaluate expressions as a teaching aid for the BMad Method.

## Outcome

Everyday users, students, developers, and workshop learners can calculate, convert, and inspect results in an accessible browser calculator.

## Requirements

- R1 (FR1): Four-function arithmetic. A user can add, subtract, multiply, and divide; `0.1 + 0.2` shows `0.3`.
- R2 (FR2): Decimal input and sign toggle. One decimal point per number; `+/-` toggles the current entry.
- R3 (FR3): Percent. After an operator, `%` is a percentage of the left operand (200 + 10% = 220); standalone it divides by 100.
- R4 (FR4): Clear, clear entry, backspace. C resets display and pending operation (not Memory or History); CE keeps the pending operation and left operand.
- R5 (FR5): Chained operations. Basic-mode keypad entry chains left to right as entered.
- R6 (FR6): Error handling. Clear, non-technical errors for division by zero and invalid input; the user can continue without reloading.
- R7 (FR7): Keyboard support and accessible layout. Every Basic-mode action is operable from the keyboard; buttons have accessible names and a logical focus order.
- R8 (FR8): Exact decimal arithmetic. Arbitrary-precision decimal math, no floating-point artifacts.
- R9 (FR9): Evaluate expressions with precedence. Standard precedence, associativity, parentheses, unary minus (`2 + 3 * (4 - 1)^2` = 29).
- R10 (FR10): Syntax errors with position. Invalid expressions report the 1-based character position; unbalanced parentheses are reported.
- R11 (FR11): Scientific functions. sin, cos, tan, asin, acos, atan, log10, ln, sqrt, x^y, x^2, 1/x, n!, abs; domain errors give an Error, not NaN.
- R12 (FR12): Constants. `pi` and `e`.
- R13 (FR13): Angle Unit toggle. DEG, RAD, GRAD, with the current unit visible.
- R14 (FR14): Memory operations. MC, MR, M+, M-, MS on a single Memory Register, with a non-zero indicator.
- R15 (FR15): Memory persistence. The Memory Register survives reloads and browser restarts (browser storage in Phase I).
- R16 (FR16): Record history. A History Entry (expression, result, timestamp, Mode) for every successful Calculation; errors are not stored.
- R17 (FR17): List and paginate history. Newest first, 20 per page.
- R18 (FR18): Search history. By text in the expression or result.
- R19 (FR19): Recall into display. Load a History Entry's expression or result into the display.
- R20 (FR20): Delete one / clear all history, with confirmation before clear-all.
- R21 (FR21): Convert between units. Length, mass, temperature, volume, time; temperature supports offset conversions.
- R22 (FR22): Bidirectional entry. Editing either converter field updates the other.
- R23 (FR23): Data-defined conversion factors. Units and factors are data; adding a unit needs no code change.
- R24 (FR24): Base conversion. Enter a value in BIN, OCT, DEC, or HEX and see all four bases.
- R25 (FR25): Bitwise operations. AND, OR, XOR, NOT, left/right shift (unsigned in Phase I).
- R26 (FR26): Word Size selection. 8, 16, 32, or 64 bits constrain results (overflow semantics deferred to Phase II).
- R27 (FR27): Set preferences. Theme (light/dark/system), Precision, default Angle Unit, number grouping.
- R28 (FR28): Persist and apply preferences. Saved (browser storage in Phase I) and applied at load; System theme follows the OS.
- R29 (FR29): Generate a real Trace. Tokenize, parse (AST), plan, evaluate; steps reflect the real evaluation order, no simulated steps.
- R30 (FR30): Per-step detail. Tokens, AST node, or intermediate value per Trace Step.
- R31 (FR31): Trace metrics. Step count and total duration.
- R32 (FR32): BMAD phase grouping. Steps grouped under Analysis, Planning, Solutioning, Implementation; a notice states BMAD is a development-time workflow, not a runtime component.
- R33 (FR33): Split-pane layout. Calculator left, Trace Panel right; collapses on small screens.
- R34 (FR34): Keyboard-accessible Trace Panel. All controls operable by keyboard with visible focus.
- R35 (NFR1): Performance. Server-side evaluation p95 < 100 ms for expressions under 200 characters (indicative in Phase I, not a release gate).
- R36 (NFR2): Trace overhead. Trace generation adds < 30 ms p95 for typical expressions under 50 characters (indicative in Phase I).
- R37 (NFR3): Accuracy. Correct to the configured Precision (default 15 significant digits).
- R38 (NFR4): Accessibility. WCAG 2.1 AA; full keyboard operation including the Trace Panel.
- R39 (NFR5): Security. Expression length and complexity limits; safe parser, never executes input as code.
- R40 (NFR6): Observability. Structured logging, health endpoints, basic metrics.
- R41 (NFR7): Quality. At least 80% automated test coverage on the calculation and explainability capabilities.
- R42 (NFR8): Data isolation. *Phase II, out of scope for Phase I.*

## Constraints

- Phase I backend is stateless: no database, user session, identity, or server-side user data.
- Memory, History, and Preferences persist in browser storage in Phase I.
- Keep delivery within the PRD's Phase I scope; flag additions as assumptions or open questions.
- BMAD is a development-time workflow and must not be added as a runtime dependency.
- NFR8 is Phase II data isolation and is not a Phase I delivery requirement.

## Delivery phases

Owner-directed reset, 2027-01-01. This release sequence narrows the original PRD's broad Phase I into smaller deliverable phases. It preserves the original requirements for later work. These delivery phase numbers are separate from the PRD's Phase II identity milestone; identity, accounts, and server-side user data remain out of scope.

1. **Phase I — Working calculator — planned:** keypad, four arithmetic operations, exact decimal results, and clear, recoverable errors. Work is limited to Basic Calculator stories 1.1–1.5, 1.8, and 1.10. No percent, extra editing controls, scientific functions, persistence, trace, or utility modes.
2. **Phase II — Calculator essentials — locked by Phase I:** sign toggle, clear entry, backspace, percent, keyboard operation, accessible keypad, expression entry, precedence, syntax positions, and scientific functions.
3. **Phase III — Personal settings and recall — locked:** preferences, browser-owned memory, and calculation history.
4. **Phase IV — Evaluation learning trace — locked:** real pipeline trace, trace panel, details, metrics, and accessible interaction.
5. **Phase V — Specialized tools — locked:** unit converter and programmer mode.

The phases are ordered delivery gates. A later phase becomes eligible only after all stories in the preceding phase are done. Phase I is the only open target for the next run.

## Done when

- Phase I stories meet their acceptance criteria and are marked done.
- The Phase I calculator returns exact results for the four operations and recovers from calculation errors without reloading.
- Later phases remain planned until their delivery gate opens.

## Boundaries

- Phase I excludes graphing, symbolic algebra, live currency rates, multi-user collaboration, identity, authentication, native mobile apps, payments, and runtime AI/LLM calls.
- Phase II owns user identity and per-user data isolation, signed programmer display, and deferred overflow semantics.

## References

- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- companion — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/addendum.md
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
- source outline — _bmad-output/initiative-simplemathcalc/archive-v6/epics.md

## Notes

- Phase I error recovery uses a recovery-only Clear control that appears with the error, or entry of a digit. General keypad C, CE, and backspace controls remain in Phase II story 1.6. This keeps story 1.8's recovery criterion within the Phase I editing-control boundary.
- The first generated Phase I calculator and its evidence were archived under `_V1/` on 2027-01-02. The Phase I tickets and runner state were reset so the workflow can generate Phase I again into the root-level source folders. Later phases remain locked until that run is reviewed and its gate is opened.
- Parked: R42 (NFR8) — Phase II data isolation is outside Phase I scope.
