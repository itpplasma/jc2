#!/usr/bin/env python3
"""Parse an msolve `-o` output file into EMPTY / FINITE / INFINITE / ERROR.

msolve output grammar (see `msolve -h`, msolve 0.10.1):

    [-1]:                          no solution in the algebraic closure
                                    (variety is empty)
    [1, nvars, -1, []]:            infinitely many solutions
                                    (positive-dimensional)
    [0, ...rational parametrization...]:
                                    finitely many solutions
                                    (zero-dimensional)

The leading integer is the dimension flag (-1 / 0 / 1). This script reads
that flag and reports a short verdict plus the raw head of the file, without
attempting to fully parse the rational parametrization.

Usage:
    check_msolve_result.py OUTFILE

Exit status: 0 for a well-formed EMPTY/FINITE/INFINITE result, 1 for an
unparseable/empty file, 2 for a missing file or bad usage.
"""
import re
import sys


def parse(text: str) -> dict:
    stripped = text.strip()
    if not stripped:
        return {
            "status": "ERROR",
            "detail": "empty output file (job likely still running, crashed, or was truncated)",
        }

    m = re.match(r"\[\s*(-?\d+)\s*(?:,\s*(-?\d+))?", stripped)
    if not m:
        return {
            "status": "ERROR",
            "detail": f"unrecognized output head: {stripped[:120]!r}",
        }

    dim = int(m.group(1))
    if dim == -1:
        return {
            "status": "EMPTY",
            "dimension": -1,
            "detail": "variety is empty over the given field",
        }
    if dim == 1:
        return {
            "status": "INFINITE",
            "dimension": 1,
            "detail": "positive-dimensional: infinitely many solutions",
        }
    if dim == 0:
        nvars = int(m.group(2)) if m.group(2) is not None else None
        return {
            "status": "FINITE",
            "dimension": 0,
            "nvars": nvars,
            "detail": "zero-dimensional: finitely many solutions (rational parametrization follows in file)",
        }
    return {
        "status": "UNKNOWN",
        "dimension": dim,
        "detail": f"unrecognized leading dimension flag {dim}",
    }


def main(argv: list) -> int:
    if len(argv) != 2:
        print("usage: check_msolve_result.py OUTFILE", file=sys.stderr)
        return 2

    path = argv[1]
    try:
        with open(path, "r") as fh:
            text = fh.read()
    except OSError as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        return 2

    result = parse(text)
    print(f"file      : {path}")
    for key in ("status", "dimension", "nvars", "detail"):
        if key in result:
            print(f"{key:9} : {result[key]}")

    return 0 if result["status"] in ("EMPTY", "FINITE", "INFINITE") else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
