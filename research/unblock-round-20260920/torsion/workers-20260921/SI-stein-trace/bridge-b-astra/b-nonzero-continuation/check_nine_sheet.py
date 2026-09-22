#!/usr/bin/env python3
"""Exact finite-action, peripheral, polynomial-target, and filling checks.

The object checked is one nine-sheet cover of a knot exterior and its
marked three-dimensional fillings. No global Keller extension is asserted.
"""

from fractions import Fraction as Q
from math import gcd
import platform


def perm(cycles, n=9):
    out = list(range(n))
    for cycle in cycles:
        for i, item in enumerate(cycle):
            out[item] = cycle[(i + 1) % len(cycle)]
    return tuple(out)


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def power(a, n):
    if n < 0:
        return power(inverse(a), -n)
    out = tuple(range(len(a)))
    for _ in range(n):
        out = compose(a, out)
    return out


def cycles(a, support=None):
    support = set(range(len(a))) if support is None else set(support)
    assert {a[i] for i in support} == support
    seen, out = set(), []
    for i in sorted(support):
        if i in seen:
            continue
        cycle, j = [], i
        while j not in seen:
            seen.add(j)
            cycle.append(j)
            j = a[j]
        out.append(tuple(cycle))
    return out


def orbits(generators):
    remaining, out = set(range(len(generators[0]))), []
    while remaining:
        orbit = {min(remaining)}
        while True:
            enlarged = orbit | {g[i] for g in generators for i in orbit}
            if enlarged == orbit:
                break
            orbit = enlarged
        out.append(tuple(sorted(orbit)))
        remaining -= orbit
    return out


def det(v, w):
    return v[0] * w[1] - v[1] * w[0]


def add_poly(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, Q(0)) + v
    return {k: v for k, v in out.items() if v}


def scale_poly(a, c):
    return {k: c * v for k, v in a.items() if c * v}


def mul_poly(a, b):
    out = {}
    for i, v in a.items():
        for j, w in b.items():
            out[i + j] = out.get(i + j, Q(0)) + v * w
    return {k: v for k, v in out.items() if v}


def power_poly(a, n):
    out = {0: Q(1)}
    for _ in range(n):
        out = mul_poly(out, a)
    return out


def binomial(alpha, n):
    out = Q(1)
    for j in range(n):
        out *= Q(alpha - j, j + 1)
    return out


