#!/usr/bin/env python3
"""Run a local BMad ticket pipeline in independent tmux role sessions.

The ticket CLI remains the source of truth. Runtime state and handoffs live in
.git/bmad-tmux; implementation stays uncommitted in the project checkout.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
import tomllib
from datetime import datetime, timezone
from pathlib import Path

POLL_SECONDS = int(os.environ.get("BMAD_TMUX_POLL_SECONDS", "3"))
DELIVERY_PHASE_ENV = "BMAD_TMUX_DELIVERY_PHASE"
ROLE_NAMES = ("requirements", "dev", "review", "orchestrator", "status")
LOCAL_DELIVERY_RULE = (
    "Owner's local-only delivery ruling: never stage, commit, push, merge, or use GitHub. "
    "For criteria that mention committed artifacts or push/PR-triggered CI, verify the artifacts "
    "and equivalent checks in this local checkout (use a clean copied directory where useful), "
    "record the Git or hosted trigger as deferred, and do not block solely on that delivery step. "
    "Do not defer functional, security, accessibility, build, or test checks. Mark a ticket built "
    "only after its locally verifiable criteria pass and the deferred delivery evidence is explicit."
)


def run(args, *, cwd=None, check=True, capture=False):
    result = subprocess.run(
        [str(x) for x in args], cwd=cwd, text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )
    if check and result.returncode:
        detail = (result.stderr or result.stdout or "").strip() if capture else ""
        raise RuntimeError(f"command failed ({result.returncode}): {shlex.join(map(str, args))}\n{detail}")
    return result


def resolve_project(root: Path) -> dict:
    raw = run(
        [sys.executable, root / "_bmad/scripts/resolve_config.py", "--project-root", root,
         "--key", "core.output_folder", "--key", "core.active_initiative"],
        capture=True,
    ).stdout
    cfg = json.loads(raw)
    out = cfg["core.output_folder"].replace("{project-root}", str(root))
    initiative = cfg.get("core.active_initiative", "")
    if not initiative:
        raise RuntimeError("BMad has no core.active_initiative; set it before starting the sprint runner.")
    out_path = Path(out).resolve()
    initiative_path = out_path / initiative
    if not initiative_path.is_dir():
        raise RuntimeError(f"Active initiative folder does not exist: {initiative_path}")
    git_root = Path(run(["git", "rev-parse", "--show-toplevel"], cwd=root, capture=True).stdout.strip()).resolve()
    if out_path != git_root and git_root not in out_path.parents:
        raise RuntimeError("The active output folder must be inside the project checkout.")
    tickets_cli = root / "_bmad/method/scripts/tickets.py"
    if not tickets_cli.is_file():
        raise RuntimeError(f"BMad v7 ticket CLI not found: {tickets_cli}")
    state_dir = Path(run(["git", "rev-parse", "--git-path", "bmad-tmux"], cwd=root, capture=True).stdout.strip())
    if not state_dir.is_absolute():
        state_dir = root / state_dir
    return {
        "root": git_root,
        "output": out_path,
        "initiative": initiative,
        "initiative_path": initiative_path,
        "tickets_cli": tickets_cli,
        "state_dir": state_dir.resolve(),
    }


def ticket_call(project: dict, command: str, *args, cwd=None):
    root = cwd or project["root"]
    return run(
        [sys.executable, project["tickets_cli"], "--project-root", root,
         command, project["initiative_path"], *args], cwd=root, capture=True,
    ).stdout


def load_state(project: dict) -> dict:
    path = project["state_dir"] / "state.json"
    if not path.exists():
        return {"phase": "idle", "active": None, "updated_at": None}
    return json.loads(path.read_text())


def save_state(project: dict, state: dict):
    folder = project["state_dir"]
    folder.mkdir(parents=True, exist_ok=True)
    state["updated_at"] = datetime.now(timezone.utc).isoformat()
    tmp = folder / "state.json.tmp"
    tmp.write_text(json.dumps(state, indent=2) + "\n")
    tmp.replace(folder / "state.json")


def safe(value: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "-", value).strip("-").lower()


def set_container_status(path: Path, status: str):
    text = path.read_text()
    match = re.match(r"\A---\r?\n(.*?)\r?\n---(\r?\n|\Z)", text, re.S)
    if not match:
        raise RuntimeError(f"Container file has no valid YAML frontmatter: {path}")
    lines = match.group(1).splitlines()
    for index, line in enumerate(lines):
        if re.match(r"^status\s*:", line):
            lines[index] = f"status: {status}"
            break
    else:
        lines.append(f"status: {status}")
    ending = match.group(2)
    path.write_text("---\n" + "\n".join(lines) + "\n---" + ending + text[match.end():])


def epic_file(project: dict, active: dict) -> Path:
    slug = active["epic"]
    return project["initiative_path"] / "tickets" / slug / f"{slug}.md"


def agent_command(*, read_only=False) -> list[str]:
    binary = os.environ.get("BMAD_AGENT_CLI", "codex")
    if read_only:
        # Codex does not allow --sandbox and --approve-for-me together.
        # Explicitly disable approval prompts; exec is non-interactive, and the sandbox remains read-only.
        return [binary, "exec", "--sandbox", "read-only", "--config", 'approval_policy="never"']
    return [binary, "exec", "--approve-for-me"]


def invoke_agent(project: dict, prompt: str, cwd: Path, output_path: Path | None = None, *, read_only=False) -> int:
    cmd = agent_command(read_only=read_only) + ["--cd", str(cwd)]
    if output_path:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        cmd += ["--output-last-message", str(output_path)]
    cmd += ["-"]
    print(f"\n$ {shlex.join(cmd[:-1])} -\n", flush=True)
    return subprocess.run(cmd, cwd=cwd, input=prompt, text=True).returncode


def set_phase(project, phase, **changes):
    state = load_state(project)
    if phase == "blocked" and state.get("phase") != "blocked":
        state["resume_phase"] = state.get("phase")
    elif phase != "blocked":
        state.pop("resume_phase", None)
        state.pop("error", None)
    state["phase"] = phase
    state.update(changes)
    save_state(project, state)


def generated_path(relative: str) -> bool:
    """Return whether a checkout path is dependency state or generated output."""
    relative = relative.removeprefix("code/").removeprefix("_V1/")
    path = Path(relative)
    if any(part in {"node_modules", ".vite", ".vitest-cache", "__pycache__"} for part in path.parts):
        return True
    return (
        relative.startswith("frontend/dist/")
        or relative in {"frontend/dist", "frontend/tsconfig.tsbuildinfo"}
        or relative.startswith("backend/build/")
        or relative.startswith("backend/.gradle/")
    )


def local_project_path(relative: str) -> bool:
    return (
        bool(relative)
        and not relative.startswith("tools/bmad-tmux/")
        and relative != "_bmad/config.user.toml"
        and not generated_path(relative)
    )


def project_files(root: Path) -> dict[str, bytes]:
    """Read Git-visible files, including untracked files, without changing the index."""
    paths = run(["git", "ls-files", "--cached", "--others", "--exclude-standard", "-z"],
                cwd=root, capture=True).stdout.split("\0")
    files = {}
    for relative in paths:
        if not local_project_path(relative):
            continue
        path = root / relative
        if path.is_file() and not path.is_symlink():
            files[relative] = path.read_bytes()
    return files


def save_baseline(project: dict) -> Path:
    folder = Path(tempfile.mkdtemp(prefix="ticket-", dir=project["state_dir"]))
    files = project_files(project["root"])
    for relative, data in files.items():
        target = folder / "files" / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (folder / "manifest.json").write_text(json.dumps(sorted(files)) + "\n")
    return folder


def baseline_files(folder: Path) -> dict[str, bytes]:
    return {relative: (folder / "files" / relative).read_bytes()
            for relative in json.loads((folder / "manifest.json").read_text())
            if local_project_path(relative)}


def ticket_phases(project: dict) -> dict[tuple[str, int], int]:
    """Read delivery phases directly because BMad's ticket CLI does not retain them."""
    phases = {}
    root = project["initiative_path"] / "tickets"
    for breakdown in sorted(root.glob("*/tickets/tickets.toml")):
        epic = breakdown.parent.parent.name
        data = tomllib.loads(breakdown.read_text())
        for entry in data.get("entry", []):
            phase = entry.get("phase")
            if isinstance(phase, int):
                phases[(epic, int(entry["id"]))] = phase
    if not phases:
        raise RuntimeError("No delivery phase metadata found in ticket breakdowns.")
    return phases


