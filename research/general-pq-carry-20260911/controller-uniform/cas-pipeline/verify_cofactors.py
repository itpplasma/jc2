#!/usr/bin/env python3
"""verify_cofactors.py -- exact expansion check of a Nullstellensatz certificate.

Technical package T9.  A certificate produced by Singular (`liftstd` /
`lift`) or by Macaulay2 (`gb(..., ChangeMatrix => true)` and
`getChangeMatrix`) is a list of cofactors c_1..c_k for the generators
f_1..f_k of an msolve input file.  This script recomputes

    sum_i c_i f_i

in SymPy's sparse polynomial ring over Q -- a different engine from the one
that produced the cofactors -- and checks that it is exactly 1.  Nothing is
imported from the producing engine and no numerical evaluation is used.

usage:
    verify_cofactors.py SYSTEM.ms COFACTORS.txt [--expect 1]

COFACTORS.txt holds one cofactor per line, in the generator order of
SYSTEM.ms, in Singular or Macaulay2 output syntax: `^` or `**` for powers,
`*` for products, integer or rational coefficients, optional parentheses.
Blank lines and lines consisting of a single `0` are allowed.  A trailing
`;` or `,` per line is stripped.

Exit status 0 and the line `CERTIFICATE VERIFIED` only when the identity
holds exactly.
"""

import argparse
import re
import sys
import time
from pathlib import Path

import sympy as S
from sympy.polys.rings import ring


def parse_ms(path):
    """Variables, characteristic and generators of an msolve input file."""
    raw = Path(path).read_text().strip().split("\n")
    variables = [v.strip() for v in raw[0].split(",")]
    char = int(raw[1].strip())
    body = "".join(x.strip() for x in raw[2:])
    return variables, char, [chunk for chunk in body.split(",") if chunk]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("system")
    ap.add_argument("cofactors")
    ap.add_argument("--expect", default="1")
    args = ap.parse_args()

    variables, char, gens = parse_ms(args.system)
    if char != 0:
        print(f"refusing to certify over characteristic {char}: a certificate "
              f"is claimed over Q only", file=sys.stderr)
        return 2
    lines = [ln.strip().rstrip(";,").strip()
             for ln in Path(args.cofactors).read_text().split("\n")]
    lines = [ln for ln in lines if ln != ""]
    if len(lines) != len(gens):
        print(f"cofactor count {len(lines)} != generator count {len(gens)}",
              file=sys.stderr)
        return 2

    R, *gs = ring(",".join(variables), S.QQ)
    by = dict(zip(variables, gs))

    def build(text, what):
        expr = S.sympify(text.replace("^", "**"),
                         locals={v: S.Symbol(v) for v in variables})
        extra = {str(s) for s in expr.free_symbols} - set(variables)
        if extra:
            raise SystemExit(f"{what}: undeclared symbols {sorted(extra)}")
        out = R.zero
        poly = S.Poly(S.expand(expr), *[S.Symbol(v) for v in variables])
        for mon, coeff in poly.terms():
            term = R(S.Rational(coeff))
            for name, e in zip(variables, mon):
                if e:
                    term = term * by[name] ** e
            out = out + term
        return out

    t0 = time.time()
    total = R.zero
    nonzero = 0
    for i, (gtext, ctext) in enumerate(zip(gens, lines), 1):
        if ctext == "0":
            continue
        nonzero += 1
        total = total + build(ctext, f"cofactor {i}") * build(gtext, f"generator {i}")
        if i % 10 == 0:
            print(f"  {i}/{len(gens)} terms accumulated, "
                  f"{len(total)} monomials, {time.time() - t0:.1f}s", flush=True)
    target = build(args.expect, "expected value")
    ok = total == target
    print(f"generators {len(gens)}, nonzero cofactors {nonzero}, "
          f"expansion {len(total)} monomials, {time.time() - t0:.1f}s")
    if ok:
        print("CERTIFICATE VERIFIED: sum c_i f_i == " + args.expect)
        return 0
    diff = total - target
    print(f"CERTIFICATE FAILED: difference has {len(diff)} monomials")
    for mon, co in list(diff.terms())[:5]:
        print("  ", mon, co)
    return 1


if __name__ == "__main__":
    sys.exit(main())
