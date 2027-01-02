# Runner reference

`runner.py` is a single-checkout BMad v7 orchestrator. It never stages, commits, pushes, or opens a pull request. Runtime files live in `.git/bmad-tmux/`, so stopping tmux does not erase the current story.

## Roles

| Pane or script | Job |
| --- | --- |
| Requirements | Reads the ticket and dependencies, then writes a handoff |
| Dev | Runs `bmad-agent-dev`, verifies the work, and marks the ticket `built` |
| Review | Reviews only the ticket patch, may fix confirmed issues, and returns a verdict |
| Orchestrator | Moves ticket states and closes a story after review |
| Status | Prints ticket counts every 15 seconds |

`start.sh`, `stop.sh`, `status.sh`, and `resume.sh` are the commands students use. The other shell files launch one worker role inside a tmux pane.

## State flow

```text
idle → select → requirements → dev → review → closed → idle
                         any failure → blocked → resume
all target tickets done → phase-complete
```

The runner saves `state.json` after every transition. A blocked state records the phase to retry. Review snapshots compare the checkout before and after one story, so earlier uncommitted work is context but not part of the new patch.

## Phase gates

Each ticket entry has a `phase`. BMad's ticket CLI ignores that field, so `runner.py` reads it from the TOML breakdown and adds the delivery gate. The default target is the lowest phase present. `BMAD_TMUX_DELIVERY_PHASE` can request another phase, but earlier phases must be done or dropped.

`phase-complete` belongs to the runner state. BMad's native `tickets.py next` does not enforce delivery phases.

## Generated files

Review diffs omit dependency, build, cache, and test output. The filter covers both root-level `backend/` and `frontend/` and their archived copies under `_V1/`. Add new generated paths to `generated_path()` in `runner.py` and to `.gitignore`.

## Environment

| Variable | Use |
| --- | --- |
| `BMAD_TMUX_DELIVERY_PHASE` | Override the target delivery phase |
| `BMAD_TMUX_POLL_SECONDS` | Change the state polling interval; default is 3 seconds |
| `BMAD_AGENT_CLI` | Use a Codex-compatible executable other than `codex` |

The agent CLI must support `exec`, `--cd`, `--sandbox`, `--approve-for-me`, and `--output-last-message`.

## Verify changes to the tool

```sh
python3 -m py_compile tools/bmad-tmux/runner.py tools/bmad-tmux/dry-run.py
python3 tools/bmad-tmux/dry-run.py
```

The dry run covers success, failed Dev and Review steps, out-of-scope review edits, generated files, a missing readiness marker, and an attempted phase jump.
