#!/usr/bin/env python3
"""Exact arithmetic oracle for the B=0 companion continuation.

Coefficient field: Q; all peripheral input vectors are integral in (m0,ell0).
This checks necessary edge/passport equations, not an actual covering action.
No finite range is used as a universal-exclusion argument.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import gcd, prod
import platform


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def det2(v, w):
    return v[0] * w[1] - v[1] * w[0]


def solve2(a, b, c, d, rhs1, rhs2):
    determinant = a * d - b * c
    assert determinant != 0
    return ((rhs1 * d - b * rhs2) / determinant,
            (a * rhs2 - rhs1 * c) / determinant)


@dataclass(frozen=True)
class Row:
    m: int
    r: int
    s: int
    cones: tuple
    nu: int
    cap_order: int
    delta: int
    degree: int
    fibre_class: int
    rho: int
    twist: int
    f: int

    @property
    def chi(self):
        return Q(1 - len(self.cones)) + sum((Q(1, c) for c in self.cones), Q(0))

    @property
    def Delta(self):
        return self.m * (self.r + self.s) - 1

    @property
    def target_a(self):
        return self.m * (self.r * self.s - self.r - self.s) + 1

    @property
    def genus(self):
        return 0 if len(self.cones) < 2 else (self.cones[0] - 1) * (self.cones[1] - 1) // 2

    def coords(self, vector):
        # HNF lattice columns (rho,0), (twist,f).
        y = Q(vector[1], self.f)
        x = (Q(vector[0]) - self.twist * y) / self.rho
        assert x.denominator == y.denominator == 1
        return (int(x), int(y))


def make_row(m, r, s, cones, nu):
    L, rs, Delta = r + s, r * s, m * (r + s) - 1
    P = prod(cones)
    if len(cones) < 2:
        a, F = P + nu * L, -P
    else:
        if gcd(*cones) != 1 or nu * L != 2 * P - sum(cones):
            return None
        a, F = 1, P
    if Delta % a:
        return None
    chi = Q(1 - len(cones)) + sum((Q(1, c) for c in cones), Q(0))
    delta = nu * Delta // a
    D = Q(nu * rs, L) * (Q(Delta, a) + chi)
    if D.denominator != 1 or D < delta or (D - delta) % nu:
        return None
    D = int(D)
    h_C = (m * (rs - L) + 1, m)
    H = (nu * rs, nu)
    for f in divisors(gcd(m, nu)):
        if delta % f:
            continue
        rho = delta // f
        for twist in range(rho):
            def lattice_coords(v):
                if v[1] % f:
                    return None
                y = v[1] // f
                if (v[0] - twist * y) % rho:
                    return None
                return ((v[0] - twist * y) // rho, y)
            z_mu, z_H = lattice_coords(h_C), lattice_coords(H)
            if z_mu is None or z_H is None:
                continue
            if gcd(*z_mu) != 1 or gcd(*z_H) != 1:
                continue
            return Row(m, r, s, cones, nu, a, delta, D, F, rho, twist, f)
    return None


def transfer_oracle(row, wrong_delta_sign=False, omit_leaf_sheets=False):
    """Solve the two original homology equations, with h_*=-lambda=-1.

    The unknowns are the actual H and M0 classes in the normalized H1(N;Q).
    This does not substitute the closed formula for F, n, or S_edge.
    """
    D = row.delta if omit_leaf_sheets else row.degree
    signed_Delta = -row.Delta if wrong_delta_sign else row.Delta
    return solve2(Q(D, row.nu), Q(-row.r * row.s * row.f),
                  Q(row.m, row.nu), Q(-signed_Delta, row.rho),
                  Q(0), Q(-1))


def check_row(row):
    m, r, s, nu = row.m, row.r, row.s, row.nu
    h_C = (row.target_a, m)
    H_target = (nu * r * s, nu)
    z_mu, z_H = row.coords(h_C), row.coords(H_target)
    assert gcd(*z_mu) == gcd(*z_H) == 1
    assert det2(z_mu, z_H) == -row.cap_order
    assert det2(h_C, H_target) == -nu * row.Delta
    assert row.rho * row.f == row.delta
    assert row.degree >= row.delta
    assert (row.degree - row.delta) % nu == 0
    assert row.chi == Q(row.degree, nu) * (Q(r + s, r * s) - 1) + Q(row.degree - row.delta, nu)
    H, M = transfer_oracle(row)
    assert H == -row.fibre_class
    assert Q(row.degree, nu) * H == r * s * row.f * M
    assert Q(m, nu) * H - Q(row.Delta, row.rho) * M == -1
    # Directly push the proposed rational longitude into the solved H1.
    longitude = (r * s * (row.degree - row.delta), row.degree)
    x, y = longitude
    image = Q(x - r * s * y, row.rho) * M + Q(y, nu) * H
    assert image == 0
    # Independent closed formula is checked only after solving the system.
    X = m * r * s * row.delta - row.Delta * row.degree
    assert X != 0
    assert Q(nu * r * s * row.delta, X) == row.fibre_class
    assert Q(row.degree * row.delta, X) == Q(m * row.fibre_class - nu, row.cap_order)


def check_star(block):
    """Repeat a block only to make its source e integral, never to realize it."""
    m, r, s = block[0].m, block[0].r, block[0].s
    assert all((row.m, row.r, row.s) == (m, r, s) for row in block)
    repeat = m // gcd(m, sum(row.delta for row in block))
    rows = list(block) * repeat
    t = len(rows)
    Dstar = sum(row.delta for row in rows)
    e = Q(Dstar, m) + t - 1
    assert e.denominator == 1
    if e < 2 or Dstar < e:
        return None
    n = sum((row.f * transfer_oracle(row)[1] for row in rows), Q(0)) / m
    assert n.denominator == 1
    G = sum(row.genus for row in rows)
    u = sum(len(row.cones) < 2 for row in rows)
    assert n + e == 2 * G + 2 * u - 1
    assert n + e - (-2 * G - 1) == 4 * G + 2 * u > 0
    assert Dstar == m * (e - t + 1)
    return (int(e), int(n), G, u, t)


def seifert_homology_oracle():
    """Maximal-minor gcd, independent of the edge-transfer formulas."""
    rows = 0
    for A in range(2, 13):
        for b in range(1, A):
            if gcd(A, b) != 1:
                continue
            assert gcd(A, b) == 1
            assert A * (-b) + b * A == 0
            rows += 1
        for C in range(2, 14):
            for b in range(1, A):
                if gcd(A, b) != 1:
                    continue
                for d in range(1, C):
                    if gcd(C, d) != 1:
                        continue
                    # Presentation [A,0,b; 0,C,d]; torsion order is gcd of minors.
                    minors = (A * C, A * d, -b * C)
                    torsion = gcd(gcd(*minors[:2]), minors[2])
                    assert torsion == gcd(A, C)
                    if torsion == 1:
                        kernel = (-b * C, -d * A, A * C)
                        assert gcd(gcd(*kernel[:2]), kernel[2]) == 1
                        assert A * kernel[0] + b * kernel[2] == 0
                        assert C * kernel[1] + d * kernel[2] == 0
                        assert kernel[2] == A * C
                    rows += 1
    return rows


def main():
    scalar_unknot = make_row(5, 2, 3, (), 1)
    scalar_torus = make_row(2, 5, 6, (3, 5), 2)
    assert scalar_unknot is not None and scalar_torus is not None
    assert check_star((scalar_unknot,)) == (8, 1, 0, 5, 5)
    assert check_star((scalar_torus,)) == (21, -14, 4, 0, 1)
    for row in (scalar_unknot, scalar_torus):
        check_row(row)

    # Named negative/mutated controls. These are algebraic rejections only.
    mutations = 0
    for row in (scalar_unknot, scalar_torus):
        H_wrong, _ = transfer_oracle(row, wrong_delta_sign=True)
        assert H_wrong != -row.fibre_class
        mutations += 1
    H_wrong, _ = transfer_oracle(scalar_torus, omit_leaf_sheets=True)
    assert H_wrong != -scalar_torus.fibre_class
    mutations += 1
    H, M = transfer_oracle(scalar_torus)
    D, rs = scalar_torus.degree, scalar_torus.r * scalar_torus.s
    wrong_longitude_image = Q(-rs * D, scalar_torus.rho) * M + Q(D, scalar_torus.nu) * H
    assert wrong_longitude_image != 0
    mutations += 1
    assert -transfer_oracle(scalar_unknot)[0] != 1  # Wrong positive F for a no-cone piece.
    mutations += 1
    z_mu = scalar_torus.coords((scalar_torus.target_a, scalar_torus.m))
    z_H = scalar_torus.coords((scalar_torus.nu * rs, scalar_torus.nu))
    assert det2(z_mu, z_H) != scalar_torus.cap_order  # Wrong longitudinal sign.
    mutations += 1
    assert gcd(2 * 2, 2, 2) != 1  # Two order-two cones do not give H1=Z.
    mutations += 1

    row_count = star_count = target_count = 0
    shapes = {0: 0, 1: 0, 2: 0}
    for m in range(2, 10):
        for r in range(2, 9):
            for s in range(r + 1, 13):
                if gcd(r, s) != 1:
                    continue
                target_count += 1
                cone_orders = sorted(set(divisors(r) + divisors(s)) - {1})
                cone_lists = [()] + [(A,) for A in cone_orders]
                cone_lists += [pair for pair in combinations_with_replacement(cone_orders, 2)
                               if gcd(*pair) == 1]
                rows = []
                for cones in cone_lists:
                    for nu in range(1, 17):
                        row = make_row(m, r, s, cones, nu)
                        if row is None:
                            continue
                        check_row(row)
                        rows.append(row)
                        row_count += 1
                        shapes[len(cones)] += 1
                for block in [(row,) for row in rows] + list(combinations_with_replacement(rows, 2)):
                    if check_star(block) is not None:
                        star_count += 1
    homology_count = seifert_homology_oracle()
    print(f"Python {platform.python_version()}; standard library exact Fraction arithmetic")
    print("Range: 2<=m<=9, 2<=r<=8, r<s<=12, gcd(r,s)=1; 1<=nu<=16")
    print(f"Target parameter rows: {target_count}")
    print(f"Admissible local scalar rows with a primitive integral edge lattice: {row_count}")
    print(f"Cone-count distribution: {shapes}")
    print(f"One/two-row scalar-star blocks after integral repetition: {star_count}")
    print(f"Integral Seifert-presentation rows: {homology_count}")
    print(f"Named mutation/negative controls rejected: {mutations}")
    print("Named controls: (e,n,G,u,t)=(8,1,0,5,5), (21,-14,4,0,1)")
    print("PASS: exact peripheral, transfer, Euler, homology and framing arithmetic")
    print("NON-CLAIM: these scalar rows do not realize a global action, cap, or Keller source")


if __name__ == "__main__":
    main()
