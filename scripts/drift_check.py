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

import os
import re
import sys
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
]
PLAN_MAX_LINES = 230
# A node above OPEN must name the record of a review by someone other than its
# author. These statuses need a tracked path; "pending" is not enough for them.
REVIEW_PATH_REQUIRED = {
    "INDEPENDENT-PASS",
    "PROVED HERE",
    "CONDITIONAL-REVIEWED-CANDIDATE",
    "AUTHOR-PROOF-CHAT-RECOVERY",
}
# Every AUTHOR-PROOF* status needs the field too, but may carry the literal
# "pending" until a reviewer looks at it; the count is reported in PLAN.md.
REVIEW_PENDING_OK_PREFIX = "AUTHOR-PROOF"
PLAN_MAX_STATUS_LINES = 4
AGENTS_MAX_LINES = 110
AGENTS_MAX_BYTES = 12000
ACTIVE_STYLE_FILES = [
    "AGENTS.md",
    "PLAN.md",
    "docs/agent/research-workflow.md",
    "research/AGENTS.md",
]
DEPRECATED_ACTIVE_PATTERNS = (
    (re.compile(r"\bterminal\b", re.IGNORECASE), "full-scope/reduced/final, as appropriate"),
    (re.compile(r"\bhostile\b", re.IGNORECASE), "stress-test/independent robustness"),
    (re.compile(r"\bfalsifier\b", re.IGNORECASE), "failure criterion"),
    (re.compile(r"\bblacklist\b", re.IGNORECASE), "record as retired/invalid"),
    (re.compile(r"\battack\b", re.IGNORECASE), "approach/analyze/investigate"),
    (re.compile(r"\bexploit\b", re.IGNORECASE), "use/apply"),
    (re.compile(r"\bleakage\b", re.IGNORECASE), "residual class/cokernel class"),
    (re.compile(r"\bworker\b", re.IGNORECASE), "research agent"),
    (re.compile(r"\bcontroller\b", re.IGNORECASE), "coordinator"),
    (re.compile(r"\boracle\b", re.IGNORECASE), "reference checker/independent verifier"),
    (re.compile(r"\bproducer\b", re.IGNORECASE), "construction method/derivation"),
    (re.compile(r"\bblocker\b", re.IGNORECASE), "open dependency"),
    (re.compile(r"\bkill\b", re.IGNORECASE), "invalidate/refute"),
)
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"'`\],;)]+")


def fail(problems: list[str], msg: str) -> None:
    problems.append(msg)


def check_canonical(problems: list[str]) -> None:
    for rel in CANONICAL:
        if not (REPO / rel).is_file():
            fail(problems, f"canonical file missing: {rel}")


def check_no_parallel_dashboard(problems: list[str]) -> None:
    """A second status surface is how the project loses its single source."""
    for p in REPO.glob("*.md"):
        if p.name in {"PLAN.md", "AGENTS.md", "README.md", "CLAUDE.md"}:
            # CLAUDE.md is a symlink to AGENTS.md so the Claude and Codex
            # entry points cannot drift apart; it is not a second dashboard.
            continue
        fail(problems, f"parallel top-level document: {p.name} (dashboards live in PLAN.md)")
    for pat in ("STATUS.md", "DASHBOARD.md", "PLAN2.md", "plan.md"):
        for p in REPO.rglob(pat):
            if "history" in p.parts or ".git" in p.parts or "research" in p.parts:
                continue
            fail(problems, f"parallel status file: {p.relative_to(REPO)}")


def check_plan_is_not_a_diary(problems: list[str]) -> None:
    plan = (REPO / "PLAN.md").read_text(encoding="utf-8").splitlines()
    if len(plan) > PLAN_MAX_LINES:
        fail(
            problems,
            f"PLAN.md has {len(plan)} lines (limit {PLAN_MAX_LINES}); it is a dashboard, "
            "not a log - compress it and move history to docs/route-ledger.md or a packet",
        )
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
    graph = yaml.safe_load((REPO / "docs" / "proof-graph.yaml").read_text(encoding="utf-8"))
    nodes = graph.get("nodes", [])
    ids = {n["id"] for n in nodes}
    tracked = tracked_files()
    checkered = 0
    for n in nodes:
        files = n.get("files", []) or ([n["file"]] if "file" in n else [])
        for f in files:
            if not (REPO / f).exists():
                fail(problems, f"node {n['id']} points at a missing file: {f}")
            elif tracked and f not in tracked:
                # a file present on disk but absent from git is invisible to every
                # other checkout; this is how research/literature/ was lost for a day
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
    graph = yaml.safe_load((REPO / "docs" / "proof-graph.yaml").read_text(encoding="utf-8"))
    tracked = tracked_files()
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
        if not (REPO / review).is_file():
            fail(problems, f"node {n['id']} has review: {review}, which is not a file")
        elif tracked and review not in tracked:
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
    lines = text.splitlines()
    size = len(text.encode("utf-8"))
    if len(lines) > AGENTS_MAX_LINES:
        fail(
            problems,
            f"AGENTS.md has {len(lines)} lines (limit {AGENTS_MAX_LINES}); "
            "move detailed research procedure to docs/agent/research-workflow.md",
        )
    if size > AGENTS_MAX_BYTES:
        fail(
            problems,
            f"AGENTS.md has {size} bytes (limit {AGENTS_MAX_BYTES}); "
            "keep it as a compact task router",
        )

    required = (
        "## Task routing",
        "Git-only",
        "docs/agent/research-workflow.md",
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


def check_active_language(problems: list[str]) -> None:
    """Active instructions use literal math/engineering terms, not legacy metaphors."""
    for rel in ACTIVE_STYLE_FILES:
        path = REPO / rel
        if not path.is_file():
            fail(problems, f"active agent/style file missing: {rel}")
            continue
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for pattern, replacement in DEPRECATED_ACTIVE_PATTERNS:
                if pattern.search(line):
                    fail(
                        problems,
                        f"{rel}:{lineno} uses deprecated project jargon "
                        f"{pattern.pattern!r}; prefer {replacement}. Historical source "
                        "files and stable identifiers are not rewritten by this check.",
                    )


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
    for rel in ("PLAN.md", "docs/route-ledger.md", "docs/literature.md", "docs/proof-graph.yaml"):
        if rel not in agents:
            fail(problems, f"AGENTS.md no longer points a new reader at {rel}")


def main() -> int:
    problems: list[str] = []
    summary: list[str] = []
    check_canonical(problems)
    check_no_parallel_dashboard(problems)
    check_plan_is_not_a_diary(problems)
    check_graph(problems)
    check_review_field(problems, summary)
    check_citations(problems)
    check_agent_surface(problems)
    check_active_language(problems)
    check_claude_entry_point(problems)
    check_agents_pointers(problems)
    for line in summary:
        print(line)
    if problems:
        print("DRIFT CHECK FAILED")
        for p in problems:
            print("  -", p)
        return 1
    print("drift check: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
