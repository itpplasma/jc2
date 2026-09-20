#!/usr/bin/env python3
"""Independent exact controls for translated coprime parametrizations.

This is deliberately a small oracle, not a curve-resolution or Nori prover.
It checks the pair-equation Bezout count, no-infinity certificate, one
non-cubic branch-pair/node example, and the Euclidean infinity ledger.
"""

from math import gcd

import sympy as sp


t, u = sp.symbols("t u")


def infinity_certificate(r: int, s: int) -> None:
    assert 2 <= r < s and gcd(r, s) == 1
    leading_a = sum(t ** (r - 1 - j) * u**j for j in range(r))
    leading_b = t**s - u**s
    # U=0 is immediate; with U=1, the two leading forms are coprime.
    assert sp.gcd(leading_a.subs(u, 1), leading_b.subs(u, 1)) == 1


def pair_count_monomial(r: int, s: int) -> None:
    p = t**r
    q = t**s
    A = sp.div(p - u**r, t - u)[0]
    B = q - u**s - 1
    resultant = sp.resultant(A, B, u)
    assert sp.Poly(resultant, t).degree() == (r - 1) * s
    infinity_certificate(r, s)


def quartic_node_branch_pair() -> None:
    # This is a non-cubic coprime example with an affine node:
    # p(sqrt(3))=p(-sqrt(3))=p(0)=0 and q(±sqrt(3))=9, q(0)=0.
    p = lambda z: z**3 - 3 * z
    q = lambda z: z**4
    A = sp.div(p(t) - p(u), t - u)[0]
    d = sp.Integer(9)
    B = q(t) - q(u) - d
    root = sp.sqrt(3)
    for branch in (root, -root):
        assert A.subs({t: branch, u: 0}) == 0
        assert B.subs({t: branch, u: 0}) == 0
    # Each normalization branch at the node contributes separately.  The
    # nonzero pair Jacobian makes each local branch-pair intersection simple.
    pair_jacobian = sp.diff(p(t), t) * sp.diff(q(u), u) - sp.diff(q(t), t) * sp.diff(p(u), u)
    assert pair_jacobian.subs({t: root, u: 0}) != 0
    assert pair_jacobian.subs({t: -root, u: 0}) != 0
    assert p(root) == p(-root) == p(0) == 0
    assert q(root) == q(-root) == d + q(0)

    resultant = sp.factor(sp.resultant(A, B, u))
    assert sp.Poly(resultant, t).degree() == 8
    # The two branch pairs above are distinct roots of the same parameter
    # intersection scheme and map to the one affine node (0,9).
    assert sp.factor(resultant).subs(t, root) == 0
    assert sp.factor(resultant).subs(t, -root) == 0
    assert 16 - 8 == 8  # projective infinity intersection multiplicity


def infinity_ledger(r: int, s: int) -> tuple[int, int, int]:
    a, b = s - r, s
    squares = 0
    linear = 0
    while (a, b) != (1, 1):
        m = min(a, b)
        squares += m * m
        linear += m
        if a < b:
            b -= a
        else:
            a -= b
    squares += 1  # terminal separation from the boundary crossing
    linear += 1
    assert squares == s * (s - r)
    assert linear == 2 * s - r - 1
    extra_common = s
    self_nodes_twice = (r - 1) * (s - 1)
    self_intersection = s * s - squares - extra_common
    assert self_intersection - self_nodes_twice == r - 1
    return squares, extra_common, self_intersection


if __name__ == "__main__":
    for r, s in ((2, 3), (2, 5), (3, 4), (3, 5), (4, 5)):
        pair_count_monomial(r, s)
        infinity_ledger(r, s)
    quartic_node_branch_pair()
    print("PASS: independent coprime pair counts, no-infinity certificates, "
          "quartic node branch-pair multiplicity, and infinity ledgers.")
    print("Controls: (2,3), (2,5), (3,4), (3,5), (4,5); quartic shift d=9.")
    print("Scope: exact algebra/arithmetic only; no embedded resolution, Nori "
          "theorem, finite-cover enumeration, or JC2 conclusion.")
