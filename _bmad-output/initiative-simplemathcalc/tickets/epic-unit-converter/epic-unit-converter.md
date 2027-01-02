---
type: epic
title: "Unit Converter"
phase: 5
parent: initiative-simplemathcalc
covers: [R21, R22, R23]
refined: true
sources:
  - _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md
companions:
  - _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/ux-simpleMathcalc-2026-10-21.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
  - _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
---

# Unit Converter

## Description

A user converts length, mass, temperature, volume and time in either direction.

## Delivery phase

Phase 5 of the owner-directed release sequence in `initiative-simplemathcalc.md`. This epic is not eligible before its phase gate opens.

## Outcome

A user converts length, mass, temperature, volume and time in either direction.

## Requirements

- R1 (parent R21): Convert between units. Length, mass, temperature, volume, time; temperature supports offset conversions.
- R2 (parent R22): Bidirectional entry. Editing either converter field updates the other.
- R3 (parent R23): Data-defined conversion factors. Units and factors are data; adding a unit needs no code change.

## Story Coverage Matrix

| Story | Vertical slice | Requirements covered | Invariants | OKRs |
|---|---|---|---|---|
| 1 — Units defined as data | Units defined as data | R3 | — | — |
| 2 — Convert length, mass, volume and time | Convert length, mass, volume and time | R1 | — | — |
| 3 — Temperature conversions | Temperature conversions | R1 | — | — |
| 4 — Converter view with two linked fields | Converter view with two linked fields | R2 | — | — |

## Done when

- All stories in this epic meet their preserved acceptance criteria and are marked done.
- Every requirement listed above is covered by at least one accepted story.

## References

- parent — _bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md, section Requirements
- prd — _bmad-output/initiative-simplemathcalc/prd-simpleMathcalc-2026-10-19/prd-simpleMathcalc-2026-10-19.md, sections 4–8
- architecture — _bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md
- design — _bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/EXPERIENCE.md
