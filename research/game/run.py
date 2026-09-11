#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys

from core import (
    assert_snapshot_fresh,
    discriminate,
    game_root,
    load_candidate_cases,
    load_json,
    replay,
    run_commands,
    source_state,
    write_json,
)


def _snapshot():
    return load_json(game_root() / "snapshot.json")


def _controls():
    return load_json(game_root() / "controls.json")["controls"]


def _oracle_commands(kind: str):
    path = game_root() / "oracles" / "jc2.py"
    namespace = {}
    exec(compile(path.read_text(encoding="utf-8"), str(path), "exec"), namespace)
    return namespace[f"{kind.upper()}_COMMANDS"]


def status(_args):
    snap = _snapshot()
    rows = source_state(snap)
    payload = {
        "MODE": snap["mode"],
        "TERMINAL CLAIM": snap["terminal_claim"],
        "ESTABLISHED": snap["established"],
        "FIRST GAP": snap["first_gap"],
        "FALSIFIER": snap["falsifier"],
        "FORBIDDEN INFERENCES": snap["forbidden_inferences"],
        "CHECK": snap["check"],
        "PROGRAM COMPOSITION": snap.get("program_composition", {}),
        "FRONTIER SELECTION": snap.get("frontier_selection", {}),
        "MECHANISM DIVERSITY": snap["mechanism_diversity"],
        "MISSION LOOP": snap["mission_loop"],
        "authoritative_source_state": rows,
        "snapshot_fresh": all(row["ok"] for row in rows),
    }
    write_json(payload)
    return 0 if payload["snapshot_fresh"] else 2


def priorities(_args):
    snap = _snapshot()
    assert_snapshot_fresh(snap)
    cases = load_candidate_cases()
    selection = snap.get("frontier_selection", {})
    write_json({
        "cheap_discriminator": cases[0] if cases else None,
        "terminal_leverage": selection.get("terminal_leverage", []),
        "selection_rule": selection.get("selection_rule"),
        "non_claim": "Priority ordering is a research heuristic, not mathematical evidence.",
    })
    return 0


def do_replay(args):
    assert_snapshot_fresh(_snapshot())
    result = replay(args.model, _controls())
    write_json(result.as_dict())
    return 0 if result.ok else 1


def fast(_args):
    snap = _snapshot()
    assert_snapshot_fresh(snap)
    result = replay("baseline", _controls())
    oracle = run_commands(_oracle_commands("fast"))
    payload = {
        "mode": snap["mode"],
        "snapshot_fresh": True,
        "baseline_replay": result.as_dict(),
        "project_fast_oracles": oracle,
        "frontier_selection": snap.get("frontier_selection", {}),
        "mechanism_diversity": snap["mechanism_diversity"],
        "mission_loop": snap["mission_loop"],
        "mathematical_certification": False,
    }
    write_json(payload)
    return 0 if result.ok and oracle["ok"] else 1


def full(_args):
    snap = _snapshot()
    assert_snapshot_fresh(snap)
    result = replay("baseline", _controls())
    oracle = run_commands(_oracle_commands("full"))
    write_json({
        "mode": snap["mode"],
        "snapshot_fresh": True,
        "baseline_replay": result.as_dict(),
        "project_full_oracles": oracle,
        "mathematical_certification": False,
        "non_claim": "Finite/exact regression success does not prove original unrestricted JC2.",
    })
    return 0 if result.ok and oracle["ok"] else 1


def do_discriminate(args):
    assert_snapshot_fresh(_snapshot())
    payload = discriminate(args.model_a, args.model_b)
    payload.update({"model_a": args.model_a, "model_b": args.model_b})
    write_json(payload)
    return 0 if payload.get("found") else 3


def check_case(args):
    assert_snapshot_fresh(_snapshot())
    for control in _controls():
        if control["id"] == args.case_id:
            write_json({"type": "frozen_control", **control})
            return 0
    for case in load_candidate_cases():
        if case["id"] == args.case_id:
            write_json({
                "type": "candidate_case",
                "case": case,
                "observation": None,
                "warning": "Proposed discriminating case, not a frozen mathematical observation.",
            })
            return 0
    print(f"unknown case: {args.case_id}", file=sys.stderr)
    return 4


def main():
    parser = argparse.ArgumentParser(description="Executable backend for JC2's math-frontier workflow.")
    sub = parser.add_subparsers(dest="command", required=True)
    for name, fn in (("status", status), ("fast", fast), ("full", full), ("priorities", priorities)):
        p = sub.add_parser(name)
        p.set_defaults(func=fn)
    p = sub.add_parser("replay")
    p.add_argument("--model", default="baseline")
    p.set_defaults(func=do_replay)
    p = sub.add_parser("discriminate")
    p.add_argument("model_a")
    p.add_argument("model_b")
    p.set_defaults(func=do_discriminate)
    p = sub.add_parser("check-case")
    p.add_argument("case_id")
    p.set_defaults(func=check_case)
    args = parser.parse_args()
    try:
        raise SystemExit(args.func(args))
    except (RuntimeError, FileNotFoundError, AttributeError) as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(2)


if __name__ == "__main__":
    main()
