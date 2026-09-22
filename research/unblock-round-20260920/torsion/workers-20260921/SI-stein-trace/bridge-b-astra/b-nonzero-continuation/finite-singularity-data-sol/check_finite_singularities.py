#!/usr/bin/env python3
"""Exact finite-singularity oracle for the reviewed nine-sheet target.

This script works over QQ throughout.  It determines the off-diagonal
normalization-pair scheme, its fixed-point-free involution, and the tangent
determinant.  It does not construct based connector words in the curve
complement and does not assert a Keller source.
"""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path
import platform

import sympy as sp


s, t, u, r, w = sp.symbols("s t u r w")


def p(z):
    return z**12 + z**7


def q(z):
    return z**16 + sp.Rational(4, 3) * z**11 + sp.Rational(2, 9) * z**6 - sp.Rational(4, 81) * z


H = (
    1853020188851841 * u**18
    + 15373204529733792 * u**17
    + 55626191787151836 * u**16
    + 114197558780727540 * u**15
    + 144309568339139580 * u**14
    + 112810892518725048 * u**13
    + 50415207996676896 * u**12
    + 8930963815653168 * u**11
    - 1546424180154720 * u**10
    - 602087280287040 * u**9
    + 74603330451648 * u**8
    + 20889763785216 * u**7
    - 1215073265472 * u**6
    - 436919909760 * u**5
    + 40776410880 * u**4
    + 7245282816 * u**3
    - 750117888 * u**2
    - 74594304 * u
    + 12800000
)

F = (
    5 * r**18
    - r**17
    - 4 * r**16
    + 25 * r**14
    - 5 * r**13
    - 2 * r**12
    + 27 * r**11
    + 30 * r**10
    - 15 * r**9
    + 30 * r**8
    + 27 * r**7
    - 2 * r**6
    - 5 * r**5
    + 25 * r**4
    - 4 * r**2
    - r
    + 5
)

G = 5 * w**9 - w**8 - 49 * w**7 + 8 * w**6 + 188 * w**5 - 25 * w**4 - 333 * w**3 + 63 * w**2 + 234 * w - 81

# The lexicographic partner relation is C*s=t*B(t^5).
C = sp.Integer(98054941310080000)
B = (
    5365798812357176940947973 * u**17
    + 41902688861930572134533928 * u**16
    + 142007645095385005911027780 * u**15
    + 271329655905749822588320140 * u**14
    + 316390383387712998224124300 * u**13
    + 225221326520776128485490744 * u**12
    + 89114582412576578952468144 * u**11
    + 12013385937112483185342960 * u**10
    - 3530196681472234416690720 * u**9
    - 1101339014644718850556800 * u**8
    + 36624160356029856759744 * u**7
    + 19919408620508805602304 * u**6
    + 374728923207768991680 * u**5
    - 439816839008452191360 * u**4
    - 11328495678985305600 * u**3
    + 3749494553304910848 * u**2
    - 365310278706918912 * u
    - 94790616209664000
)


def rem_h(expr):
    return sp.rem(sp.Poly(expr, u, domain=sp.QQ), sp.Poly(H, u, domain=sp.QQ)).as_expr()


def compose_mod_h(poly, arg):
    value = sp.Rational(0)
    for coefficient in sp.Poly(poly, u, domain=sp.QQ).all_coeffs():
        value = rem_h(value * arg + coefficient)
    return value


