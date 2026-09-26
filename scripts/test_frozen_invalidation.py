#!/usr/bin/env python3
"""Regression test for the R2 digest-miss bug (see scripts/README.md,
"extra_files"): a frozen entry that reaches a shared file only through
`importlib`/exec (not through the graph node's own `files:`) must still be
invalidated when that shared file changes.

Independent behavioral oracle: this does not merely read
scripts/frozen-checks.yaml and assert `extra_files` is present (that would
just check that a patch was applied). It calls gate.py's own
`digests_match`, the exact function the push gate uses to decide whether an
entry may be skipped, on a copy of the real registry whose recorded digest
for the shared file has been corrupted -- simulating "the shared file
changed since this entry was frozen" -- and asserts that function reports a
mismatch (forcing a rerun) for every dependent entry. If someone edits an
entry to drop `extra_files` again, or gate.py's check_set/digests_match
stops honoring it, this test fails.

Run directly: python3 scripts/test_frozen_invalidation.py
"""
from __future__ import annotations

import copy
import importlib.util
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
GATE_PATH = REPO / "scripts" / "gate.py"

SHARED_FILE = "research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py"
DEPENDENTS = [
    "R30_Q3_TWO_TWO_ONE_ONE_G5_PROJECTION",
    "R30_Q3_TWO_TWO_ONE_ONE_G5_GENERIC_SATURATION",
    "R30_Q3_TWO_TWO_ONE_ONE_G7_FINGERPRINT",
    "R30_Q3_TWO_TWO_ONE_ONE_ASYMMETRIC_G567",
]


def load_gate_module():
    spec = importlib.util.spec_from_file_location("gate", GATE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def main() -> int:
    gate = load_gate_module()
    graph_nodes = gate.load_graph_nodes()
    frozen = gate.load_frozen()

    failures: list[str] = []

    for nid in DEPENDENTS:
        if nid not in frozen:
            failures.append(f"{nid}: no frozen-checks.yaml entry to test")
            continue
        entry = frozen[nid]
        extra = entry.get("extra_files", [])
        if SHARED_FILE not in extra:
            failures.append(
                f"{nid}: extra_files does not list {SHARED_FILE!r}; "
                "the importlib/SAGE_WORKER dependency is not digested"
            )
            continue

        files = gate.check_set(graph_nodes.get(nid, []), entry)
        if SHARED_FILE not in files:
            failures.append(f"{nid}: check_set() lost {SHARED_FILE!r}")
            continue

        # Sanity: against the real, unmodified registry this entry currently
        # matches (proves the corrupted case below is the only thing that
        # changed, not a pre-existing digest drift from an unrelated edit).
        if entry.get("result") == "PASS" and not gate.digests_match(entry, files):
            failures.append(
                f"{nid}: digests_match() is already False on the unmodified "
                "registry (stale/edited entry) -- fix the entry before "
                "trusting this invalidation test"
            )
            continue

        # Perturb: simulate "the shared interpolation worker changed since
        # this entry was frozen" by corrupting only its recorded digest.
        corrupted = copy.deepcopy(entry)
        real_digest = corrupted["files"][SHARED_FILE]
        corrupted["files"][SHARED_FILE] = "0" * len(real_digest)

        if gate.digests_match(corrupted, files):
            failures.append(
                f"{nid}: digests_match() still reports a match after the "
                f"shared file {SHARED_FILE!r} was perturbed -- this entry "
                "would stay FROZEN with a stale PASS (R2 regression)"
            )

    if failures:
        print(f"FAIL: {len(failures)} transitive-invalidation check(s) failed")
        for f in failures:
            print(f"  {f}")
        return 1

    print(f"PASS: all {len(DEPENDENTS)} dependents of {SHARED_FILE} "
          "are correctly invalidated when its digest changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
