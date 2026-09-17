#!/usr/bin/env python3
"""Exact R25 regressions for the raw terminal-origin negative control.

This checks finite symbolic identities only. It is not a JC2 certificate.
Requires SymPy; no network or floating-point arithmetic.
"""
from __future__ import annotations

import sympy as S

x, y, t, W = S.symbols("x y t W")
b, beta, c = S.symbols("b beta c", nonzero=True)
checks: list[tuple[str, bool]] = []


def check(name: str, expr) -> None:
    ok = bool(S.simplify(expr))
    checks.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name}")


z = x**2 * y
H = y**2 * (z - 1)
Z = H - c
P0 = Z**2 + x**3 / S.Integer(3)
Q0 = beta * Z**3 + b * Z + beta * x**3 * Z / S.Integer(2)

J0 = S.diff(P0, x) * S.diff(Q0, y) - S.diff(P0, y) * S.diff(Q0, x)
J0_expected = z * (3*z - 2) * (b + beta*x**3/S.Integer(2))
check("literal-family-Jacobian", S.expand(J0 - J0_expected) == 0)

zeta = 1 + t**4 * W
xt = t * zeta
yt = t**-2 / zeta
subs = {x: xt, y: yt}

P0t = S.simplify(P0.subs(subs))
Q0t = S.simplify(Q0.subs(subs))
check("terminal-P-leading-pair", S.expand(P0t.series(t, 0, 4).removeO() - ((W-c)**2 + t**3/S.Integer(3))) == 0)
check("terminal-Q-leading-pair", S.expand(Q0t.series(t, 0, 4).removeO() - (beta*(W-c)**3 + b*(W-c) + beta*(W-c)*t**3/S.Integer(2))) == 0)

A0 = (W-c)**2
B0 = beta*(W-c)**3 + b*(W-c)
u = W/(b*c)
v = S.Rational(1, 2)/c - S.Rational(3, 2)*beta*W/b + S.Rational(3, 2)*beta*W**2/(b*c)
Tuv = S.expand(u*S.diff(B0, W) - S.diff(A0, W)*v)
check("raw-T6-constant-preimage", S.simplify(Tuv - 1) == 0)

# Literal witnesses for the fresh row-six basis.
witnesses = [
    (x**2*(z-1), W),
    (y*(z-1)**2, W**2),
    (x**6, S.Integer(1)),
    (y**3*(z-1)**3, W**3),
]
for n, (poly, wanted) in enumerate(witnesses, start=1):
    coeff = S.expand(poly.subs(subs).series(t, 0, 7).removeO()).coeff(t, 6)
    check(f"native-row6-witness-{n}", S.expand(coeff-wanted) == 0)

DeltaP = -beta/(12*b*c) * x**2*(z-1)
DeltaQ = -beta/S.Integer(12) * (
    x**6/(2*c)
    - 3*beta*x**2*(z-1)/(2*b)
    + 3*beta*y*(z-1)**2/(2*b*c)
)
P = S.expand(P0 + DeltaP)
Q = S.expand(Q0 + DeltaQ)
J = S.diff(P, x) * S.diff(Q, y) - S.diff(P, y) * S.diff(Q, x)

det = S.simplify(S.diff(xt, t)*S.diff(yt, W) - S.diff(xt, W)*S.diff(yt, t))
check("terminal-coordinate-determinant", S.simplify(det - t**2/zeta) == 0)

Jtw = S.simplify(J.subs(subs) * det)
target = b*t**2/zeta
diff = S.series(S.simplify(Jtw-target), t, 0, 9).removeO().expand()
check("row6-boundary-cancelled-through-t5", all(S.simplify(diff.coeff(t, k)) == 0 for k in range(6)))
check("first-remaining-error-t6", S.simplify(diff.coeff(t, 6) - 4*b*W) == 0)

passed = sum(ok for _, ok in checks)
print(f"SUMMARY {passed}/{len(checks)} PASS")
raise SystemExit(0 if passed == len(checks) else 1)
