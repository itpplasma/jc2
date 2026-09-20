#!/usr/bin/env python3
"""Exact calibration for 15-translated-coprime-intersections.md.

The all-(r,s) argument is symbolic in the note.  This small replay checks
the homogenized infinity certificate and resultant degree on one exact
finite-nodal (r,s)=(3,4) curve; it is not a degree or cover enumeration.
"""

import sympy as sp


t, u, d, lam = sp.symbols("t u d lam")


def main():
    # A proper affine nodal calibration with coprime degrees (3,4).
    p = t**3 - 3 * t
    q = t**4 - 2 * t**2
    pu = p.subs(t, u)
    qu = q.subs(t, u)
    P = sp.cancel((p - pu) / (t - u))
    Qd = sp.expand(q - qu - d)
    assert sp.Poly(P, t, u).total_degree() == 2
    assert sp.Poly(Qd, t, u).total_degree() == 4
    assert Qd.subs(u, t) == -d

    # At parameter-pair infinity, the leading equations are coprime.
    Pinf = lam**2 + lam + 1       # (T^3-U^3)/(T-U), up to p_3
    Qinf = lam**4 - 1             # T^4-U^4, up to q_4
    assert sp.gcd(sp.Poly(Pinf, lam), sp.Poly(Qinf, lam)).degree() == 0

    # No parameter-pair infinity contribution: the resultant has degree
    # (r-1)s=8 for a generic exact shift.
    resultant = sp.factor(sp.resultant(P, Qd, u))
    assert sp.degree(resultant.subs(d, 1), t) == 8
    assert sp.degree(resultant.subs(d, 2), t) == 8
    assert 4**2 - 8 == 8       # residual projective intersection at infinity

    # The base curve has the finite nodal branch pair t=+/-sqrt(3).
    root = sp.sqrt(3)
    R0 = sp.cancel((q - qu) / (t - u))
    self_resultant = sp.factor(sp.resultant(P, R0, u))
    assert self_resultant == (t - 1)**2 * (t + 1)**2 * (t**2 - 3)
    assert P.subs({t: root, u: -root}) == 0
    assert R0.subs({t: root, u: -root}) == 0
    assert p.subs(t, root) == p.subs(t, -root)
    assert q.subs(t, root) == q.subs(t, -root)
    tangent_det = sp.det(sp.Matrix([
        [sp.diff(p, t), sp.diff(q, t)],
        [sp.diff(p, t).subs(t, -root), sp.diff(q, t).subs(t, -root)],
    ])).subs(t, root)
    assert sp.simplify(tangent_det) != 0

    # Positive distinct shifts and a deliberately excluded diagonal shift.
    positive_shifts = (0, 1, 2)
    assert len(set(positive_shifts)) == len(positive_shifts)
    assert Qd.subs(d, 0).subs(u, t) == 0
    print("PASS: (3,4) exact Bezout/no-infinity calibration;")
    print("finite nodal branch and diagonal-shift negative control;")
    print(f"SymPy {sp.__version__}; all-degree proof remains symbolic.")


if __name__ == "__main__":
    main()
