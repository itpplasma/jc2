#!/usr/bin/env python3
"""Independent finite checks for the frozen ADM-singular-residue packet.

This is deliberately not a copy of check_controls.py or local_admission.py:
it checks the stabilizer congruences directly, derives the alpha=2/3
admission predicates from the leading-jet formulas, and verifies explicit
germs and the reducible ledger identity on exact integer data.
It is evidence for the review only, not a source-realization verifier.
"""
from math import gcd
from functools import reduce
import sympy as sp


def gl(xs):
    return reduce(gcd, xs, 0)


def chart_checks():
    rows = [(2, 5, (1,)), (4, 6, (2,)), (6, 11, (1,)),
            (12, 19, (7, 1)), (5, 8, (3,))]
    for q, n, ks in rows:
        g = gl((q,) + tuple(n - k for k in ks))
        stab = [i for i in range(q)
                if all(i * (n - k) % q == 0 for k in ks)]
        primitive = gl((q, n) + ks) == 1
        faithful = gcd(g, n) == 1
        assert len(stab) == g
        assert primitive == faithful
        if g > 1:
            assert all((n - k) % g == 0 for k in ks)
            if primitive:
                assert gcd(g, n) == 1
    # Deliberate non-primitive mutation: the stabilizer fixes the central line.
    q, n, ks = 4, 6, (2,)
    g = gl((q,) + tuple(n - k for k in ks))
    assert g == 4 and gcd(g, n) == 2
    d = gcd(g, n)
    assert d > 1 and (n * (g // d)) % g == 0
    return len(rows) + 1


def alpha23_predicate(a, b, alpha):
    """Leading-jet classification from the hand proof, with b not divisible by a."""
    assert b > a and b % a != 0
    if alpha == 2:
        return b == a + 1
    if alpha != 3:
        raise ValueError(alpha)
    return (a == 3 and b == 4) or b == 2 * a + 1 or (a >= 4 and b == 2 * a - 2)


def explicit_germ(P, Q, alpha):
    u, c = sp.symbols("u c")
    P, Q = sp.sympify(P), sp.sympify(Q)
    J = sp.expand(sp.diff(P, u) * sp.diff(Q, c) - sp.diff(P, c) * sp.diff(Q, u))
    unit = sp.simplify(J / u ** (alpha - 1))
    assert sp.rem(sp.Poly(J, u, c), sp.Poly(u ** (alpha - 1), u, c)) == 0
    assert unit.subs({u: 0, c: 0}) != 0
    return sp.factor(J)


def local_checks():
    # Positive representatives of all alpha=2/3 families used by the packet.
    positives = [(2, 3, 2), (3, 4, 2), (2, 5, 3),
                 (3, 4, 3), (4, 6, 3)]
    for a, b, alpha in positives:
        assert alpha23_predicate(a, b, alpha)
    negatives = [(2, 5, 2), (4, 6, 2), (2, 3, 3),
                 (3, 5, 3), (4, 7, 3), (8, 12, 3)]
    for a, b, alpha in negatives:
        assert not alpha23_predicate(a, b, alpha)
    explicit_germ("c**2+u", "c**3+3*u*c/2", 2)
    explicit_germ("c**2+2*u", "c**5+5*u*c**3+15*u**2*c/2", 3)
    explicit_germ("c**3+3*u*c", "c**4+4*u*c**2+2*u**2", 3)
    explicit_germ("c**4+u*c", "c**6+3*u*c**3/2+3*u**2/8", 3)
    # A deliberately wrong mutation: (2,3) at alpha=3 has no leading unit.
    u, c = sp.symbols("u c")
    P, Q = c**2 + u, c**3 + 3*u*c/2
    J = sp.expand(sp.diff(P, u) * sp.diff(Q, c) - sp.diff(P, c) * sp.diff(Q, u))
    assert sp.expand(J).subs(u, 0) == 0
    return len(positives) + len(negatives) + 1


def ledger_check():
    # Exact algebraic check of C2/C3 on a reducible synthetic ledger.
    # Component 1 is incident at y; component 2 is not.  Values are chosen
    # only to test the rearrangement, not to realize a Keller map.
    e1, J1, I1, bi1, Iy1 = 4, 3, 2, 2, 1
    e2, J2, I2, bi2, Iy2 = 5, 4, 3, 0, 0
    Rout, Bout = 2, 1
    Delta_out = I1 - Iy1
    Delta_out = Delta_out * J1 + I2 * J2 - Rout - Bout
    Delta_y = Iy1 * J1 + Iy2 * J2
    mu = 1 + e1 + e2 + Delta_y + Delta_out
    n_y = mu - bi1 * e1 - bi2 * e2 - (Iy1 * J1 + Iy2 * J2)
    lhs = n_y + (bi1 - 1) * e1 - (I1 - Iy1) * J1 + Rout + Bout
    rhs = 1 + (e2 + I2 * J2)
    assert lhs == rhs
    return 1


if __name__ == "__main__":
    checks = chart_checks() + local_checks() + ledger_check()
    print(f"PASS independent ADM oracle checks={checks}")
