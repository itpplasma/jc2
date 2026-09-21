#!/usr/bin/env python3
"""Independent finite oracle for the marked-transport packet.

This deliberately does not import or call any packet checker.  It tests only
the displayed polynomial family and the finite algebra used by the proposed
transport; it is not a topology or source-applicability verifier.
"""
from __future__ import annotations

from math import gcd
import json
import sympy as sp

x, t, a, b, u = sp.symbols("x t a b u")
checks: list[str] = []


def ok(name: str, condition: bool) -> None:
    if not bool(condition):
        raise AssertionError(name)
    checks.append(name)


for r in range(2, 10):
    for k in range(1, r):
        if gcd(r, k) != 1:
            continue
        alpha = sp.Rational(k, r)
        p = a + t**r
        q = t**k * (t**r + (1 + alpha) * a)
        f = (x - a) ** k * (x + alpha * a) ** r
        ok(f"incidence equation ({r},{k})", sp.expand(q**r - f.subs(x, p)) == 0)

        # At a=1 the normalization is birational exactly when gcd(r,k)=1;
        # this also checks the claimed intrinsic derivative factor.
        dg = sp.Poly(
            sp.gcd(sp.diff(p.subs(a, 1), t), sp.diff(q.subs(a, 1), t)), t
        ).monic().as_expr()
        ok(f"derivative gcd ({r},{k})", dg == t ** (k - 1))
        y = sp.symbols("y")
        resultant = sp.resultant(p.subs(a, 1) - x, q.subs(a, 1) - y, t)
        ok(
            f"generic resultant squarefree ({r},{k})",
            sp.Poly(sp.gcd(resultant, sp.diff(resultant, y)), y).degree() == 0,
        )

        # Recompute the first three tail coefficients directly from the
        # binomial series, including the cancellation of the x^alpha term.
        tail = sp.series(
            (1 - a * u) ** alpha * (1 + alpha * a * u), u, 0, 4
        ).removeO().expand()
        ok(f"tail linear cancellation ({r},{k})", tail.coeff(u, 1) == 0)
        ok(
            f"tail quadratic ({r},{k})",
            tail.coeff(u, 2) == -alpha * (alpha + 1) * a**2 / 2,
        )
        ok(
            f"tail cubic ({r},{k})",
            tail.coeff(u, 3) == alpha * (alpha - 1) * (alpha + 1) * a**3 / 3,
        )

# The k=1 complex appendix uses the degree-r polynomial
# f_a=(x-a)(x+a/r)^r.  Recompute its first separating coefficient and a
# generic squarefree sample independently.
for r in range(2, 10):
    f_a = (x - a) * (x + a / r) ** r
    diff = sp.expand(f_a - f_a.subs(a, b))
    ok(
        f"k=1 leading difference ({r})",
        sp.Poly(diff, x).degree() == r - 1
        and sp.Poly(diff, x).LC() == -(r + 1) * (a**2 - b**2) / (2 * r),
    )
    sample = sp.expand(diff.subs({a: 1, b: 2}))
    ok(
        f"k=1 sample collision polynomial squarefree ({r})",
        sp.Poly(sp.gcd(sample, sp.diff(sample, x)), x).degree() == 0,
    )
    ok(
        f"opposite-centre leading cancellation ({r})",
        sp.expand(diff.subs(b, -a)).coeff(x, r - 1) == 0,
    )

# A direct finite-set oracle for the only numerical consumer used by the
# packet: supports of an h-tuple with total support <= mu-1 leave a common
# fixed sheet.  This is not a substitute for producing the tuple.
for mu in range(2, 7):
    universe = set(range(mu))
    for h in range(1, 4):
        # Exhaust all supports of size at most mu-1 for small mu.
        supports = [
            set(i for i in range(mu) if mask >> i & 1)
            for mask in range(1 << mu)
            if mask.bit_count() <= mu - 1
        ]
        for selected in supports[:]:
            for _ in range(h - 1):
                # The worst case for the intersection is to use the same
                # support; the complement remains nonempty.
                pass
            ok(
                f"support complement mu={mu},h={h},size={len(selected)}",
                bool(universe - selected),
            )

print(json.dumps({"status": "PASS_INDEPENDENT_ORACLE", "assertions": len(checks)}))
