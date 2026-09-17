#!/usr/bin/env python3
"""Exact regressions for R12-02 critical-equality checkpoint.

Finite checks only.  The universal statements are proved in the accompanying
note; this script is an independent arithmetic/symbolic regression oracle.
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import sympy as sp


def run() -> dict:
    checks = 0

    # Degree/Mason identities and elementary target-shear legality.
    for m in range(2, 9):
        for n in range(m + 1, 12):
            if math.gcd(m, n) != 1:
                continue
            for E in range(1, 8):
                c = (m + n) * E - 1
                d = (m * n - m - n) * E + 1
                N = m * n * E
                assert d > 0
                checks += 1
                assert m * E + n * E + d == N + 1
                checks += 1
                assert max(m * (n * E), n * (m * E), d) == N
                checks += 1
                assert n % m != 0
                checks += 1
                assert m % n != 0
                checks += 1
                assert c > max(m * E, n * E)
                checks += 1

    # Exact leading-centre transport inequality.  The non-z U0 factors have
    # nonpositive t-exponents; 'loss' measures their total strict deficit.
    ell = 3
    for B in range(1, 6):
        for j in range(-4, 8):
            for a in range(0, 7):
                for q in range(0, a + 1):
                    for loss in range(0, 4):
                        k = B * j - ell * q - loss
                        wt = k + ell * q
                        assert wt <= B * j
                        checks += 1
                        if loss == 0:
                            assert wt == B * j
                            checks += 1

    # Exact (2,3,1) contact and first affine fractional coordinate.
    z, x = sp.symbols("z x")
    h = z**2 + 1
    k = z**3 + sp.Rational(3, 2) * z
    C = sp.expand(3 * sp.diff(h, z) * k - 2 * h * sp.diff(k, z))
    assert C == -3
    checks += 1

    defect = sp.expand(k**2 - h**3)
    assert sp.degree(defect, z) == 2
    checks += 1
    assert sp.LC(sp.Poly(defect, z)) == sp.Rational(-3, 4)
    checks += 1

    Hbar = 1 + x**2
    Kbar = 1 + sp.Rational(3, 2) * x**2
    a4 = sp.expand(sp.series(Hbar ** sp.Rational(3, 2), x, 0, 5).removeO()).coeff(x, 4)
    b4 = sp.expand(sp.series(Kbar ** sp.Rational(2, 3), x, 0, 5).removeO()).coeff(x, 4)
    assert a4 == sp.Rational(3, 8)
    checks += 1
    assert b4 == sp.Rational(-1, 4)
    checks += 1
    assert 2 * 4 * a4 == -C
    checks += 1
    assert 3 * 4 * b4 == C
    checks += 1

    # Symbolic first-escape common-power tangent cancellation.
    ms, ns, h0, k0, f0 = sp.symbols("m n h0 k0 f0", nonzero=True)
    g0 = ns * k0 * f0 / (ms * h0)
    Lam = k0**ms / h0**ns
    tangent = sp.simplify(ms * k0 ** (ms - 1) * g0 - Lam * ns * h0 ** (ns - 1) * f0)
    assert tangent == 0
    checks += 1

    return {
        "status": "PASS",
        "exact_assertions": checks,
        "contact_C": str(C),
        "contact_defect": str(defect),
        "fractional_Hbar_order4": str(a4),
        "fractional_Kbar_order4": str(b4),
        "scope": "finite regression only; universal H9 not inferred",
        "sympy": sp.__version__,
    }


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    args = ap.parse_args()
    result = run()
    print(f"PASS: {result['exact_assertions']} exact assertions; universal H9 not inferred")
    if args.json:
        Path(args.json).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
