#!/usr/bin/env python3
"""Independent arithmetic spot-check for the frozen B=0 continuation.

This is deliberately a small rederivation rather than an import of
check_companion.py.  It solves the two transfer equations directly over Q,
then checks the Euler, fibre-class, and simultaneous-star identities on the
two named passports.  It is not a topology or source-realization oracle.
"""

from fractions import Fraction
from math import gcd, prod

Q = Fraction


def solve2(a, b, c, d, rhs_a, rhs_b):
    det = a * d - b * c
    assert det
    return ((rhs_a * d - b * rhs_b) / det,
            (a * rhs_b - rhs_a * c) / det)


def data(m, r, s, cones, nu, rho, f, delta, degree):
    L = r + s
    rs = r * s
    Delta = m * L - 1
    P = prod(cones)
    chi = Q(1 - len(cones)) + sum((Q(1, z) for z in cones), Q(0))
    if len(cones) < 2:
        a = P + nu * L
        F = -P
    else:
        assert gcd(*cones) == 1
        assert nu * L == 2 * P - sum(cones)
        a, F = 1, P
    assert rho * f == delta
    assert delta == nu * Delta // a and nu * Delta % a == 0
    assert degree >= delta and (degree - delta) % nu == 0
    assert Q(degree * L, nu * rs) == Q(delta, nu) + chi

    # B=0 transfer, with h_*=-lambda represented by -1 in H_1(N).
    H, M = solve2(Q(degree, nu), -Q(rs * f),
                  Q(m, nu), -Q(Delta, rho), Q(0), Q(-1))
    X = m * rs * delta - Delta * degree
    assert X
    assert H == -F
    assert Q(nu * rs * delta, X) == F
    assert Q(degree * delta, X) == Q(m * F - nu, a)

    # The rational longitude and edge-framing expressions agree directly.
    S = Q(degree * delta, X)
    assert S == Q(m * F - nu, a)
    return {"m": m, "delta": delta, "degree": degree, "f": f,
            "nu": nu, "rho": rho, "F": F, "genus":
            0 if len(cones) < 2 else (cones[0] - 1) * (cones[1] - 1) // 2,
            "H": H, "M": M, "S": S}


def star(rows):
    m = rows[0]["m"]
    assert all(row["m"] == m for row in rows)
    repeat = m // gcd(m, sum(row["delta"] for row in rows))
    block = rows * repeat
    t = len(block)
    Dstar = sum(row["delta"] for row in block)
    e = Q(Dstar, m) + t - 1
    n = sum((row["f"] * row["M"] for row in block), Q(0)) / m
    G = sum(row["genus"] for row in block)
    u = sum(row["genus"] == 0 for row in block)
    assert e.denominator == n.denominator == 1
    assert Dstar == m * (e - t + 1)
    assert n + e == 2 * G + 2 * u - 1
    assert n + e - (2 * (-G) - 1) == 4 * G + 2 * u > 0
    return int(e), int(n), G, u, t


def main():
    unknot = data(5, 2, 3, (), 1, 4, 1, 4, 6)
    torus = data(2, 5, 6, (3, 5), 2, 21, 2, 42, 112)
    assert star([unknot]) == (8, 1, 0, 5, 5)
    assert star([torus]) == (21, -14, 4, 0, 1)

    # Deliberate mutations of the two load-bearing transfer inputs fail.
    H_wrong, _ = solve2(Q(torus["degree"], torus["nu"]),
                         -Q(5 * 6 * torus["f"]),
                         Q(torus["m"], torus["nu"]),
                         Q(21, torus["rho"]),
                         Q(0), Q(-1))
    assert H_wrong != -torus["F"]
    H_omit, _ = solve2(Q(torus["delta"], torus["nu"]),
                        -Q(5 * 6 * torus["f"]),
                        Q(torus["m"], torus["nu"]),
                        -Q(21, 21), Q(0), Q(-1))
    assert H_omit != -torus["F"]
    print("PASS: independent exact transfer/Euler/star spot-check")
    print("CONTROLS: reversed Delta and omitted leaf sheets rejected")
    print("NON-CLAIM: no covering action, source cap, or topology")


if __name__ == "__main__":
    main()
