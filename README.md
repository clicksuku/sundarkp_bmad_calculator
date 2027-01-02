# Building a Small BMad Sprint Runner with tmux

BMad gives a software team useful roles: someone clarifies the requirement, someone implements it, and someone reviews the result. When one coding agent plays all those roles, the handoffs can disappear inside a long terminal session. A student sees a finished feature but misses how the team reached it.

I built a small tmux runner to make those handoffs visible. Five panes act as the team. A Python state machine gives each pane one job and moves a single BMad story through Requirements, Development, Review, and closure. The result is not a general-purpose project manager. It is a teaching tool small enough to read in an afternoon.

## Watch one story move

The ticket files are the source of truth. Each story describes what to build, how to verify it, and which stories must finish first. The runner selects one ready story and gives it the following path:

```text
Requirements → Dev → Review → Done → next story
                    ↓
              blocked on failure
```

The **Requirements** pane is read-only. It reads the ticket, its dependencies, and the relevant specifications, then writes a short handoff. It can say the story is not ready when the requirement is ambiguous. That happened during the calculator project when error recovery mentioned a Clear control, but the delivery plan placed editing controls in a later phase. The workflow stopped until the ticket made the boundary explicit.

The **Dev** pane receives that handoff and runs the BMad developer workflow. It implements the story, executes the checks, writes an evidence record, and marks the ticket `built` only after the acceptance criteria pass. It then hands the work to review. The runner does not treat a successful process exit as proof that the story is complete.

The **Review** pane receives a patch made by comparing the checkout before and after that one story. It checks the acceptance criteria and may fix confirmed problems in those files. The verdict has to be an explicit `PASS`. A failed review blocks the run with the evidence still available for inspection.

The **Orchestrator** pane records each transition. After a passing review, it marks the story done and selects the next eligible story. The **Status** pane prints ticket counts and the current story so observers can tell whether the team is moving or waiting.

## A state machine, not five independent agents

The important code is a deterministic state machine in `tools/bmad-tmux/bmad/runner.py`. The tmux panes are separate processes, but they all read and update one small JSON state file under `.git/bmad-tmux/`. Each process watches for the state it owns.

That separation keeps the roles honest. Requirements cannot edit code. Dev cannot mark its own work reviewed. Review cannot select the next story. The orchestrator advances a ticket only when the previous role produced the expected artifact or verdict.

The state also makes interruption safe. Stopping tmux does not erase the active story. If a check fails or a reviewer cannot verify a result, the state becomes `blocked`. After fixing the cause, `resume.sh` retries that step with the same ticket and local files.

## Three guardrails worth teaching

**Delivery phases need their own gate.** The calculator project divided one large release into smaller phases. BMad's ticket command understands dependencies, but it did not retain the extra delivery-phase property used by this project. A Phase III story could therefore appear ready while Phase II was unfinished. The runner reads the phase from each ticket entry and refuses a later phase until all earlier-phase stories are done or dropped. A native ticket query is advisory; the runner enforces the gate.

**A review patch should contain the story, not the toolchain.** Running a frontend build changed generated bundles and caches. The first version of the diff treated those files as part of the review and blocked when another build changed a hashed filename. The runner now ignores dependency folders, compiled output, caches, and test artifacts. It records the authored file scope when Dev finishes, compares the checkout before and after Review, and blocks if Review changes anything outside that scope. Generated files can change freely without becoming review evidence.

**Automation should not silently publish work.** This runner edits the working checkout and leaves changes uncommitted. It never stages, commits, pushes, or opens a pull request. That keeps a human between an experimental workflow and a shared branch. Local checks still matter: the developer and reviewer must build, test, and report evidence for the acceptance criteria they can verify locally.

## Try the workflow

The dry run exercises the state machine with fake agents in a temporary Git repository. It needs no model calls and is the quickest way to see success, failure, retry, review scope, generated-file filtering, and the phase gate.

```sh
python3 tools/bmad-tmux/bmad/dry-run.py
```

For a real run, install Python 3.11 or newer, Git, uv, tmux, and a Codex-compatible command-line agent. Start from the repository root:

```sh
tools/bmad-tmux/start.sh
tools/bmad-tmux/status.sh
tmux attach -t bmad-sundarkp_bmad_calc-sprint
```

Detach from tmux with `Ctrl-b`, then `d`. Stop the panes without deleting state with `tools/bmad-tmux/stop.sh`. When a run is blocked, correct the problem and use `tools/bmad-tmux/resume.sh`.

The runner uses the installed project's BMad workflows. It is intentionally tied to this repository's v7 ticket layout rather than pretending to support every BMad configuration. The compact role, environment, and troubleshooting reference is in `tools/bmad-tmux/README.md`.

## What is in the repository now

The first Phase I calculator was generated, tested in the browser, and reviewed. It is a local React and Spring Boot calculator with exact decimal arithmetic and recoverable errors. I archived that run under `_V1/` and kept it out of Git so students can inspect it locally without confusing it with a new run.

The Phase I tickets and epics are generated into `code/backend/`, `code/frontend/`, and `code/api/`. The first run's evidence remains under `_V1/evidence/` for local reference. Later phases stay locked until the generated Phase I result passes review.

The repository also ignores environment files, private keys, personal BMad configuration, dependencies, build output, logs, and caches. Automation is easier to trust when its boundary with local material is explicit.

## What the experiment taught me

The useful part of a multi-agent workflow is not the number of agents. It is whether each handoff has a clear contract. A handoff needs a real artifact, a bounded set of files, an explicit failure state, and a rule for when the next role may act.

tmux helped because it made waiting visible. A blocked Requirements pane told a better story than a spinner: the agent had found a requirement that the team had not actually settled. Once that became visible, the fix belonged in the specification, not in a more persuasive prompt.

That is the lesson I want students to take from the runner: automate the handoffs, keep failures inspectable, and leave the consequential decisions where a person can see them.