def delivery_phase(project: dict, state: dict | None = None) -> int:
    phases = ticket_phases(project)
    configured = os.environ.get(DELIVERY_PHASE_ENV)
    if configured is None and state is not None:
        configured = state.get("delivery_phase")
    target = min(phases.values()) if configured in (None, "") else int(configured)
    if target not in set(phases.values()):
        raise RuntimeError(f"Delivery phase {target} has no tickets; available phases: {sorted(set(phases.values()))}.")
    earlier = [phase for phase in sorted(set(phases.values())) if phase < target]
    if earlier:
        rows = json.loads(ticket_call(project, "status")).get("tickets", [])
        for phase in earlier:
            unfinished = [
                row["ref"] for row in rows
                if row_phase(row, phases) == phase and row.get("state") not in ("done", "dropped")
            ]
            if unfinished:
                raise RuntimeError(
                    f"Delivery phase {target} is locked: phase {phase} still has unfinished tickets "
                    f"({', '.join(unfinished)})."
                )
    return target


def row_phase(row: dict, phases: dict[tuple[str, int], int]) -> int | None:
    try:
        return phases.get((str(row.get("epic", "")), int(row["id"])))
    except (KeyError, TypeError, ValueError):
        return None


def file_digest(data: bytes | None) -> str | None:
    return hashlib.sha256(data).hexdigest() if data is not None else None


