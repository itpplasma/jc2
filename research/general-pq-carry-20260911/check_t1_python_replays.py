#!/usr/bin/env python3
"""Independent oracle for t1-python-replays-cluster-sonnet-20260914.md.

Recomputes SHA256 of the five repository files named in the T1 packet
directly from bytes on disk (hashlib only) and compares against the
digests recorded, independently, in the already-audited notes:
chart-system-two-three-certificate.md, chart-system-two-five-seven-
certificates.md, uniform-two-n-emptiness-author-proof.md and
controller-uniform/review-m3-collapse-endgame-opus.md. It shares no code
with the scripts it checks, with submit_py.sh, or with to_msolve.py.

PREDICTION (stated before running): every digest below matches the
current repository file bit-for-bit, since none of the five files was
edited to produce the cluster replay (they were scp'd verbatim).

Run: python3 check_t1_python_replays.py
No repository imports of the checked scripts, no subprocesses, no
networking, no file writes. Runs in well under a second.
"""
from __future__ import annotations

import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (filename, SHA256 recorded in an audited note, note that records it)
EXPECTED = [
    (
        "solve_chart_system_two_three.py",
        "5a9c883696acb179991e2ca4384b47823770f9fbff85e72e84c76f9ca22861fc",
        "chart-system-two-three-certificate.md (reproducer SHA256)",
    ),
    (
        "solve_chart_system_two_five_seven.py",
        "d22f3c83b835a76669023d38a23f815d9625e2aa47fdca450a3a066b18627080",
        "chart-system-two-five-seven-certificates.md (reproducer SHA256)",
    ),
    (
        "check_uniform_two_n_emptiness.py",
        "d46550911239ffbda93cd47f4821d07be440412940b38c167d360a01dbf7f594",
        "uniform-two-n-emptiness-author-proof.md (addendum B1, current digest)",
    ),
    (
        "check_m3n4_weighted_certificate.py",
        "2cbddcee928d7167622b862fd8466d96ab38df37cc9e7151dbc6ede54baf0172",
        "controller-uniform/review-m3-collapse-endgame-opus.md (pinned digest)",
    ),
    (
        "check_finite_moment_coordinates.py",
        "84f18cc0c3f0e0760dc3930ab8cbe044c402dba1dc714abe2d12414ae7d2056a",
        "controller-uniform/review-m3-collapse-endgame-opus.md (pinned digest)",
    ),
]


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> None:
    failures = 0
    for filename, expected_digest, source in EXPECTED:
        path = HERE / filename
        if not path.is_file():
            print(f"FAIL {filename}: file not found at {path}")
            failures += 1
            continue
        actual = sha256_of(path)
        if actual == expected_digest:
            print(f"PASS {filename} matches {source}: {actual}")
        else:
            print(
                f"FAIL {filename}: expected {expected_digest} "
                f"({source}), got {actual}"
            )
            failures += 1
    if failures:
        print(f"FAIL: {failures} of {len(EXPECTED)} digests mismatched")
        raise SystemExit(1)
    print(f"PASS: all {len(EXPECTED)} T1 replay-script digests match their audited notes")


if __name__ == "__main__":
    main()
