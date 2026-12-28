---
type: migration
title: Migrate simpleMathcalc planning and tracking from v6 artifacts to the v7 initiative layout
status: draft
created: 2026-12-28
---

# Migration Plan: simpleMathcalc v6 Artifacts to v7 Tickets

## Scope and confirmed answers

- Planning source: `_bmad-output/planning-artifacts/`.
- Implementation/tracking source: `_bmad-output/implementation-artifacts/`.
- Keep `_bmad-output/prompt.md` at the output root, unchanged. No other sources were identified.
- Keep the planning store in this repository; `repo_topology` is `monorepo` and no separate workspace/repository was requested.
- Target initiative name: `simpleMathcalc`; target folder and active initiative key: `initiative-simplemathcalc`.
- The legacy outline and tracker show no work beyond backlog, so migration will not invent progressed statuses.

## Verified source inventory

The planning folder contains the PRD and addendum, architecture spine and memlog, UX design and experience docs with their memlog and two imported reference images, plus `epics.md`. The implementation folder contains only `sprint-status.yaml`; there are no per-story build records, result files, or story specs. The verified backup at `.v6-v7-migration-backup-20261228-0743/` contains the full `_bmad/` and `_bmad-output/` source trees (69 verified paths).

The current source tracker contains seven epic entries and 38 story entries. All stories are `backlog`, matching its own definition that those stories exist only in `epics.md`. The Story 1.5 key was corrected before migration to match its heading.

## Target layout

```text
_bmad-output/
  initiative-simplemathcalc/
    initiative-simplemathcalc.md
    prd-simpleMathcalc-2026-10-19/
      prd-simpleMathcalc-2026-10-19.md
      addendum.md
      .memlog.md
    architecture-simpleMathcalc-2026-10-21/
      ARCHITECTURE-SPINE.md
      .memlog.md
    ux-simpleMathcalc-2026-10-21/
      [DESIGN.md, EXPERIENCE.md, .memlog.md, imports/]
      ux-simpleMathcalc-2026-10-21.md  # router for the UX documents
    tickets/
      tickets.toml
      epic-basic-calculator/
        epic-basic-calculator.md
        tickets/tickets.toml
      epic-expressions-scientific-functions/
        epic-expressions-scientific-functions.md
        tickets/tickets.toml
      epic-pipeline-trace-visualizer/
        epic-pipeline-trace-visualizer.md
        tickets/tickets.toml
      epic-preferences-themes/
        epic-preferences-themes.md
        tickets/tickets.toml
      epic-memory-history/
        epic-memory-history.md
        tickets/tickets.toml
      epic-unit-converter/
        epic-unit-converter.md
        tickets/tickets.toml
      epic-programmer-mode/
        epic-programmer-mode.md
        tickets/tickets.toml
    archive-v6/
      epics.md
      sprint-status.yaml
  backlog/.gitkeep   # only if otherwise empty
  archive/.gitkeep   # only if otherwise empty
  prompt.md          # left unchanged at the output root
```

`epics.md` and the corrected `sprint-status.yaml` move unchanged into `archive-v6/`; they remain the historical source. The live v7 tracker is the initiative and epic `tickets/tickets.toml` files. Each of the 38 backlog stories becomes an `[[entry]]` in its epic's `tickets.toml`; each entry preserves its story ID, original heading as `title`, source acceptance criteria in its description, a concise `verify`, applicable `covers` IDs, and `v6_key`. No separate story file or plan is created while a story is still backlog and has no build record.

The initiative contains one requirement per PRD requirement: `R1`–`R34` map to `FR1`–`FR34`, and `R35`–`R42` retain `NFR1`–`NFR8` in PRD order. `NFR8` remains explicitly Phase II and outside Phase I scope. The seven epic entries cover the functional requirement IDs assigned by the source FR coverage map. Epic tickets remain in source order; the story IDs remain their original per-epic numeric IDs. All stories and epics are backlog; backlog epic `status` fields are omitted in v7.

## Story entry mapping

