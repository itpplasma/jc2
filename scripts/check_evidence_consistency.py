#!/usr/bin/env python3
"""Deterministic cross-check between docs/proof-graph.yaml and
scripts/frozen-checks.yaml. No network access; no checker execution.

(a) ERROR: every INDEPENDENT-PASS node must carry a `review:` field that
    names an existing file.
(b) WARNING: every node whose status is INDEPENDENT-PASS or (any status
    inside the active closure) or
    EXACT-COMPUTATION-SCOPED, and which has a `checker:` field or a .py
    entry in `files:`, must have a scripts/frozen-checks.yaml entry with
    result: PASS. Nodes that fail this are split into three classes:
      - active: in the depends_on closure of ACTIVE_CLOSURE_ROOT
      - demoted: node['execution'] marks it DEMOTED-BOUNDED-LANE/OBSOLETE
      - exploratory: everything else (residual, printed, not hidden)
    An id can be force-classified by listing it under the matching key in
    frozen-checks.yaml's top-level `evidence_class_overrides:` map (see
    scripts/README.md); this is the one explicit, documented override
    mechanism and it is printed whenever used.
(c) --strict makes ERRORs and any *active*-class WARNING exit 1. Demoted
    and exploratory WARNINGs are counted but never fail --strict.
    Diagnostics are sampled by default; --verbose prints every item.

This script never edits docs/proof-graph.yaml or scripts/frozen-checks.yaml.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pathlib
import yaml

REPO = Path(__file__).resolve().parent.parent
GRAPH_PATH = REPO / "docs" / "proof-graph.yaml"
FROZEN_PATH = REPO / "scripts" / "frozen-checks.yaml"

# The one named seed for the "active proof dependency" class (see PLAN.md P1
# and scripts/README.md). Nodes reachable from here via depends_on edges are
# on the critical path to the terminal q=3 consumer.
ACTIVE_CLOSURE_ROOT = "R27_Q3_SUBMERSION_COUPLED"

QUALIFYING_STATUSES = ("INDEPENDENT-PASS", "EXACT-COMPUTATION-SCOPED")


def load_graph() -> tuple[dict, list[dict]]:
    data = yaml.load(GRAPH_PATH.read_text(), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
    nodes = data.get("nodes", [])
    return data, nodes


def load_frozen() -> dict:
    if not FROZEN_PATH.exists():
        return {}
    return yaml.load(FROZEN_PATH.read_text(), Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)) or {}


def node_checker_files(n: dict) -> list[str]:
    out = []
    if "checker" in n:
        c = n["checker"]
        out.extend(c if isinstance(c, list) else [c])
    files = n.get("files", [])
    # Review and audit scripts belong to a reviewer, not to the node's own
    # evidence: they are replayed by their review note, never gate-frozen.
    out.extend(
        f for f in files
        if isinstance(f, str) and f.endswith(".py")
        and not pathlib.PurePath(f).name.startswith(("review_", "audit_"))
    )
    return out


def dependency_closure(nodes_by_id: dict, root: str) -> set[str]:
    """All node ids reachable from `root` by following depends_on edges
    (root's dependencies, transitively). root itself is not included
    unless it depends on itself (impossible in an acyclic graph)."""
    seen: set[str] = set()
    stack = [root]
    while stack:
        nid = stack.pop()
        n = nodes_by_id.get(nid)
        if n is None:
            continue
        for dep in n.get("depends_on", []) or []:
            if dep not in seen:
                seen.add(dep)
                stack.append(dep)
    return seen


def is_demoted(n: dict) -> bool:
    execution = n.get("execution", "") or ""
    return "DEMOTED" in execution or "OBSOLETE" in execution


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--strict", action="store_true",
                     help="exit 1 on ERRORs or active-class WARNINGs")
    ap.add_argument("--verbose", action="store_true", help="print every diagnostic and override")
    args = ap.parse_args()

    _, nodes = load_graph()
    nodes_by_id = {n["id"]: n for n in nodes}
    frozen = load_frozen()
    overrides = frozen.get("evidence_class_overrides", {}) if isinstance(frozen, dict) else {}

    errors: list[str] = []
    for n in nodes:
        if n.get("status") == "INDEPENDENT-PASS":
            review = n.get("review")
            if not review or review in ("pending", "file") or not (REPO / review).is_file():
                errors.append(f"{n['id']}: status INDEPENDENT-PASS but review={review!r} "
                              f"is not an existing file")

    active_closure = dependency_closure(nodes_by_id, ACTIVE_CLOSURE_ROOT)

    active_warn: list[str] = []
    demoted_warn: list[str] = []
    exploratory_warn: list[str] = []
    override_used: list[str] = []

    for n in nodes:
        # Inside the active closure every status counts: an AUTHOR-PROOF node
        # whose checker fails is a live-dependency risk, not history.
        if n.get("status") not in QUALIFYING_STATUSES and n["id"] not in active_closure:
            continue
        if not node_checker_files(n):
            continue
        nid = n["id"]
        entry = frozen.get(nid) if isinstance(frozen, dict) else None
        if isinstance(entry, dict) and entry.get("result") == "PASS":
            continue  # gated and passing: no warning
        # classify
        forced = None
        for cls, ids in overrides.items():
            if nid in (ids or []):
                forced = cls
                override_used.append(f"{nid}->{cls}")
        if forced:
            cls = forced
        elif is_demoted(n):
            cls = "demoted"
        elif nid in active_closure:
            cls = "active"
        else:
            cls = "exploratory"
        {"active": active_warn, "demoted": demoted_warn,
         "exploratory": exploratory_warn}[cls].append(nid)

    print(f"ERRORS: {len(errors)}")
    for e in errors if args.verbose else errors[:3]:
        print(f"  ERROR {e}")
    if not args.verbose and len(errors) > 3:
        print(f"  ... {len(errors) - 3} more errors; use --verbose")

    total_warn = len(active_warn) + len(demoted_warn) + len(exploratory_warn)
    print(f"WARNINGS: {total_warn} "
          f"(active={len(active_warn)} demoted={len(demoted_warn)} "
          f"exploratory={len(exploratory_warn)})")
    for label, ids in (("active", active_warn), ("demoted", demoted_warn),
                       ("exploratory", exploratory_warn)):
        for nid in sorted(ids) if args.verbose else sorted(ids)[:3]:
            print(f"  WARNING [{label}] {nid}: qualifying status but no frozen PASS entry")
        if not args.verbose and len(ids) > 3:
            print(f"  ... {len(ids) - 3} more {label} warnings; use --verbose")
    if override_used:
        print(f"OVERRIDES APPLIED: {len(override_used)} (evidence_class_overrides in scripts/frozen-checks.yaml)")
        for line in sorted(override_used) if args.verbose else sorted(override_used)[:3]:
            print(f"  {line}")
        if not args.verbose and len(override_used) > 3:
            print(f"  ... {len(override_used) - 3} more overrides; use --verbose")

    if errors:
        return 1
    if args.strict and active_warn:
        print("\nSTRICT FAILURE: active-class WARNINGs are not allowed to pass --strict")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