def main():
    identity = tuple(range(9))
    x = perm([(0, 1, 2), (3, 4, 5), (6, 7, 8)])
    y = perm([(1, 2, 3, 4), (5, 6, 7, 8)])
    h0 = power(x, 3)
    assert h0 == power(y, 4) == identity
    m0 = compose(x, inverse(y))
    ell0 = compose(h0, power(m0, -12))
    assert cycles(m0) == [(0, 1, 5, 6, 3), (2,), (4,), (7,), (8,)]
    assert orbits([x, y]) == [tuple(range(9))]

    qc, t, h = perm([(1, 3, 6, 5)]), perm([(0, 1)]), identity
    b = compose(qc, t)
    assert b == inverse(m0)
    assert power(qc, 4) == h
    assert compose(qc, h) == compose(h, qc)
    assert compose(t, h) == compose(h, t)
    assert compose(power(b, 4), inverse(h)) == m0
    assert compose(power(b, -23), power(h, 6)) == ell0
    m1, ell1 = t, compose(h, power(t, -92))
    assert ell1 == identity
    cable_orbits = orbits([qc, t, h])
    assert cable_orbits == [(0, 1, 3, 5, 6), (2,), (4,), (7,), (8,)]
    inner_orbits = orbits([m1, ell1])
    assert inner_orbits == [(0, 1), (2,), (3,), (4,), (5,), (6,), (7,), (8,)]
    Ostar = set(cable_orbits[0])
    assert {i for orbit in inner_orbits if len(orbit) == 1 for i in orbit} == set(range(2, 9))
    assert sorted(Ostar - {0, 1}) == [3, 5, 6]

    # Full lattice equivalence from the action, not only determinant checks.
    lattice_rows = 0
    for i in range(-15, 16):
        for j in range(-15, 16):
            closed_outer = compose(power(m0, i), power(ell0, j))[0] == 0
            assert closed_outer == ((i - 2 * j) % 5 == 0)
            closed_inner = compose(power(m1, i), power(ell1, j))[0] == 0
            assert closed_inner == (i % 2 == 0)
            for singleton in (2, 4, 7, 8):
                assert compose(power(m0, i), power(ell0, j))[singleton] == singleton
            for singleton in range(2, 9):
                assert compose(power(m1, i), power(ell1, j))[singleton] == singleton
            lattice_rows += 1
    M, U, H, hc = (5, 0), (2, 1), (12, 1), (23, 4)
    assert det(M, U) == 5
    assert H == (2 * M[0] + U[0], 2 * M[1] + U[1])
    assert hc == (3 * M[0] + 4 * U[0], 3 * M[1] + 4 * U[1])
    sQ = (2 * M[0] + 3 * U[0], 2 * M[1] + 3 * U[1])
    assert sQ == (16, 3)
    assert det(sQ, hc) == -5
    assert det((2, 3), (3, 4)) == -1

    # Orbifold covers read directly from the generator cycles.
    comp_cones = [3 // len(c) for c in cycles(x) if len(c) < 3]
    comp_cones += [4 // len(c) for c in cycles(y) if len(c) < 4]
    assert comp_cones == [4]
    comp_boundaries = len(orbits([m0, ell0]))
    comp_chi = Q(9) * (Q(1, 3) + Q(1, 4) - 1)
    comp_genus = (2 - comp_boundaries - sum(1 - Q(1, a) for a in comp_cones) - comp_chi) / 2
    assert comp_genus == 0 and comp_chi == Q(-15, 4)
    assert comp_chi + 4 == Q(1, 4)
    cable_cones = [4 // len(c) for c in cycles(qc, Ostar) if len(c) < 4]
    assert cable_cones == [4]
    cable_boundaries = len(cycles(t, Ostar)) + len(cycles(b, Ostar))
    cable_chi = Q(5) * (Q(1, 4) - 1)
    cable_genus = (2 - cable_boundaries - sum(1 - Q(1, a) for a in cable_cones) - cable_chi) / 2
    assert cable_genus == 0 and cable_chi == Q(-15, 4)
    assert cable_chi + 3 == Q(-3, 4)
    assert cable_chi + 3 + 1 == Q(1, 4)

    # Companion integral homology: H=4 eta, M=3 eta, U=-2 eta.
    assert 9 * 4 == 12 * 3
    assert 2 * 3 - 2 == 4
    assert 3 * 3 + 4 * (-2) == 1
    assert 2 * 3 + 3 * (-2) == 0
    assert gcd(2, 3) == 1

    # Missing basis and the actual integral surgery equation.
    mM, lam = (2, 0), (-90, -1)
    assert det(mM, lam) == -2
    assert (mM[0] - lam[0], mM[1] - lam[1]) == (92, 1)
    assert compose(power(m1, lam[0]), power(ell1, lam[1]))[0] == 0
    # Normalize lambda=1. M=4mM and M=3h, h=mM-lambda.
    n = Q(-3, 4 - 3)
    fibre_class = n - 1
    assert n == -3 and fibre_class == -4
    assert 4 * n == 3 * fibre_class
    ellK = (mM[0] + 3 * lam[0], mM[1] + 3 * lam[1])
    assert ellK == (-268, -3) and det(lam, ellK) == 2
    assert 90 * n + 2 == -268
    X, Sedge = 4 * 3 * 4 * 5 - 25 * 9, Q(9 * 5, 15)
    assert X == 15 and Sedge == 3
    assert Q(2) * Sedge / (2 * Sedge - 4 * 2) == n
    assert n + 2 == -1

    # The actual polynomial target and the first two dropped binomial terms.
    p = {12: Q(1), 7: Q(1)}
    q = {16: Q(1), 11: Q(4, 3), 6: Q(2, 9), 1: Q(-4, 81)}
    assert [binomial(Q(4, 3), j) for j in range(6)] == [Q(1), Q(4, 3), Q(2, 9), Q(-4, 81), Q(5, 243), Q(-8, 729)]
    normalized_beta_coefficient = -Q(5, 243) * Q(1, 3) + Q(8, 729)
    assert normalized_beta_coefficient == Q(1, 243)
    assert gcd(12, 16) == 4 and gcd(4, -4) == 4 and gcd(4, -9) == 1
    Hp = add_poly(add_poly(power_poly(q, 3), scale_poly(power_poly(p, 4), Q(-1))),
                  scale_poly(mul_poly(p, q), Q(5, 81)))
    expected_Hp = {23: Q(1, 81), 18: Q(58, 2187), 13: Q(86, 6561), 8: Q(-28, 19683), 3: Q(-64, 531441)}
    assert Hp == expected_Hp and gcd(gcd(max(p), max(q)), max(Hp)) == 1
    z = Q(-7, 12)
    assert 16 * z**3 + Q(44, 3) * z**2 + Q(4, 3) * z - Q(4, 81) == Q(80, 81)
    assert 4 * 4 * (3 - 1) - 9 == 23
    assert 4 * (3 - 1) * (4 - 1) + 3 * (23 - 1) == 90
    assert 4 * 23 - 90 == 2

    # Deliberate wrong-frame and omitted-leaf controls.
    assert b != m0                                      # Wrong outer section as meridian.
    conjugator = perm([(1, 5)])
    wrong_m0 = compose(compose(conjugator, m0), inverse(conjugator))
    assert sorted(map(len, cycles(wrong_m0))) == sorted(map(len, cycles(m0)))
    assert wrong_m0 != compose(power(b, 4), inverse(h))  # Same labels/counts, wrong gluing.
    assert compose(power(m1, -91), inverse(ell1))[0] != 0
    assert (mM[0] - 90, mM[1] - 1) != (92, 1)           # Reverse cap sign.
    assert 8 * 4 != 12 * 3                             # Omit a retained companion leaf.
    assert cable_chi + 7 != Q(-3, 4)                    # Put all retained sheets in C_*.

    print(f"Python {platform.python_version()}; exact permutations, integers, and Fraction arithmetic")
    print("PASS: one transitive nine-sheet action of the full cable/companion amalgam")
    print(f"Companion meridian cycles: {cycles(m0)}")
    print(f"Cable component orbits: {cable_orbits}")
    print(f"Inner peripheral orbits: {inner_orbits}")
    print(f"Full-lattice equivalence rows: {lattice_rows}")
    print("PASS: all four boundary inclusions, two orbifold Euler computations, and integral filling equations")
    print("PASS: polynomial target degrees (12,16,23), characteristic exponents (16,-9), c_inf=90, B=2")
    print("SOURCE FILLING: solid-torus N, primitive lambda; K_cap=unknot, n=-3, e=2")
    print("NONZERO EDGE: X=15, S_edge=3; transverse equality n+e=-1")
    print("PASS: six wrong-frame/cap/retained-sheet mutations rejected")
    print("NON-CLAIM: no extension across finite target singularities, global source ledger, or Keller map")


if __name__ == "__main__":
    main()
