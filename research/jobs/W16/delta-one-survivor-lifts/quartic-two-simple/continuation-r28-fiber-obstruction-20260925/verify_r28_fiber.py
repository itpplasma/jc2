#!/usr/bin/env python3
"""Exact pointwise R21--R28 obstruction for the normalized quartic prefix."""
from __future__ import annotations

import shutil
import subprocess

import sympy as sp


z = sp.symbols("z")
unknowns = sp.symbols("f3:9")
x = sp.Integer(2)

# Values are A_i/A_0 at x=2; coefficients past f_8 vanish because p=8.
f_coeffs = [sp.Integer(1), sp.Integer(8) / x**2,
            sp.binomial(8, 2) / x**4, *unknowns]
f = sp.Poly(sum(f_coeffs[i] * z**i for i in range(9)) ** 5, z)

# Values are B_i/B_0 at x=2. The degree bound q=20 sets later entries to zero.
g_coeffs = [sp.Integer(1), sp.Integer(20) / x**2,
            sp.binomial(20, 2) / x**4] + [sp.Integer(0)] * 18
for m in range(3, 21):
    earlier = sum(g_coeffs[i] * g_coeffs[m - i] for i in range(1, m))
    g_coeffs[m] = sp.expand((f.nth(m) - earlier) / 2)

def r_coefficient(m: int) -> sp.Expr:
    """Return [z^m](g^2-f^5), with g truncated at degree 20."""
    g2 = sum(
        g_coeffs[i] * g_coeffs[m - i]
        for i in range(21)
        if 0 <= m - i <= 20
    )
    return sp.expand(g2 - f.nth(m))


c = sp.Rational(1, 2**52 * 3**13)
targets = [c, c * sp.Rational(57, 16), c * sp.Rational(3679, 192)]
equations = [r_coefficient(m) for m in range(21, 26)]
equations += [r_coefficient(26 + j) - targets[j] for j in range(3)]

def singular_poly(expr: sp.Expr) -> str:
    poly = sp.Poly(expr, *unknowns)
    terms = []
    for monomial, coefficient in poly.terms():
        q = sp.Rational(coefficient)
        factors = [str(q.p) if q.q == 1 else f"({q.p}/{q.q})"]
        factors += [f"{v}^{power}" for v, power in zip(unknowns, monomial) if power]
        terms.append("*".join(factors))
    return "(" + "+".join(terms or ["0"]) + ")"


def main() -> None:
    singular = shutil.which("Singular")
    if singular is None:
        raise SystemExit("Singular 4.x is required for the exact ideal check")
    lines = ["ring r=0,(f3,f4,f5,f6,f7,f8),dp;"]
    lines += [
        f"poly e{m}={singular_poly(equations[m - 21])};"
        for m in range(21, 29)
    ]
    lines += [
        "ideal I=e21,e22,e23,e24,e25,e26,e27,e28;",
        "I=std(I);",
        'print("GB_SIZE "+string(size(I)));',
        'print("ONE_REMAINDER "+string(reduce(1,I)));',
        "quit;",
    ]
    run = subprocess.run(
        [singular, "-q"], input="\n".join(lines) + "\n", text=True,
        capture_output=True, check=True, timeout=110,
    )
    if "ONE_REMAINDER 0" not in run.stdout:
        raise SystemExit("R21--R28 ideal was not certified unit:\n" + run.stdout + run.stderr)
    print("PASS: exact R21--R28 fiber ideal is unit at x=2; no extension exists.")
    print(run.stdout.strip())


if __name__ == "__main__":
    main()