def ticket_changes(project: dict, active: dict, scope: list[str] | None = None) -> tuple[list[str], Path]:
    before = baseline_files(Path(active["snapshot_dir"]))
    after = project_files(project["root"])
    paths = sorted(path for path in before.keys() | after.keys() if before.get(path) != after.get(path))
    if scope is not None:
        paths = [path for path in paths if path in scope]
    patch = []
    for path in paths:
        old, new = before.get(path), after.get(path)
        if b"\0" in (old or b"") + (new or b""):
            patch.append(f"Binary file changed: {path} ({hashlib.sha256(new or b'').hexdigest()})\n")
            continue
        patch.extend(difflib.unified_diff(
            (old or b"").decode("utf-8", errors="replace").splitlines(keepends=True),
            (new or b"").decode("utf-8", errors="replace").splitlines(keepends=True),
            fromfile=f"before/{path}" if old is not None else "/dev/null",
            tofile=f"after/{path}" if new is not None else "/dev/null",
        ))
    patch_file = project["state_dir"] / "handoffs" / f"{safe(active['ref'])}-changes.patch"
    patch_file.parent.mkdir(parents=True, exist_ok=True)
    patch_file.write_text("".join(patch))
    return paths, patch_file


def dev_review_scope(project: dict, active: dict) -> list[str]:
    baseline = baseline_files(Path(active["snapshot_dir"]))
    current = project_files(project["root"])
    source_paths = {path for path in baseline.keys() | current.keys()
                    if not path.startswith("_bmad-output/") and baseline.get(path) != current.get(path)}
    if not source_paths:
        raise RuntimeError("Ticket is built but produced no implementation changes.")
    review_scope, _ = ticket_changes(project, active)
    return review_scope


def find_ticket(project: dict, ref: str) -> dict:
    data = json.loads(ticket_call(project, "status"))
    for ticket in data.get("tickets", []):
        if ticket.get("ref") == ref:
            return ticket
    raise RuntimeError(f"Ticket {ref} disappeared from the active initiative.")


