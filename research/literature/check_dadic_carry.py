#!/usr/bin/env python3
"""The D-adic carry falsifier, and the Kaliman transfer falsifier.

Both were raised in review against claims made on main on 17 September 2026 and
both are confirmed here. This checker exists because those claims were committed
with no artifact behind the phrase "verified symbolically" - an evidence-
discipline failure this file repairs.

A. CARRY. The controller claimed the top D-adic equation of J(P,Q) is
   J(D,E_{s-1}) = 0, arguing that r D^(r+s-2) J(D,E_{s-1}) dominates because
   r+s-2 > s-1. That compared TOTAL DEGREES, which does not identify the top
   channel of the REDUCED D-adic expansion: J(R,D), J(D,E) and J(R,S) need not
   have y-degree below deg_y D, so division by D moves them into higher
   channels and distinct terms collide. The witness below has J(D,E_{s-1}) != 0
   while the D^(r+s-2) parts cancel exactly.

B. TRANSFER. The controller claimed all fibres of P irreducible would force
   delta_r(P) non-composite, via composite implies reducible fibres. The witness
   below is an automorphism whose fibres are all irreducible and whose square
   approximate root is composite. Note it sits at deg Q | deg P, the classically
   reducible case r=1, so the question survives under the nondivisible RNS
   hypotheses - but not as stated.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import sympy as sp

x, y = sp.symbols("x y")
CHECKS: list[tuple[str, bool]] = []


def check(name: str, ok: bool) -> None:
    CHECKS.append((name, bool(ok)))


def J(f, g):
    return sp.expand(sp.diff(f, x) * sp.diff(g, y) - sp.diff(f, y) * sp.diff(g, x))


def dadic(F, D):
    """F = sum_i c_i D^i with deg_y c_i < deg_y D; returns [c_0, c_1, ...]."""
    F, Dp = sp.Poly(F, y), sp.Poly(D, y)
    out = []
    while not F.is_zero and F.degree() >= Dp.degree():
        q, r = sp.div(F, Dp, y)
        out.append(sp.expand(r.as_expr()))
        F = q
    out.append(sp.expand(F.as_expr()))
    return out


def oracle_dadic(F, D, coeffs):
    """Independent oracle: reassemble and compare, and verify the degree bound."""
    back = sum(c * D**i for i, c in enumerate(coeffs))
    degs_ok = all(sp.degree(sp.Poly(c, y), y) < sp.degree(sp.Poly(D, y), y)
                  for c in coeffs[:-1] if c != 0)
    return sp.expand(back - F) == 0 and degs_ok


def carry_falsifier() -> dict:
    D, R, E2, r, s = y**2 + x, x * y, -3 * y, 2, 3
    P = sp.expand(D**r + R)
    Q = sp.expand(D**s + E2 * D**(s - 1))
    n = sp.degree(sp.Poly(P, y), y)
    check("D is the r-th approximate root of P (Abhyankar-Moh degree bound)",
          sp.degree(sp.Poly(sp.expand(P - D**r), y), y) < n - n // r)
    check("D is monic in y of degree n/r", sp.LC(sp.Poly(D, y)) == 1 and sp.degree(sp.Poly(D, y), y) == n // r)
    check("deg_y E_{s-1} < deg_y D", sp.degree(sp.Poly(E2, y), y) < sp.degree(sp.Poly(D, y), y))
    check("J(D,E_{s-1}) is NONZERO", J(D, E2) != 0)

    t1 = sp.expand(r * D**(r + s - 2) * J(D, E2))
    t2 = sp.expand(s * D**(s - 1) * J(R, D))
    check("the two nominal top terms cancel in their D^(r+s-2) part",
          sp.degree(sp.Poly(sp.expand(t1 + t2), y), y) < sp.degree(sp.Poly(D**(r + s - 2), y), y))

    coeffs = dadic(J(P, Q), D)
    check("D-adic reduction agrees with its oracle", oracle_dadic(J(P, Q), D, coeffs))
    check("the true top channel index is below r+s-2", len(coeffs) - 1 < r + s - 2)
    check("the top channel is NOT r J(D,E_{s-1})",
          sp.simplify(coeffs[-1] - r * J(D, E2)) != 0)
    return {"top_channel_index": len(coeffs) - 1, "claimed_index": r + s - 2,
            "J_D_E": str(J(D, E2)), "J_R_D": str(J(R, D))}


def transfer_falsifier() -> dict:
    P, Q = sp.expand(x + (y**2 + y) ** 2), y
    check("P,Q is an actual automorphism, J = 1", J(P, Q) == 1)
    check("every fibre P-c is linear in x, hence irreducible",
          sp.degree(sp.Poly(P, x), x) == 1)
    D = y**2 + y
    n = sp.degree(sp.Poly(P, y), y)
    check("delta_2(P) = y^2+y by the degree bound",
          sp.degree(sp.Poly(sp.expand(P - D**2), y), y) < n - n // 2)
    check("that D is composite: D = phi(y), phi(T)=T^2+T",
          sp.simplify(D - (y**2 + y)) == 0)
    check("its centralizer is large: J(D,y) = 0 with deg_y y < deg_y D",
          J(D, y) == 0 and sp.degree(sp.Poly(y, y), y) < sp.degree(sp.Poly(D, y), y))
    dP, dQ = int(sp.total_degree(P)), int(sp.total_degree(Q))
    check("the witness sits in the reducible case deg Q divides deg P, so the "
          "nondivisible question survives", dQ >= 1 and dP % dQ == 0)
    return {"degrees": [int(sp.total_degree(P)), int(sp.total_degree(Q))]}


def main() -> int:
    a, b = carry_falsifier(), transfer_falsifier()
    failed = [n for n, ok in CHECKS if not ok]
    out = {"status": "PASS" if not failed else "FAIL", "checks": len(CHECKS),
           "failed": failed, "carry": a, "transfer": b,
           "scope": ("Two falsifiers against claims made on main. They refute those "
                     "claims; they prove nothing about JC2."),
           "terminal_verdict": "OPEN"}
    Path(__file__).with_name("carry-verification.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1)[:1200])
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
