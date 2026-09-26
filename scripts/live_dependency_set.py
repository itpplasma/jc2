#!/usr/bin/env python3
"""Compute the live dependency set and its working-review gaps.

The live set is the union of the depends_on closures of: the frontier nodes
named in PLAN.md, every R30 q=3 [2,2,2]/[2,2,1,1] node, and every research
node that the formal repository (../jc2-formal) records as upstream_node(s).
Cross-model independent reviews (recorded in `cross_model_review:`) are required
only inside this set (owner policy, 19 September 2026); the Luna Max review in
`review:` remains the standard review for every node. Nodes outside the set are
historical and need no cross-model review.
"""
from __future__ import annotations
import argparse, pathlib, re, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
FORMAL = ROOT.parent / "jc2-formal" / "docs" / "proof-graph.yaml"
OPEN_LIKE = ("OPEN", "OPEN-STRATEGIC", "FALLBACK", "BLOCKED")


def load_nodes():
    g = yaml.safe_load((ROOT / "docs" / "proof-graph.yaml").read_text())["nodes"]
    return {n["id"]: n for n in g}


def formal_upstream():
    if not FORMAL.exists():
        return set()
    out = set()
    for n in yaml.safe_load(FORMAL.read_text())["nodes"]:
        if n.get("upstream_node"):
            out.add(n["upstream_node"])
        out.update(n.get("upstream_nodes") or [])
    return out


def live_set(ids):
    plan = (ROOT / "PLAN.md").read_text()
    roots = {i for i in re.findall(r"\b(R\d+_[A-Z0-9_]+)\b", plan) if i in ids}
    roots |= {i for i in ids if i.startswith("R30_Q3_TWO_TWO_")}
    roots |= {i for i in formal_upstream() if i in ids}
    seen, stack = set(), list(roots)
    while stack:
        i = stack.pop()
        if i in seen or i not in ids:
            continue
        seen.add(i)
        stack.extend(ids[i].get("depends_on") or [])
    return roots, seen


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--gaps", action="store_true", help="list only live nodes lacking a cross-model review file")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any gap remains")
    a = ap.parse_args()
    ids = load_nodes()
    roots, live = live_set(ids)
    gaps = []
    for i in sorted(live):
        n = ids[i]
        rv = n.get("cross_model_review")
        has = isinstance(rv, str) and rv.endswith(".md") and (ROOT / rv).exists()
        if not has and not str(n.get("status", "")).startswith(OPEN_LIKE):
            gaps.append(i)
        if not a.gaps:
            print(f"{i:<52} {str(n.get('status',''))[:26]:<26} luna={str(n.get('review'))[-40:]} cross={'file' if has else 'none'}")
    print(f"live set: {len(live)} nodes from {len(roots)} roots; review gaps: {len(gaps)}")
    for i in gaps:
        print("GAP", i)
    return 1 if (a.strict and gaps) else 0


if __name__ == "__main__":
    sys.exit(main())
