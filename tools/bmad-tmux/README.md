# BMad tmux sprint runner

This runner is a small orchestration layer for BMad v7 projects. It reads the active initiative from merged BMad config and uses that project's `tickets.py` as the source of truth. It does not maintain a second ticket database.

## What `start.sh` does

`start.sh` creates one tmux session with five tiled panes: Requirements, Dev, Review, Sprint Orchestrator, and Status. It then runs a serial pipeline, selecting one dependency-ready story at a time. For each story it:

1. Reads ticket artifacts and dependencies, then writes a requirements handoff.
2. Creates an isolated Git worktree and branch, marks the ticket in progress, and runs BMad Dev.
3. Requires the ticket CLI to report `built`, commits and pushes the work, and opens a GitHub PR.
4. Marks the ticket in review and runs BMad code review. Review fixes may be pushed to the same PR.
5. On a passing review, records the ticket as done in the PR branch and requests a squash merge.
6. Waits for GitHub to report the PR merged, fast-forwards the base checkout, removes the worktree, and selects the next ticket.

The pipeline stops in a visible `blocked` state if a step fails, a required human checkpoint exists, GitHub cannot merge the PR, or a ticket needs refinement. Inspect with `status.sh` and the pane output before taking recovery action. It does not silently skip a ticket.

## Can it guarantee complete code generation?

It automates the full ticket loop, but `start.sh` cannot guarantee every project reaches completion. Completion depends on the project having actionable tickets and context, the installed BMad workflows and Codex CLI being usable, successful implementation and review, GitHub access, and repository policies/checks allowing merges. A `hitl` or `done_checkpoint` ticket intentionally stops for human signoff. Pending checks can take up to the merge timeout; unresolved policy, conflicts, failed checks, missing credentials, or agent errors leave the runner blocked for inspection.

`complete` means the BMad ticket CLI reports every ticket done. It does not independently prove that the product meets requirements beyond the recorded acceptance criteria and checks. Review the generated code and evidence as part of normal project oversight.

## Run

From the BMad project root:

```bash
tools/bmad-tmux/start.sh
tools/bmad-tmux/status.sh
tmux ls
tmux attach -t bmad-<project>-sprint
```

Stop the role panes and session with `tools/bmad-tmux/stop.sh`. After fixing a blocked failure that has no retained worktree, run `tools/bmad-tmux/resume.sh`; it clears the stale active ticket and asks the tracker for the next eligible ticket. If a worktree exists, inspect the branch, ticket, and PR and recover manually instead of resetting that work.

Start requires a clean Git worktree (uncommitted files under `tools/bmad-tmux/` are allowed), a named current branch, an active initiative, a Git remote named `origin`, and `tmux`, `git`, `gh`, `uv`, and `codex` on `PATH`. Before creating the tmux session, it runs the project's BMad renderer with `--help` to resolve and warm its declared dependencies in uv's cache without writing generated project artifacts. The first start therefore needs working access to PyPI; later workflow runs reuse the cache. Authenticate `gh` before starting. The remote must allow branch pushes and PR creation/merge. If `GH_TOKEN` is set when starting, it is passed to the runner's tmux session; it is removed when that session is stopped. Git pushes still use the configured Git transport credentials, such as SSH, independently of the GitHub API token.

The runner uses the GitHub PR adapter (`gh`) and Codex CLI. Set `BMAD_AGENT_CLI` to a Codex-compatible executable name or path if your command is installed under a different name. The CLI must support `exec`, `--cd`, `--sandbox`, `--approve-for-me`, and `--output-last-message`. The project's BMad v7 Dev and code-review workflows must also be installed and usable in the Codex environment. Each role has a direct entrypoint: `requirements-analyser.sh`, `dev-agent.sh`, `code-review.sh`, `sprint-orchestrator.sh`, and `status-agent.sh`.

Set `BMAD_TMUX_POLL_SECONDS` to change state polling (default 3 seconds). Set `BMAD_PR_MERGE_TIMEOUT_SECONDS` to change the GitHub merge wait (default 1800 seconds). Runtime state, handoffs, and temporary worktrees live under `.git/bmad-tmux/`, outside the project artifacts.

## Recovery and status

The runner fails closed when a role exits unsuccessfully, Dev does not mark the ticket `built`, publication fails, review does not end with the exact `BMAD_REVIEW_VERDICT=PASS` marker, a human checkpoint is required, or merge does not complete. State and worktrees are retained for inspection. Use `tools/bmad-tmux/status.sh` and pane output first. `resume.sh` only resets a blocked run when there is no retained worktree; it does not repair code, resolve a conflict, change ticket requirements, or bypass a review or human checkpoint.

The Status pane polls BMad's ticket CLI and prints story and epic counts. Dropped, blocked, in-progress, and refinement-needed tickets prevent `complete`.