def worker_requirements(project):
    while True:
        state = load_state(project)
        active = state.get("active")
        if state.get("phase") == "select-pending" and active is None:
            try:
                phases = ticket_phases(project)
                target_phase = delivery_phase(project, state)
                data = json.loads(ticket_call(project, "next"))
            except Exception as exc:
                set_phase(project, "blocked", active=None, error=f"Ticket selection failed: {exc}")
                time.sleep(POLL_SECONDS)
                continue
            ready = [row for row in data.get("ready_to_start", [])
                     if row_phase(row, phases) == target_phase]
            if ready:
                row = ready[0]
                active = {"ref": row["ref"], "title": row["title"], "epic": row.get("epic"), "ticket": row}
                set_phase(project, "requirements-pending", active=active, delivery_phase=target_phase)
            else:
                blocked = [row for row in data.get("blocked", [])
                           if row_phase(row, phases) == target_phase]
                refine = [row for row in data.get("ready_to_refine", [])
                          if row_phase(row, phases) == target_phase]
                status_data = json.loads(ticket_call(project, "status"))
                target_rows = [row for row in status_data.get("tickets", [])
                               if row_phase(row, phases) == target_phase]
                target_done = sum(row.get("state") == "done" for row in target_rows)
                complete = bool(target_rows) and all(row.get("state") in ("done", "dropped")
                                                     for row in target_rows)
                set_phase(project, "phase-complete" if complete else "blocked", active=None,
                          delivery_phase=target_phase,
                          error=None if complete else
                          f"No build-ready tickets in delivery phase {target_phase}; "
                          f"{len(blocked)} blocked, {len(refine)} need refinement, "
                          f"and {target_done}/{len(target_rows)} are done.",
                          summary={"delivery_phase": target_phase, "ready": 0, "blocked": len(blocked),
                                   "ready_to_refine": len(refine), "done": target_done, "total": len(target_rows)})
            time.sleep(POLL_SECONDS)
            continue
        if active and state.get("phase") == "requirements-pending":
            ref = active["ref"]
            handoff = project["state_dir"] / "handoffs" / f"{safe(ref)}-requirements.md"
            handoff.parent.mkdir(parents=True, exist_ok=True)
            handoff.unlink(missing_ok=True)
            prompt = f"""You are the Requirements Analyser role in a reusable BMad sprint runner.
Analyze ticket {ref} directly from the project's BMad v7 artifacts. Do not invoke another agent skill or run a skill renderer; this role is read-only ticket analysis.
{LOCAL_DELIVERY_RULE}
Read the ticket, its epic and initiative documents, linked context, and all declared `after` dependencies. Do not edit source, ticket files, or git state.
Return a concise handoff containing: ticket goal, exact acceptance criteria, dependency state/evidence, relevant files and contracts, implementation risks, open questions, and a ready/not-ready decision. The runner saves your final response to the handoff path.
If blocked by a missing product decision, clearly return NOT READY and name the question. Do not invent requirements.
End with exactly one of these lines: BMAD_REQUIREMENTS_READY=YES or BMAD_REQUIREMENTS_READY=NO.
Ticket: {ref}
Initiative: {project['initiative_path']}
Handoff destination: {handoff}
"""
            try:
                code = invoke_agent(project, prompt, project["root"], handoff, read_only=True)
                report = handoff.read_text() if handoff.exists() else ""
            except Exception as exc:
                set_phase(project, "blocked", error=f"Requirements agent could not run for {ref}: {exc}")
                time.sleep(POLL_SECONDS)
                continue
            final_line = next((line.strip() for line in reversed(report.splitlines()) if line.strip()), "")
            decision_lines = [line.strip() for line in report.splitlines()
                              if line.strip() in {"BMAD_REQUIREMENTS_READY=YES", "BMAD_REQUIREMENTS_READY=NO"}]
            decision = decision_lines[-1] if decision_lines else ""
            if code == 0 and decision == "BMAD_REQUIREMENTS_READY=YES":
                set_phase(project, "requirements-ready", active={**active, "handoff": str(handoff)})
            elif code != 0:
                set_phase(project, "blocked", error=f"Requirements agent exited {code} for {ref}; inspect {handoff} and pane output.")
            elif decision == "BMAD_REQUIREMENTS_READY=NO":
                reason = report.replace("BMAD_REQUIREMENTS_READY=NO", "").strip()[-1200:] or "No blocker was stated."
                set_phase(project, "blocked", error=f"Requirements explicitly marked {ref} not ready. Handoff: {reason}")
            elif code == 0 and report.strip():
                # A missing sentinel is a formatting defect in an otherwise completed
                # read-only analysis; only an explicit NO is a product blocker.
                set_phase(project, "requirements-ready", active={
                    **active, "handoff": str(handoff),
                    "requirements_warning": f"Readiness marker missing; report ended with: {final_line[-160:]}",
                })
            else:
                reason = report[-1200:].strip() or "No handoff text was saved."
                set_phase(project, "blocked", error=f"Requirements agent returned no usable handoff for {ref}. Handoff: {reason}")
        time.sleep(POLL_SECONDS)