def main():
    # The divided differences remove the diagonal scheme.  On the diagonal
    # they specialize to p' and q', whose gcd is one.
    P = sp.cancel((p(s) - p(t)) / (s - t))
    Q = sp.cancel((q(s) - q(t)) / (s - t))
    assert sp.denom(P) == sp.denom(Q) == 1
    assert sp.gcd(sp.Poly(sp.diff(p(t), t), t), sp.Poly(sp.diff(q(t), t), t)) == 1
    assert sp.rem(sp.diff(q(t), t), 12 * t**5 + 7, domain=sp.QQ) == sp.Rational(80, 81)

    # Exact projection resultant.  It has degree 90 and is squarefree.
    resultant = sp.factor(sp.resultant(P, Q, s))
    Ht = sp.expand(H.subs(u, t**5))
    assert sp.expand(resultant + Ht / 3**44) == 0
    assert sp.degree(Ht, t) == 90
    assert sp.gcd(sp.Poly(H, u), sp.Poly(sp.diff(H, u), u)) == 1
    assert sp.gcd(sp.Poly(Ht, t), sp.Poly(sp.diff(Ht, t), t)) == 1
    assert sp.factor(H) == H
    assert H.subs(u, 0) != 0 and H.subs(u, -1) != 0
    V = u**3 + sp.Rational(4, 3) * u**2 + sp.Rational(2, 9) * u - sp.Rational(4, 81)
    assert sp.gcd(sp.Poly(H, u), sp.Poly(V, u)) == 1

    # Ratio model.  Since t is nonzero, write s=r*t and u=t^5.  The p
    # equality gives u=(r^7-1)/(1-r^12).  The valid finite ratios are exactly
    # the roots of F; r=1,-1,+/-i are discarded diagonal/infinite artifacts.
    U = (r**7 - 1) / (1 - r**12)
    qeq = (r**16 - 1) * u**3 + sp.Rational(4, 3) * (r**11 - 1) * u**2 + sp.Rational(2, 9) * (r**6 - 1) * u - sp.Rational(4, 81) * (r - 1)
    qnum, qden = sp.cancel(qeq.subs(u, U)).as_numer_denom()
    assert sp.factor(qnum) == (r - 1) * (r + 1) ** 2 * (r**2 + 1) ** 2 * F
    assert sp.factor(qden) == 81 * (r**2 - r + 1) ** 3 * (r**2 + r + 1) ** 3 * (r**4 - r**2 + 1) ** 3
    assert sp.gcd(sp.Poly(F, r), sp.Poly(r**12 - 1, r)) == 1
    assert sp.gcd(sp.Poly(F, r), sp.Poly(sp.diff(F, r), r)) == 1
    assert sp.factor(F) == F
    assert sp.resultant(F, u * (1 - r**12) - (r**7 - 1), r) == 135 * H

    # Palindromicity packages the unordered ratio by w=r+r^{-1}.
    assert sp.expand(r**9 * G.subs(w, r + 1 / r)) == F
    assert sp.factor(G) == G
    assert sp.gcd(sp.Poly(G, w), sp.Poly(sp.diff(G, w), w)) == 1

    # Independently verify the explicit normalization-pair involution obtained
    # from the lexicographic basis.  It is global algebraic labeling, not a
    # choice of independent local whiskers.
    R = rem_h(B / C)
    uprime = rem_h(u * R**5)
    R_at_uprime = compose_mod_h(R, uprime)
    assert rem_h(R * R_at_uprime - 1) == 0
    assert rem_h(R**7 * (uprime + 1) - (u + 1)) == 0
    assert rem_h(R * V.subs(u, uprime) - V) == 0
    assert sp.gcd(sp.Poly(H, u), sp.Poly(B - C, u)) == 1

    # Direct tangent determinant in the ratio field.  Its numerator is
    # coprime to F, so every double point has two distinct tangent lines.
    W = lambda z: 16 * z**3 + sp.Rational(44, 3) * z**2 + sp.Rational(4, 3) * z - sp.Rational(4, 81)
    tangent = r**6 * (12 * r**5 * U + 7) * W(U) - W(r**5 * U) * (12 * U + 7)
    tangent_num = sp.cancel(tangent).as_numer_denom()[0]
    assert sp.gcd(sp.Poly(F, r), sp.Poly(tangent_num, r)) == 1

    # Meaningful mutations: retaining the raw diagonal, removing the linear
    # q term, changing the frozen resultant, or reversing the partner all fail.
    assert sp.resultant(p(s) - p(t), q(s) - q(t), s) == 0
    q_no_linear = t**16 + sp.Rational(4, 3) * t**11 + sp.Rational(2, 9) * t**6
    assert sp.gcd(sp.Poly(sp.diff(p(t), t), t), sp.Poly(sp.diff(q_no_linear, t), t)) != 1
    assert resultant != -(Ht + 1) / 3**44
    assert rem_h((-R) ** 7 * ((u * (-R) ** 5) + 1) - (u + 1)) != 0

    script_hash = sha256(Path(__file__).read_bytes()).hexdigest()
    print(f"Python {platform.python_version()}; SymPy {sp.__version__}")
    print(f"script_sha256={script_hash}")
    print("PASS: off-diagonal resultant = -H(t^5)/3^44, squarefree degree 90")
    print("PASS: fixed-point-free algebraic partner involution and ratio polynomial F18")
    print("PASS: nine unordered ratio classes (G9) and 45 two-branch image points")
    print("PASS: tangent determinant is nonzero at every pair; all 45 points are ordinary nodes")
    print("PASS: raw-diagonal, missing-linear-term, altered-resultant, and wrong-partner mutations rejected")
    print("NON-CLAIM: no fixed connector words, global complement factorization, Keller source, or JC2 conclusion")


if __name__ == "__main__":
    main()
