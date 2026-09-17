#!/usr/bin/env python3
"""Independent stdlib oracle for the zero-root signed-face argument.

This implementation does not import SymPy or code from check_zero_root.py.
It discovers integer points on signed-weight lines by rectangle enumeration,
uses dictionary convolution to form powers, and recovers the first slope from
the expanded support using Fraction arithmetic.
"""
from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path


HERE = Path(__file__).resolve().parent
OUT = HERE / "results" / "oracle.json"


def multiply(p: dict[tuple[int, int], int],
             q: dict[tuple[int, int], int]) -> dict[tuple[int, int], int]:
    out: dict[tuple[int, int], int] = {}
    for (i, j), c in p.items():
        for (k, ell), d in q.items():
            key = (i+k, j+ell)
            out[key] = out.get(key, 0)+c*d
    return {mon: c for mon, c in out.items() if c != 0}


def power(p: dict[tuple[int, int], int], r: int) -> dict[tuple[int, int], int]:
    out = {(0, 0): 1}
    for _ in range(r):
        out = multiply(out, p)
    return out


def specialize_y_one(p: dict[tuple[int, int], int]) -> dict[int, int]:
    out: dict[int, int] = {}
    for (i, _j), c in p.items():
        out[i] = out.get(i, 0)+c
    return {i: c for i, c in out.items() if c != 0}


failures: list[str] = []
cases = 0
zero_strata = 0

for A, B in product(range(1, 4), repeat=2):
    if gcd(A, B) != 1:
        continue
    for u in range(1, 7):
        for v in range(1, 7):
            D = B*v-A*u
            if D <= 0:
                continue
            # Discover the full nonnegative part of the line rather than use
            # its parametric formula.
            line = [(a, b) for a in range(u+1) for b in range(v+1)
                    if A*a-B*b == A*u-B*v]
            if len(line) < 2 or not any(a == 0 and b > 0 for a, b in line):
                continue
            interior = [pt for pt in line if pt not in ((u, v), min(line))]
            # Enumerate all zero/nonzero patterns on up to four interior sites.
            interior = interior[:4]
            for mask in range(1 << len(interior)):
                selected = [(u, v), min(line)]
                selected += [pt for n, pt in enumerate(interior) if mask & (1 << n)]
                selected = sorted(set(selected))
                H = {pt: (1 if pt == (u, v) else (-1)**(pt[0]+pt[1])*(pt[0]+2))
                     for pt in selected}
                C = specialize_y_one(H)
                if len(C) != len(H):
                    failures.append(f"projection collision A={A},B={B},H={H}")
                    continue
                h = min(C)
                if C[h] == 0 or max(C) == h:
                    failures.append(f"bad nonzero-root factor A={A},B={B},C={C}")
                    continue
                for r in (2, 3, 4):
                    P = power(H, r)
                    ru, rv = r*u, r*v
                    lower = [(Fraction(rv-j, ru-i), (i, j))
                             for (i, j), c in P.items() if c and i < ru]
                    if not lower or min(q for q, _ in lower) != Fraction(A, B):
                        failures.append(
                            f"slope recovery A={A},B={B},r={r},support={sorted(P)}")
                    axis = {j: c for (i, j), c in P.items() if i == 0 and c}
                    if not axis or max(axis) <= 0:
                        failures.append(f"source-line loss A={A},B={B},r={r}")
                cases += 1
                zero_strata += len(interior)-mask.bit_count()

# Independent sharp control: a one-point line specialization stays monomial.
mono = {(5, 4): 3}
mono_C = specialize_y_one(mono)
if mono_C != {5: 3}:
    failures.append("monomial control failed")

payload = {
    "status": "PASS" if not failures else "FAIL",
    "cases": cases,
    "zero_strata": zero_strata,
    "failures": failures,
    "method": "stdlib rectangle enumeration, Fraction slopes, dictionary convolution",
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(payload, indent=2) + "\n")
print(f"{payload['status']}: {cases} independently generated signed faces; "
      f"{zero_strata} zero coefficient strata")
if failures:
    for failure in failures[:20]:
        print(f"FAIL: {failure}")
raise SystemExit(0 if not failures else 1)