def worker_dev(project):
    while True:
        state = load_state(project)
        active = state.get("active")
        if active and state.get("phase") == "dev-pending":
            ref = active["ref"]
            try:
                handoff = Path(active["handoff"]).read_text()
            except Exception as exc:
                set_phase(project, "blocked", error=f"Requirements handoff is unavailable for {ref}: {exc}")
                time.sleep(POLL_SECONDS)
                continue
            prompt = f"""Invoke the installed BMad v7 `bmad-agent-dev` (Amelia) workflow to implement ticket {ref}.
Set `workflow.interactive=false`, `workflow.review=medium`, and `workflow.commit=none` for this unattended run.
{LOCAL_DELIVERY_RULE}
The Sprint Orchestrator already marked the ticket in progress in the project checkout.
Read AGENTS.md, the ticket, the handoff below, and all relevant architecture/UX/spec context. Follow the ticket's exact acceptance criteria.
Implement and run the applicable checks. Write the required BMad result record and acceptance-criteria evidence.
Do not stage, commit, push, merge, use GitHub, or modify another ticket. Stop after implementation, verification, and the built-in review pass; report concrete files and command outcomes.
After all acceptance criteria pass, mark only this ticket `built` with the BMad ticket CLI in this checkout. If implementation or verification fails, leave it in progress and report the blocker.

Requirements handoff:
{handoff}
"""
            try:
                code = invoke_agent(project, prompt, project["root"])
            except Exception as exc:
                set_phase(project, "blocked", error=f"Dev agent could not run for {ref}: {exc}")
                time.sleep(POLL_SECONDS)
                continue
            if code == 0:
                try:
                    ticket = find_ticket(project, ref)
                    if ticket.get("status") != "built":
                        raise RuntimeError(
                            f"BMad Dev exited successfully but ticket status is {ticket.get('status')!r}, not 'built'."
                        )
                    review_scope = dev_review_scope(project, active)
                    set_phase(project, "dev-ready", active={**active, "dev_exit": code, "review_scope": review_scope})
                except Exception as exc:
                    set_phase(project, "blocked", error=f"Dev handoff failed for {ref}: {exc}")
            else:
                set_phase(project, "blocked", error=f"Dev agent exited {code} for {ref}.")
        time.sleep(POLL_SECONDS)


