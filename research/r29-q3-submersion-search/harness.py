#!/usr/bin/env python3
"""Exact scoring harness for the q=3 submersion search. Not a JC2 proof.

Search space and normalization are taken unchanged from R27 note 13
(`../r24-common-prefix/check_q3_smallest_polar_budget.py`): the complete
normalized smallest `r=2, ell=0` source cell, 13 rational parameters.

A candidate is scored by the exact affine critical length
`L = dim_C C[x,y]/(P_x,P_y)`. The sharp squarefree sample has `L = 24`.
A critical-point-free source is exactly `L = 0`, which is what the
submersion condition `(P_x,P_y) = C[x,y]` of PLAN.md item R27-A asks for.
The model proposes parameters; this module certifies them.
"""
from __future__ import annotations

import sympy as s

x, y, t, Z, W = s.symbols("x y t Z W")
PARAMS = s.symbols("a0 a1 a2 a3 a4 a5 b0 b1 b2 c0 c1 c2 d0")
a0, a1, a2, a3, a4, a5, b0, b1, b2, c0, c1, c2, d0 = PARAMS
ss, u = s.symbols("ss u")

A = u**6 + a5*u**5 + a4*u**4 + a3*u**3 + a2*u**2 + a1*u + a0
B = b0 + b1*u + b2*u**2
C = c0 + c1*u + c2*u**2 - 2*a4*u**3 - 2*a5*u**4 - 2*u**5
D = d0 - b2*u
E = u**4 + a5*u**3 + a4*u**2 - (c2 + a3)*u - (c1 + a2)
PSI = A + ss*B + ss**2*C + ss**3*D + ss**4*E
P_SYM = s.expand(x**4 * PSI.subs({ss: 1/x, u: y}))


def source(vals: dict) -> s.Expr:
    """The literal native source P for one parameter assignment."""
    return s.expand(P_SYM.subs({p: s.Rational(vals[str(p)]) for p in PARAMS}))


def residual_scalar(vals: dict) -> s.Rational:
    """lam = b1 + d0. The q=3 residual class is nonzero iff lam != 0."""
    return s.Rational(vals["b1"]) + s.Rational(vals["d0"])


def face_discriminant(vals: dict) -> s.Rational:
    """Disc of the opposite degree-six face A0. The live stratum is Disc = 0."""
    Av = A.subs({p: s.Rational(vals[str(p)]) for p in PARAMS})
    return s.Rational(s.discriminant(s.Poly(Av, u)))


def critical_length(P: s.Expr, cap: int = 200) -> int | None:
    """dim_C C[x,y]/(P_x,P_y), or None if the critical scheme is positive-dimensional.

    The dimension is the number of monomials outside the leading-term ideal.
    It is finite iff some leading monomial is a pure power of each variable.
    grevlex is used for speed; the count is independent of the order, and
    `selftest.py` checks it against note 13's lex computation.
    """
    G = s.groebner([s.expand(s.diff(P, x)), s.expand(s.diff(P, y))], x, y, order="grevlex")
    if list(G.exprs) == [s.Integer(1)]:
        return 0
    lead = [g.LM(order=G.order).exponents for g in G.polys]
    xs = [m[0] for m in lead if m[1] == 0]
    ys = [m[1] for m in lead if m[0] == 0]
    if not xs or not ys:
        return None  # positive-dimensional: not a Keller candidate
    count = 0
    for i in range(min(xs)):
        for j in range(min(ys)):
            if not any(i >= mx and j >= my for mx, my in lead):
                count += 1
                if count > cap:
                    return cap + 1
    return count


def from_repeated_root(p, quartic, b, c, d0_val) -> dict:
    """Parameters on the live stratum, by construction.

    `A0 = (u - p)^2 * (u^4 + q3 u^3 + q2 u^2 + q1 u + q0)` is monic of degree
    six with a repeated root at `p`, so `Disc(A0) = 0` holds exactly and no
    candidate is wasted on the squarefree stratum. `b = (b0,b1,b2)`,
    `c = (c0,c1,c2)` and `d0` stay free; `lam = b1 + d0` must be nonzero.
    """
    q3, q2, q1, q0 = (s.Rational(v) for v in quartic)
    pr = s.Rational(p)
    poly = s.Poly(s.expand((u - pr)**2 * (u**4 + q3*u**3 + q2*u**2 + q1*u + q0)), u)
    coeffs = poly.all_coeffs()  # degree 6, monic
    assert len(coeffs) == 7 and coeffs[0] == 1
    a = list(reversed(coeffs[1:]))  # a0..a5
    vals = {f"a{i}": str(a[i]) for i in range(6)}
    vals.update({f"b{i}": str(s.Rational(b[i])) for i in range(3)})
    vals.update({f"c{i}": str(s.Rational(c[i])) for i in range(3)})
    vals["d0"] = str(s.Rational(d0_val))
    return vals


def score(vals: dict, cap: int = 200) -> dict:
    """Certify one candidate. `L = 0` is a critical-point-free source."""
    lam = residual_scalar(vals)
    if lam == 0:
        return {"ok": False, "why": "lam = 0: zero q=3 residual class"}
    disc = face_discriminant(vals)
    if disc != 0:
        return {"ok": False, "why": "Disc(A0) != 0: squarefree stratum, already decided"}
    L = critical_length(source(vals), cap=cap)
    if L is None:
        return {"ok": False, "why": "positive-dimensional critical scheme"}
    return {"ok": True, "lam": str(lam), "L": L, "absorbed": 24 - L}