| Epic | Story ID | Source story title | `v6_key` | v7 status |
|---:|---:|---|---|---|
| 1 | 1 | Backend skeleton with enforced module boundaries | `1-1-backend-skeleton-with-enforced-module-boundaries` | backlog |
| 1 | 2 | Frontend skeleton with colorful light/dark theme | `1-2-frontend-skeleton-with-colorful-light-dark-theme` | backlog |
| 1 | 3 | Exact decimal evaluation engine | `1-3-exact-decimal-evaluation-engine` | backlog |
| 1 | 4 | Evaluation API with a contract-first OpenAPI | `1-4-evaluation-api-with-a-contract-first-openapi` | backlog |
| 1 | 5 | Keypad and display for digits, decimals and the four operations | `1-5-keypad-and-display-for-digits-decimals-and-the-four-operations` | backlog |
| 1 | 6 | Sign toggle, clear, clear entry and backspace | `1-6-sign-toggle-clear-clear-entry-and-backspace` | backlog |
| 1 | 7 | Percent | `1-7-percent` | backlog |
| 1 | 8 | Plain-language errors and recovery | `1-8-plain-language-errors-and-recovery` | backlog |
| 1 | 9 | Keyboard operation and accessible keypad | `1-9-keyboard-operation-and-accessible-keypad` | backlog |
| 1 | 10 | One-command run and automated checks | `1-10-one-command-run-and-automated-checks` | backlog |
| 2 | 1 | Evaluate expressions with precedence and parentheses | `2-1-evaluate-expressions-with-precedence-and-parentheses` | backlog |
| 2 | 2 | Syntax errors that show where the problem is | `2-2-syntax-errors-that-show-where-the-problem-is` | backlog |
| 2 | 3 | Type or paste a full expression into the display | `2-3-type-or-paste-a-full-expression-into-the-display` | backlog |
| 2 | 4 | Scientific view with core functions and constants | `2-4-scientific-view-with-core-functions-and-constants` | backlog |
| 2 | 5 | Trigonometry with a DEG/RAD/GRAD toggle | `2-5-trigonometry-with-a-deg-rad-grad-toggle` | backlog |
| 3 | 1 | The engine reports what it actually does | `3-1-the-engine-reports-what-it-actually-does` | backlog |
| 3 | 2 | Assemble the trace from events | `3-2-assemble-the-trace-from-events` | backlog |
| 3 | 3 | Return the trace with the result | `3-3-return-the-trace-with-the-result` | backlog |
| 3 | 4 | Trace Panel beside the calculator | `3-4-trace-panel-beside-the-calculator` | backlog |
| 3 | 5 | Phases, steps, detail and metrics in the panel | `3-5-phases-steps-detail-and-metrics-in-the-panel` | backlog |
| 3 | 6 | Keyboard and screen-reader access to the Trace Panel | `3-6-keyboard-and-screen-reader-access-to-the-trace-panel` | backlog |
| 4 | 1 | Settings sheet with a persisted theme | `4-1-settings-sheet-with-a-persisted-theme` | backlog |
| 4 | 2 | Precision and number grouping | `4-2-precision-and-number-grouping` | backlog |
| 4 | 3 | Default angle unit preference | `4-3-default-angle-unit-preference` | backlog |
| 5 | 1 | Memory keys | `5-1-memory-keys` | backlog |
| 5 | 2 | Memory survives reloads | `5-2-memory-survives-reloads` | backlog |
| 5 | 3 | Record every successful calculation | `5-3-record-every-successful-calculation` | backlog |
| 5 | 4 | History drawer with pages | `5-4-history-drawer-with-pages` | backlog |
| 5 | 5 | Search history | `5-5-search-history` | backlog |
| 5 | 6 | Recall an earlier calculation | `5-6-recall-an-earlier-calculation` | backlog |
| 5 | 7 | Delete one entry or clear all | `5-7-delete-one-entry-or-clear-all` | backlog |
| 6 | 1 | Units defined as data | `6-1-units-defined-as-data` | backlog |
| 6 | 2 | Convert length, mass, volume and time | `6-2-convert-length-mass-volume-and-time` | backlog |
| 6 | 3 | Temperature conversions | `6-3-temperature-conversions` | backlog |
| 6 | 4 | Converter view with two linked fields | `6-4-converter-view-with-two-linked-fields` | backlog |
| 7 | 1 | Programmer view with four-base display | `7-1-programmer-view-with-four-base-display` | backlog |
| 7 | 2 | Word size selection | `7-2-word-size-selection` | backlog |
| 7 | 3 | Bitwise operations | `7-3-bitwise-operations` | backlog |

## Configuration and references

- Set `core.active_initiative = "initiative-simplemathcalc"` in `_bmad/custom/config.user.toml`; keep `core.output_folder` unchanged.
- Add a team override for `modules.core-tools.design_system` in `_bmad/custom/config.toml` pointing to `_bmad-output/initiative-simplemathcalc/ux-simpleMathcalc-2026-10-21/DESIGN.md`. Do not edit installer-managed `_bmad/config.toml` for this path rewrite.
- Leave the old v6 `planning_artifacts` and `implementation_artifacts` keys in `_bmad/config.toml` alone; setup owns that file.
- `AGENTS.md` outside the output store currently links to the old planning and implementation paths (`AGENTS.md` lines 5 and 14–18). The migration guide says not to edit outside-store files during migration. Those references will be listed in the report for a follow-up refresh; after migration, they will need to point at the new initiative paths and describe the archived tracker accurately.
- `_bmad-output/prompt.md` remains at its current path as requested.

## Repository history prerequisite

The migration guide requires a commit of the current repository state before moving files and commits after its migration phases. The worktree is currently dirty: it contains the BMad setup changes, the new `AGENTS.md`, and the epic, experience, and tracker updates from this review. Approval of this plan includes committing that current state, excluding the migration backup; no commit or migration move has happened yet. If you want the existing changes committed separately or excluded, revise this plan before approval.

## Verification to record after approval

- Run the v7 `tickets.py status` command against `initiative-simplemathcalc/`; it must exit successfully and show seven epics and 38 backlog entries.
- Compare each migrated story entry with the source story heading and acceptance criteria preserved in `archive-v6/`; record any omission or mismatch.
- Verify all moved document files and imports exist, every live internal path resolves, and the `DESIGN.md` config override and active initiative resolve.
- Check external path references in `AGENTS.md` and report them without modifying that file during migration.
- Verify backup contents remain intact and uncommitted.
- Keep this plan in `draft` if a required check fails; mark it `done` only after all applicable checks pass.