def worker_review(project):
    while True:
        state = load_state(project)
        active = state.get("active")
        if active and state.get("phase") == "review-pending":
            try:
                guard = {path: digest for path, digest in active.get("review_outside_guard", {}).items()
                         if local_project_path(path)}
                current_files = project_files(project["root"])
                unrestored = sorted(path for path, digest in guard.items()
                                    if file_digest(current_files.get(path)) != digest)
                if unrestored:
                    raise RuntimeError(f"Restore review edits outside ticket scope before retrying: {unrestored}")
                scope_paths = [path for path in active["review_scope"] if local_project_path(path)]
                if scope_paths != active["review_scope"]:
                    active = {**active, "review_scope": scope_paths, "review_outside_guard": guard}
                    set_phase(project, "review-pending", active=active)
                _, patch_file = ticket_changes(project, active, scope_paths)
                if not scope_paths:
                    raise RuntimeError("No ticket-specific changes remain to review.")
                before_review = project_files(project["root"])
                verdict_file = project["state_dir"] / "handoffs" / f"{safe(active['ref'])}-review.md"
                verdict_file.parent.mkdir(parents=True, exist_ok=True)
                verdict_file.unlink(missing_ok=True)
                prompt = f"""You are the local Code Review role for BMad ticket {active['ref']}.
Read AGENTS.md, the ticket, its result record, and relevant architecture and UX contracts. Review correctness, acceptance criteria, tests, and cross-layer behavior at medium depth.
{LOCAL_DELIVERY_RULE}
Review only the ticket-specific changes in {patch_file} against this ticket's acceptance criteria. The patch compares the checkout immediately before this ticket with its current state, so earlier uncommitted work is excluded. Read other files only for context.
The files in scope are: {json.dumps(scope_paths)}.
Fix only confirmed issues in those files and run the checks documented by the project after fixes. For frontend serving checks use `npm run check:serve`; it starts Vite on an ephemeral localhost port, verifies the HTML and transformed application module, and shuts the server down in the same command. Do not require a clean `npm ci` if the registry tarballs are unavailable offline; report that check as unavailable and use installed dependencies for build and runtime checks. Leave all changes uncommitted locally; do not stage, commit, push, or use GitHub.
Return exactly one final line: BMAD_REVIEW_VERDICT=PASS if every acceptance criterion and check passes,
BMAD_REVIEW_VERDICT=BLOCKED if a confirmed issue remains, or BMAD_REVIEW_VERDICT=NOT_VERIFIED if any required check could not run.
Include findings, fixes, and verification evidence above that line.
"""
                code = invoke_agent(project, prompt, project["root"], verdict_file)
                after_review = project_files(project["root"])
                review_edits = {path for path in before_review.keys() | after_review.keys()
                                if before_review.get(path) != after_review.get(path)}
                outside_scope = sorted(review_edits - set(scope_paths))
                if outside_scope:
                    guard = {path: file_digest(before_review.get(path)) for path in outside_scope}
                    set_phase(project, "blocked", active={**active, "review_outside_guard": guard},
                              error=f"Review changed files outside ticket scope: {outside_scope}. Restore those edits before retrying.")
                    time.sleep(POLL_SECONDS)
                    continue
                report = verdict_file.read_text() if verdict_file.exists() else ""
                final_line = next((line.strip() for line in reversed(report.splitlines()) if line.strip()), "")
                passed = code == 0 and final_line == "BMAD_REVIEW_VERDICT=PASS"
                if passed:
                    set_phase(project, "review-passed", active={**active, "review_report": str(verdict_file)})
                else:
                    set_phase(project, "blocked", error=f"Review blocked for {active['ref']}; see {verdict_file}")
            except Exception as exc:
                set_phase(project, "blocked", error=f"Review failed for {active['ref']}: {exc}")
        time.sleep(POLL_SECONDS)


def worker_orchestrator(project):
    while True:
        state = load_state(project)
        active, phase = state.get("active"), state.get("phase")
        try:
            if phase == "idle" and active is None:
                set_phase(project, "select-pending", active=None)
            elif phase == "requirements-ready" and active:
                root = project["root"]
                head = run(["git", "rev-parse", "HEAD"], cwd=root, capture=True).stdout.strip()
                snapshot_dir = active.get("snapshot_dir") or str(save_baseline(project))
                if "snapshot_dir" not in active:
                    active = {**active, "snapshot_dir": snapshot_dir}
                    set_phase(project, "requirements-ready", active=active)
                cli = [sys.executable, project["tickets_cli"], "--project-root", root]
                run([*cli, "mark", project["initiative_path"], active["ref"], "ready-for-dev"], cwd=root)
                run([*cli, "mark", project["initiative_path"], active["ref"], "in-progress", "--baseline", head], cwd=root)
                set_container_status(epic_file(project, active), "in-progress")
                set_phase(project, "dev-pending", active={**active, "baseline": head, "snapshot_dir": snapshot_dir})
            elif phase == "dev-ready" and active:
                run([sys.executable, project["tickets_cli"], "--project-root", project["root"], "mark",
                     project["initiative_path"], active["ref"], "in-review"], cwd=project["root"])
                set_phase(project, "review-pending", active=active)
            elif phase == "review-passed" and active:
                ticket = find_ticket(project, active["ref"])
                if ticket.get("hitl") or ticket.get("done_checkpoint"):
                    raise RuntimeError(f"Ticket {active['ref']} requires a human done checkpoint; runner cannot mark it done automatically.")
                run([sys.executable, project["tickets_cli"], "--project-root", project["root"], "mark",
                     project["initiative_path"], active["ref"], "done"], cwd=project["root"])
                ticket_data = json.loads(ticket_call(project, "status"))
                epic_rows = [row for row in ticket_data.get("tickets", []) if row.get("epic") == active["epic"]]
                if epic_rows and all(row.get("state") == "done" for row in epic_rows):
                    set_container_status(epic_file(project, active), "done")
                set_phase(project, "closed", active=active)
            elif phase == "closed" and active:
                set_phase(project, "idle", active=None)
            elif phase == "blocked":
                print(f"BLOCKED: {state.get('error', 'unknown reason')}", flush=True)
            elif phase in ("complete", "phase-complete"):
                time.sleep(max(POLL_SECONDS, 10))
        except Exception as exc:
            set_phase(project, "blocked", error=str(exc))
            print(f"BLOCKED: {exc}", flush=True)
        time.sleep(POLL_SECONDS)


