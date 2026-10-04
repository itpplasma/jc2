#!/usr/bin/env python3
"""Structural drift checks for the JC2 repository.

These are cheap, mechanical guards against the failure modes this repository
has actually suffered: the dashboard turning into an append-only diary, a
parallel status system appearing, graph nodes pointing at files that no longer
exist, checker references silently disappearing from the graph so that the gate
becomes vacuous, and citations drifting away from the verified bibliography.

Run directly, or automatically as part of `python3 scripts/gate.py`.
Exit code 0 means no drift; 1 means at least one violation.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
import subprocess
from functools import lru_cache
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parent.parent
CANONICAL = [
    "PLAN.md",
    "AGENTS.md",
    "docs/target.md",
    "docs/route-ledger.md",
    "docs/literature.md",
    "docs/proof-graph.yaml",
    "docs/discovery-queue.json",
    "docs/idea-sources.json",
]
NOTE_PATH_RE = re.compile(r"`((?:r\d\d-[a-z0-9-]+)/\d\d-[a-z0-9-]+\.md)`")
# A node above OPEN must name the record of a review by someone other than its
# author. These statuses need a tracked path; "pending" is not enough for them.
REVIEW_PATH_REQUIRED = {
    "INDEPENDENT-PASS",
    "INDEPENDENT-PASS-WITH-SCOPE",
    "PROVED HERE",
    "CONDITIONAL-REVIEWED-CANDIDATE",
    "AUTHOR-PROOF-CHAT-RECOVERY",
}
# Every AUTHOR-PROOF* status needs the field too, but may carry the literal
# "pending" until a reviewer looks at it; the count is reported in PLAN.md.
REVIEW_PENDING_OK_PREFIX = "AUTHOR-PROOF"
PLAN_MAX_STATUS_LINES = 4
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'`\],;)]+")


def fail(problems: list[str], msg: str) -> None:
    problems.append(msg)


def load_graph(problems: list[str]):
    """Parse the canonical graph, reporting a located error instead of a traceback.

    Every consumer (this check, scripts/gate.py, scripts/proof_context.py) dies
    if this file stops parsing, and it has twice been broken by an unquoted
    scalar. Name the line and column so the fix is obvious.
    """
    path = REPO / "docs" / "proof-graph.yaml"
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        mark = getattr(exc, "problem_mark", None)
        where = f" at line {mark.line + 1}, column {mark.column + 1}" if mark else ""
        fail(
            problems,
            f"docs/proof-graph.yaml does not parse as YAML{where}: "
            f"{getattr(exc, 'problem', exc)}. A value containing ': ' or an "
            "apostrophe must be quoted (every ' doubled inside '...').",
        )
        return None


def check_canonical(problems: list[str]) -> None:
    for rel in CANONICAL:
        if not (REPO / rel).is_file() and rel not in archived_files():
            fail(problems, f"canonical file missing: {rel}")


@lru_cache(maxsize=1)
def archived_files() -> set[str]:
    """Paths available at the exact immutable archive revision in the graph."""
    graph = load_graph([])
    commit = (((graph or {}).get("metadata") or {}).get("archive") or {}).get("commit")
    if not commit:
        return set()
    try:
        out = subprocess.check_output(
            ["git", "ls-tree", "-r", "--name-only", "-z", str(commit)],
            cwd=REPO,
            timeout=60,
        )
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return set()
    return {p.decode("utf-8") for p in out.split(b"\0") if p}


def check_no_parallel_dashboard(problems: list[str]) -> None:
    """A second status surface is how the project loses its single source."""
    for p in REPO.glob("*.md"):
        if p.name in {"PLAN.md", "AGENTS.md", "README.md", "CLAUDE.md"}:
            # CLAUDE.md is a symlink to AGENTS.md so the Claude and Codex
            # entry points cannot drift apart; it is not a second dashboard.
            continue
        fail(problems, f"parallel top-level document: {p.name} (dashboards live in PLAN.md)")
    # Walk real directory entries. Path.rglob is case-insensitive on macOS and
    # Windows AND yields the pattern's spelling, so "plan.md" there silently
    # matches the canonical PLAN.md; os.walk reports the name as stored.
    banned = {"STATUS.md", "DASHBOARD.md", "PLAN2.md", "plan.md"}
    skip = {"history", ".git", "research", "external"}
    for root, dirs, files in os.walk(REPO):
        rel = Path(root).relative_to(REPO)
        if skip & set(rel.parts):
            dirs[:] = []
            continue
        dirs[:] = [d for d in dirs if d not in skip]
        for name in files:
            if name in banned:
                fail(problems,
                     f"parallel status file: {(rel / name).as_posix()}")


def check_plan_is_not_a_diary(problems: list[str]) -> None:
    plan = (REPO / "PLAN.md").read_text(encoding="utf-8").splitlines()
    status = [l for l in plan if l.startswith("Status (")]
    if len(status) > PLAN_MAX_STATUS_LINES:
        fail(
            problems,
            f"PLAN.md carries {len(status)} status lines (limit {PLAN_MAX_STATUS_LINES}); "
            "status lines are rewritten in place, one per lane in flight",
        )
    lanes = [re.sub(r"^Status \(([^,]+),.*$", r"\1", l).strip() for l in status]
    dupes = {l for l in lanes if lanes.count(l) > 1}
    if dupes:
        fail(problems, f"PLAN.md has several status lines for the same lane: {sorted(dupes)}")


def tracked_files() -> set[str]:
    import subprocess
    out = subprocess.run(["git", "ls-files"], cwd=REPO, capture_output=True, text=True, timeout=60)
    return set(out.stdout.split("\n")) if out.returncode == 0 else set()


def check_graph(problems: list[str]) -> None:
    graph = load_graph(problems)
    if graph is None:
        return
    nodes = graph.get("nodes", [])
    ids = {n["id"] for n in nodes}
    tracked = tracked_files()
    archived = archived_files()
    checkered = 0
    for n in nodes:
        files = n.get("files", []) or ([n["file"]] if "file" in n else [])
        for f in files:
            if not (REPO / f).exists() and f not in archived:
                fail(problems, f"node {n['id']} points at a missing file: {f}")
            elif (REPO / f).exists() and tracked and f not in tracked and f not in archived:
                # a file present on disk but absent from git is invisible to every
                # other checkout unless the immutable archive already carries it.
                fail(problems, f"node {n['id']} points at an UNTRACKED file: {f}")
            if str(f).endswith(".py"):
                checkered += 1
        for dep in n.get("depends_on", []) or []:
            if dep not in ids:
                fail(problems, f"node {n['id']} depends on unknown node {dep}")
    if checkered == 0:
        fail(
            problems,
            "no graph node carries a .py checker: the gate would select nothing and pass "
            "vacuously (this happened once and went unnoticed across three consolidations)",
        )


def check_review_field(problems: list[str], summary: list[str]) -> None:
    """Every claim above OPEN names its review record, or is counted as unreviewed."""
    graph = load_graph(problems)
    if graph is None:
        return
    tracked = tracked_files()
    archived = archived_files()
    unreviewed = 0
    for n in graph.get("nodes", []):
        status = n.get("status", "")
        needs_path = status in REVIEW_PATH_REQUIRED
        pending_ok = status.startswith(REVIEW_PENDING_OK_PREFIX) and not needs_path
        if not (needs_path or pending_ok):
            continue
        review = n.get("review")
        if review is None:
            fail(
                problems,
                f"node {n['id']} has status {status} but no review: field "
                "(a node above OPEN names the record of a review by someone other "
                "than its author; AUTHOR-PROOF may say 'pending')",
            )
            unreviewed += 1
            continue
        review = str(review).strip()
        if review == "pending":
            if needs_path:
                fail(
                    problems,
                    f"node {n['id']} has status {status}, which may not be 'pending': "
                    "give the tracked path of the review record",
                )
            unreviewed += 1
            continue
        if not (REPO / review).is_file() and review not in archived:
            fail(problems, f"node {n['id']} has review: {review}, which is not a file")
        elif (REPO / review).is_file() and tracked and review not in tracked and review not in archived:
            fail(problems, f"node {n['id']} has review: {review}, which is UNTRACKED")
    summary.append(f"unreviewed AUTHOR-PROOF nodes: {unreviewed}")


def check_citations(problems: list[str]) -> None:
    """Every DOI used in the live docs must appear in the verified bibliography."""
    bib = (REPO / "docs" / "literature.md").read_text(encoding="utf-8")
    known = set(DOI_RE.findall(bib))
    for p in sorted((REPO / "docs").glob("*.md")):
        if p.name in {"literature.md"}:
            continue
        for doi in DOI_RE.findall(p.read_text(encoding="utf-8")):
            if doi.rstrip(".,;:") not in {k.rstrip(".,;:") for k in known}:
                fail(
                    problems,
                    f"{p.relative_to(REPO)} cites {doi}, which is not in docs/literature.md "
                    "(add it there, verified, in the same commit)",
                )


def check_agent_surface(problems: list[str]) -> None:
    """Keep the always-loaded agent guide small and task-routed."""
    path = REPO / "AGENTS.md"
    text = path.read_text(encoding="utf-8")

    # Enforce usable progressive-disclosure entry points, not old headings,
    # transport slogans, or unconditional loading of optional dossiers.
    required = (
        "PLAN.md",
        "docs/agent/mathematical-contract.md",
        "scripts/proof_context.py",
    )
    for marker in required:
        if marker not in text:
            fail(problems, f"AGENTS.md is missing task-routing marker: {marker}")

    lower = text.lower()
    for phrase in (
        "read these four files before anything else",
        "read these files before anything else",
        "read the complete proof graph before",
    ):
        if phrase in lower:
            fail(
                problems,
                "AGENTS.md reintroduced blanket context loading; use progressive "
                "task-scoped context instead",
            )


def check_instruction_files(problems: list[str]) -> None:
    """Instruction documents must exist; their vocabulary is not a gate."""
    for rel in ("AGENTS.md", "PLAN.md", "docs/agent/rules.md", "research/AGENTS.md"):
        if not (REPO / rel).is_file():
            fail(problems, f"active instruction file missing: {rel}")


def check_discovery_work(problems: list[str]) -> None:
    """Validate current work selection without turning it into mathematical truth."""
    try:
        scripts = str(REPO / "scripts")
        if scripts not in sys.path:
            sys.path.insert(0, scripts)
        from discovery_queue import DiscoveryQueue, load_json
        from _proof_context_graph import State
        state = State(REPO, REPO / "docs" / "proof-graph.yaml")
        DiscoveryQueue(REPO, state.accepted).status()
        sources = load_json(REPO / "docs" / "idea-sources.json")
        globs = sources.get("globs") if isinstance(sources, dict) else None
        if not isinstance(globs, list) or not globs or any(not isinstance(x, str) or not x for x in globs):
            raise ValueError("idea-sources.json requires a nonempty string globs list")
    except (OSError, ValueError, KeyError, TypeError) as exc:
        fail(problems, "discovery work configuration: " + str(exc))


def check_graph_frontier(problems: list[str]) -> None:
    """The graph's explicit terminal target must name an existing node."""
    graph = load_graph(problems)
    if graph is None:
        return
    metadata = graph.get("metadata") or {}
    terminal = metadata.get("terminal_node")
    by_id = {node["id"]: node for node in graph.get("nodes", [])}
    if not terminal:
        fail(problems, "graph metadata names no terminal_node")
    elif terminal not in by_id:
        fail(problems, f"graph terminal_node names a missing node: {terminal}")
    elif by_id[terminal].get("status") != metadata.get("repository_status"):
        fail(problems, f"graph terminal node {terminal} disagrees with repository_status")


