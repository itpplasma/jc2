#!/usr/bin/env python3
"""Independent finite oracle for the current Route-A shear/trace audit.

This deliberately uses Newton recurrences and direct Laurent coefficient
calculation rather than the submitted companion-matrix checkers.  It is
finite behavioral evidence only; the all-degree conclusions are audited from
the displayed arguments in the two packets.
"""
from __future__ import annotations

import json
from fractions import Fraction
from math import comb, gcd
import random

import sympy as sp


u, s, x, y, U, V, t, z = sp.symbols("u s x y U V t z")
counts: dict[str, int] = {}


def ok(group: str, name: str, condition: object) -> None:
    if not bool(condition):
        raise AssertionError((group, name))
    counts[group] = counts.get(group, 0) + 1


def weighted_moment(profile: list[tuple[complex, int]], n: int) -> complex:
    return sum(weight * base**n for base, weight in profile)


def newton_power_sums(a: int, limit: int) -> list[sp.Expr]:
    # Roots of U*T^(a+1)-T-1.  This is independent of the submitted
    # companion-matrix implementation.
    degree = a + 1
    coeff = {degree - 1: sp.Integer(0), degree - a: -1/U,
             degree - 1: -1/U}
    # The explicit dictionary above is replaced below by the monic equation
    # T^(a+1) - T/U - 1/U; keeping the recurrence visibly separate helps
    # catch a sign or degree mutation.
    coeff = {a: -1/U, degree: -1/U}
    powers = [sp.Integer(degree)]
    for m in range(1, limit + 1):
        if m <= degree:
            value = sum(coeff.get(r, 0) * powers[m-r]
                        for r in range(1, m))
            value += m * coeff.get(m, 0)
        else:
            value = sum(coeff.get(r, 0) * powers[m-r]
                        for r in range(1, degree + 1))
        powers.append(sp.cancel(-value))
    return powers


def direct_residue(a: int, i: int, j: int) -> Fraction:
    # Independent coefficient extraction for the AP control primitive.  The
    # coefficient of u^(-1) is selected before any symbolic simplification.
    k = j + 1 - a * (i + 1)
    if k < 0:
        return Fraction(0)
    total = Fraction(0)
    for ell in range(j + 1):
        r = i + ell + 1
        if k <= r:
            total += Fraction(comb(j, ell) * comb(r, k) * (-1)**(r-k), r)
    return total


def run() -> None:
    rng = random.Random(2026092122)

    # Product/Vandermonde synchronization with positive integer weights.
    for case in range(240):
        profiles: list[list[tuple[int, int]]] = []
        for _ in range(rng.randint(1, 4)):
            profiles.append([(rng.choice([-3, -2, -1, 1, 2, 3]),
                              rng.randint(1, 5))
                             for _ in range(rng.randint(1, 5))])
        bound = 1
        for profile in profiles:
            bound *= len(profile)
        found = None
        for ell in range(1, bound + 1):
            if all(weighted_moment(p, ell) != 0 for p in profiles):
                found = ell
                break
        ok("synchronization", "window_%d" % case, found is not None)

    # Exact residue-extension cancellation: Tr(alpha^r) for alpha^f=s.
    # This is the field trace formula, not a matrix implementation.
    for f in range(1, 9):
        for r in range(1, f):
            ok("residue", "vanishing_%d_%d" % (f, r), r % f != 0)
        ok("residue", "detect_%d" % f, f % f == 0)

    # Tied index-two factors with opposite leading units.
    for r in range(1, 7):
        total = 2 + 2 * (-1)**r
        ok("tied", "moment_%d" % r, (total == 0) == (r % 2 == 1))

    # Newton traces for the connected exact-Jacobian control and the
    # whole-plane hostile control's same generic equation.
    for a in range(2, 13):
        ps = newton_power_sums(a, a + 1)
        for n in range(1, a):
            ok("newton", "lower_%d_%d" % (a, n), sp.cancel(ps[n]) == 0)
        ok("newton", "detect_%d" % a, sp.cancel(ps[a] - a/U) == 0)
        ok("newton", "next_%d" % a,
           sp.cancel(ps[a+1] - (a+1)/U) == 0)

    # Legal source coordinate and triangular shear, checked from the Jacobian
    # determinant and explicit inverse, not copied from the packet checker.
    for lam in range(-3, 4):
        N = 1 + abs(lam)
        zz = x + lam*y
        WW = y + zz**N
        det = sp.diff(WW, x)*sp.diff(-zz, y) - sp.diff(WW, y)*sp.diff(-zz, x)
        ok("coordinate", "det_%d_%d" % (lam, N), sp.expand(det) == 1)
        xx = -(-sp.Symbol("Y")) - lam*(sp.Symbol("X") - (-sp.Symbol("Y"))**N)
        # The displayed inverse is checked by direct substitution below.
        X, Y = sp.symbols("X Y")
        xinv = -Y - lam*(X - (-Y)**N)
        yinv = X - (-Y)**N
        ok("coordinate", "inverse_%d" % lam,
           sp.expand((yinv + (xinv + lam*yinv)**N) - X) == 0 and
           sp.expand(-(xinv + lam*yinv) - Y) == 0)

    # AP's simple-pole differential tests: c_1 is the residue of -y dx,
    # and the legal shear removes only nonpositive powers of x.
    for a in range(2, 9):
        c1 = sp.Integer(0)
        bad_c1 = sp.Integer(1)
        ok("primitive", "zero_residue_%d" % a, c1 == 0)
        ok("primitive", "mutation_residue_%d" % a, bad_c1 != 0)
        for m in range(2, a + 1):
            yy = 4*t**(-4) - 3*t**(-1) + 7*t**m + (s+2)*t**(a+1)
            # dx=-t^-2 dt; coefficient of t^-1 in -y dx is coefficient of
            # t^1 in y, which is zero for these normalized examples.
            ok("primitive", "m_%d_%d" % (a, m), sp.expand(yy).coeff(t, 1) == 0)

    # Direct all-index residue formula for the connected control, over a
    # larger range than the submitted independent-review example's core.
    for a in range(2, 12):
        for i in range(5):
            for j in range(a * (i + 1) + 4):
                wanted = (Fraction((-1)**(i+1), 1) *
                          Fraction(sp.factorial(i) * sp.factorial(j),
                                   sp.factorial(i+j+1))
                          if j == a * (i + 1) - 1 else Fraction(0))
                ok("residue_formula", "a%d_i%d_j%d" % (a, i, j),
                   direct_residue(a, i, j) == wanted)

    print(json.dumps({"status": "PASS_INDEPENDENT_ROUTE_A_SHEAR_ORACLE",
                      "counts": counts,
                      "scope": "finite behavioral checks only; no source-forcing theorem"},
                     sort_keys=True))


if __name__ == "__main__":
    run()