def worker_status(project):
    while True:
        try:
            state = load_state(project)
            active = state.get("active")
            data = json.loads(ticket_call(project, "status"))
            counts = data.get("counts", {})
            print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] "
                  f"stories={counts.get('total', 0)} done={counts.get('done', 0)} "
                  f"in_progress={counts.get('in-progress', 0)} review={counts.get('review', 0)} "
                  f"planned={counts.get('planned', 0)} active={active.get('ref') if active else '-'}",
                  flush=True)
            story_counts = {}
            for ticket in data.get("tickets", []):
                epic = ticket.get("epic", "unknown")
                slot = story_counts.setdefault(epic, {"total": 0, "done": 0})
                slot["total"] += 1
                slot["done"] += int(ticket.get("state") == "done")
            for epic in data.get("epics", []):
                slug = epic.get("slug")
                counts_for_epic = story_counts.get(slug, {"total": 0, "done": 0})
                print(f"  epic {epic.get('id', '?')} {slug}: {counts_for_epic['done']}/{counts_for_epic['total']} stories done; "
                      f"status={epic.get('status') or 'planned'}", flush=True)
        except Exception as exc:
            print(f"status poll failed: {exc}", flush=True)
        time.sleep(max(POLL_SECONDS, 15))


def check_prerequisites(project):
    agent_cli = os.environ.get("BMAD_AGENT_CLI", "codex")
    for binary in ("tmux", "git", "uv", agent_cli):
        if shutil.which(binary) is None:
            raise RuntimeError(f"Required executable not found: {binary}")
    queue = json.loads(ticket_call(project, "next"))
    if queue.get("unpinned_after") or queue.get("undeclared_after") or queue.get("order_conflict"):
        raise RuntimeError("Ticket dependency graph contains unpinned or conflicting dependencies; inspect `tickets.py next`.")


def warm_renderer(project):
    renderer = project["root"] / "_bmad/scripts/render_skill.py"
    if not renderer.is_file():
        raise RuntimeError(f"BMad skill renderer not found: {renderer}")
    try:
        run(["uv", "run", renderer, "--help"], cwd=project["root"], capture=True)
        run(["uv", "run", project["tickets_cli"], "--help"], cwd=project["root"], capture=True)
    except Exception as exc:
        raise RuntimeError(f"Could not run the BMad renderer or ticket CLI through uv: {exc}") from exc


def tmux_session(project):
    return f"bmad-{safe(project['root'].name)[:18]}-sprint"