def check_plan_note_paths(problems: list[str]) -> None:
    """Every research note PLAN.md cites must resolve under research/.

    The dashboard used to cite notes as bare numbers ("note 06"), which did not
    resolve: research/r24-common-prefix/ alone has two files each for 02, 05,
    06, 07 and 08. Citations are paths now, so check they exist.
    """
    plan = (REPO / "PLAN.md").read_text(encoding="utf-8")
    for rel in sorted(set(NOTE_PATH_RE.findall(plan))):
        if not (REPO / "research" / rel).is_file():
            fail(problems, f"PLAN.md cites a missing research note: research/{rel}")


def check_claude_entry_point(problems: list[str]) -> None:
    """CLAUDE.md must stay a symlink to AGENTS.md, not a divergent copy."""
    path = REPO / "CLAUDE.md"
    if not path.is_symlink():
        fail(
            problems,
            "CLAUDE.md must be a symlink to AGENTS.md so the Claude and Codex "
            "entry points cannot drift apart; a real file would be a second, "
            "silently stale agent guide",
        )
    elif os.readlink(path) != "AGENTS.md":
        fail(problems, f"CLAUDE.md points at {os.readlink(path)}, not AGENTS.md")


def check_agents_pointers(problems: list[str]) -> None:
    agents = (REPO / "AGENTS.md").read_text(encoding="utf-8")
    for rel in ("PLAN.md", "docs/proof-graph.yaml", "metadata.archive", "scripts/proof_context.py"):
        if rel not in agents:
            fail(problems, f"AGENTS.md no longer points a new reader at {rel}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="print every diagnostic")
    args = parser.parse_args()
    problems: list[str] = []
    summary: list[str] = []
    check_canonical(problems)
    check_no_parallel_dashboard(problems)
    check_plan_is_not_a_diary(problems)
    check_graph(problems)
    check_review_field(problems, summary)
    check_citations(problems)
    check_agent_surface(problems)
    check_instruction_files(problems)
    check_discovery_work(problems)
    # Vocabulary is editorial policy, not evidence or structural integrity.
    # In particular, never reject terminology explicitly used by AGENTS.md.
    check_graph_frontier(problems)
    check_plan_note_paths(problems)
    check_claude_entry_point(problems)
    check_agents_pointers(problems)
    for line in summary:
        print(line)
    if problems:
        details = REPO / "scripts" / "gate-logs" / "drift-details.log"
        details.parent.mkdir(parents=True, exist_ok=True)
        details.write_text("\n".join(problems) + "\n", encoding="utf-8")
        print(f"DRIFT CHECK FAILED: {len(problems)} issue(s)")
        for problem in problems if args.verbose else problems[:5]:
            print("  -", problem)
        if not args.verbose and len(problems) > 5:
            print(f"  ... {len(problems) - 5} more; full diagnostics: {details}")
        return 1
    print("drift check: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
