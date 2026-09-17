#!/usr/bin/env python3
"""Independent rational oracle for the associated-graded support table."""
from __future__ import annotations

import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path


def binom_fraction(a: Fraction, j: int) -> Fraction:
    out = Fraction(1)
    for q in range(j):
        out *= a - q
        out /= q + 1
    return out


def native_support(u: int, v: int, m: int) -> dict[tuple[int, int], Fraction]:
    g = u + v
    alpha = Fraction(u * m, g)
    out: dict[tuple[int, int], Fraction] = {}
    for j in range(m + 1):
        bj = binom_fraction(alpha, j)
        for a in range(j + 1):
            out[(a, m - a)] = out.get((a, m - a), Fraction(0)) + bj * comb(j, a) * (-1) ** (j - a)
    return {mon: c for mon, c in out.items() if c}


def allowed(u: int, v: int, s: int, m: int) -> bool:
    return all(a <= s * u and b <= s * v for a, b in native_support(u, v, m))


def main() -> int:
    rows = []
    for r, s in ((2, 3), (3, 5)):
        for u in range(1, 16):
            v = 16 - u
            if u == v:
                continue
            g = u + v
            modes = list(range(s * g + 1))
            got = [m for m in modes if allowed(u, v, s, m)]
            # This is the arithmetic prediction checked independently.
            h = g // gcd(u, v)
            predicted = [m for m in modes
                         if m <= min(s * u, s * v) or m % h == 0]
            assert got == predicted, (u, v, r, s, got, predicted)
            rows.append({"r": r, "s": s, "u": u, "v": v,
                         "allowed": len(got), "forced": len(modes) - len(got)})
    report = {"status": "PASS", "rows": rows,
              "scope": "independent exact Fraction oracle for top-form support arithmetic"}
    Path(__file__).with_name("oracle-results.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