def start(project):
    existing_state = load_state(project)
    if (project["state_dir"] / "state.json").exists():
        if existing_state.get("phase") == "blocked":
            raise RuntimeError("Runner is blocked; inspect with `status`, then use `resume` after resolving the blocker.")
        if existing_state.get("phase") == "phase-complete":
            raise RuntimeError("The target delivery phase is already complete; inspect it with `status`.")
    check_prerequisites(project)
    warm_renderer(project)
    project["state_dir"].mkdir(parents=True, exist_ok=True)
    name = tmux_session(project)
    if run(["tmux", "has-session", "-t", name], check=False).returncode == 0:
        raise RuntimeError(f"tmux session already exists: {name}; run `stop` before restarting.")
    if existing_state.get("phase") in ("idle", "complete"):
        save_state(project, {"phase": "idle", "active": None})
    agents_dir = Path(__file__).resolve().parent.parent / "agents"
    roles = ("orchestrator", "requirements", "dev", "review", "status")
    for index, role in enumerate(roles):
        wrapper = {
            "requirements": "requirements-analyser.sh", "dev": "dev-agent.sh",
            "review": "code-review.sh", "orchestrator": "sprint-orchestrator.sh",
            "status": "status-agent.sh",
        }[role]
        cmd = [str(agents_dir / wrapper), "--project-root", str(project["root"])]
        if index == 0:
            pane_id = run(["tmux", "new-session", "-d", "-P", "-F", "#{pane_id}", "-s", name,
                           "-c", project["root"], shlex.join(cmd)], capture=True).stdout.strip()
        else:
            pane_id = run(["tmux", "split-window", "-d", "-P", "-F", "#{pane_id}", "-t", f"{name}:0",
                           "-c", project["root"], shlex.join(cmd)], capture=True).stdout.strip()
        run(["tmux", "select-pane", "-t", pane_id, "-T", role])
    run(["tmux", "set-option", "-t", name, "pane-border-status", "top"])
    run(["tmux", "set-option", "-t", name, "pane-border-format", "#{pane_title}"])
    run(["tmux", "select-layout", "-t", name, "tiled"])
    print(f"started {name} with panes: {', '.join(roles)}")
    print(f"attach with: tmux attach -t {name}")


def stop(project):
    name = tmux_session(project)
    run(["tmux", "kill-session", "-t", name], check=False)
    print(f"stopped {name}; local files and runner state are retained")


def cli():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("start", "stop", "status", "resume", "worker"))
    parser.add_argument("--role", choices=ROLE_NAMES)
    parser.add_argument("--project-root", type=Path)
    args = parser.parse_args()
    project = resolve_project((args.project_root or Path.cwd()).resolve())
    if args.command == "start":
        start(project)
    elif args.command == "stop":
        stop(project)
    elif args.command == "status":
        print(json.dumps(load_state(project), indent=2))
        print(ticket_call(project, "status"))
    elif args.command == "resume":
        state = load_state(project)
        if state.get("phase") != "blocked":
            raise RuntimeError("resume requires blocked runner state; inspect status first.")
        active = state.get("active")
        if active:
            resume_phase = state.get("resume_phase")
            if resume_phase not in ("select-pending", "requirements-pending", "requirements-ready",
                                    "dev-pending", "dev-ready", "review-pending", "review-passed", "closed"):
                raise RuntimeError("No safe retry phase was recorded; inspect runner state and local files.")
            if resume_phase == "dev-pending" and find_ticket(project, active["ref"]).get("status") == "built":
                review_scope = dev_review_scope(project, active)
                set_phase(project, "dev-ready", active={**active, "review_scope": review_scope})
                print(f"Retained ticket {active['ref']} and local files; advancing verified build to review.")
                return
            set_phase(project, resume_phase, active=active)
            print(f"Retained ticket {active['ref']} and local files; retrying {resume_phase}.")
            return
        save_state(project, {"phase": "idle", "active": None})
        print("Runner reset to idle; the orchestrator will re-read tickets.py next.")
    elif args.command == "worker":
        if not args.role:
            parser.error("worker requires --role")
        {"requirements": worker_requirements, "dev": worker_dev, "review": worker_review,
         "orchestrator": worker_orchestrator, "status": worker_status}[args.role](project)


if __name__ == "__main__":
    try:
        cli()
    except KeyboardInterrupt:
        raise SystemExit(130)
    except Exception as exc:
        print(f"bmad-tmux: {exc}", file=sys.stderr)
        raise SystemExit(1)
