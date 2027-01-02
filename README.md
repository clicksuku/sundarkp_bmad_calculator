# BMad tmux sprint runner

This is a small teaching tool for running a BMad ticket queue as a visible team. Five tmux panes act as Requirements, Dev, Review, Orchestrator, and Status. The Python runner moves one story through those roles and records its state in `.git/bmad-tmux/`.

It is deliberately local: the runner edits the checkout, leaves changes uncommitted, and asks Codex to do the implementation and review. The tmux panes let students watch the handoffs instead of seeing one long automated command.

## How one story moves

```text
Requirements → Dev → Review → Done → next story
                    ↓
              blocked on failure
```

The ticket files under `_bmad-output/initiative-simplemathcalc/tickets/` are the source of truth. Each story has a delivery phase and dependencies. The runner selects only a ready story from the target phase. A phase can finish with `phase-complete` while later phases remain planned.

Delivery gates are ordered. Phase II stays locked until every Phase I ticket is done. `BMAD_TMUX_DELIVERY_PHASE` chooses a target, but it cannot skip an unfinished earlier phase.

## Try the state machine

The dry run uses fake agents and a temporary Git repository. It is the quickest way to see recovery, scoped review, generated-file filtering, and phase gates without spending model tokens.

```sh
python3 tools/bmad-tmux/dry-run.py
```

Requirements: Python 3.11+, `git`, `uv`, `tmux`, and a Codex-compatible CLI. Start from the repository root:

```sh
tools/bmad-tmux/start.sh
tools/bmad-tmux/status.sh
tmux attach -t bmad-sundarkp_bmad_calc-sprint
```

Detach with `Ctrl-b`, then `d`. Stop the panes without deleting state:

```sh
tools/bmad-tmux/stop.sh
```

If a run is `blocked`, fix the reported problem and retry the same story:

```sh
tools/bmad-tmux/resume.sh
```

## Current checkout

The first completed Phase I run is kept as `_V1/`. It contains the working backend, frontend, API contract, its runbook in `_V1/README.md`, and the original ticket evidence in `_V1/evidence/`.

The BMad tickets and runner state have been reset to `planned`. The next run generates fresh Phase I code into the root-level `backend/`, `frontend/`, and `api/` folders from the architecture. Treat `_V1/` as a reference and leave it unchanged during that run.

## What to read

| Path | Purpose |
| --- | --- |
| `tools/bmad-tmux/README.md` | Runner behavior, requirements, and recovery |
| `tools/bmad-tmux/runner.py` | Complete state machine; begin at `cli()` near the bottom |
| `tools/bmad-tmux/start.sh`, `stop.sh`, `resume.sh`, `status.sh` | Small commands students type directly |
| `tools/bmad-tmux/*-agent.sh` | One wrapper per tmux pane role |
| `tools/bmad-tmux/dry-run.py` | Executable example of the runner's behavior |
| `_bmad-output/initiative-simplemathcalc/initiative-simplemathcalc.md` | Requirements, delivery phases, and the current gate |
| `_bmad-output/initiative-simplemathcalc/architecture-simpleMathcalc-2026-10-21/ARCHITECTURE-SPINE.md` | Target source layout and design rules |

The runner keeps state in `.git/bmad-tmux/state.json`, handoffs in `.git/bmad-tmux/handoffs/`, and temporary review snapshots beside them. That runtime folder is disposable; the BMad ticket files and evidence records are the durable artifacts.

## Keep local material out of Git

`.gitignore` excludes `_V1/`, environment files, private keys, personal BMad overrides, dependency folders, build output, logs, and local caches. Commit only authored source and the sanitized BMad artifacts. Never add credentials or personal data to an example file and then force-add a local file with `git add -f`.
