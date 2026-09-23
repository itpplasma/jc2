#!/usr/bin/env python3
"""Exact bounded checks for the central-fibre and finite-h cap arguments.

The topology, source entrance and all-index assertions require the proofs.
This script is not an independent mathematical review. Python 3 only.
"""
from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations, product
from math import prod

checks = 0


def require(condition: bool, label: str) -> None:
    global checks
    checks += 1
    if not condition:
        raise AssertionError(label)


def solve(matrix: list[list[F]], rhs: list[F]) -> list[F]:
    """Independent exact Gauss-Jordan elimination with pivoting."""
    n = len(rhs)
    aug = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if aug[i][j]), None)
        if pivot is None:
            raise ValueError("singular system")
        aug[j], aug[pivot] = aug[pivot], aug[j]
        divisor = aug[j][j]
        aug[j] = [x / divisor for x in aug[j]]
        for i in range(n):
            if i != j:
                factor = aug[i][j]
                aug[i] = [x - factor*y for x, y in zip(aug[i], aug[j])]
    return [row[-1] for row in aug]


def trace_from_relations(a: tuple[int, ...], inherited: tuple[int, ...]):
    """Solve a_i*m_i-h=lambda_i and sum m_i=B*h, not the Q formula."""
    n = len(a)
    pi = prod(a) * prod(inherited)
    b = sum((F(1, x) for x in a), F(0)) - F(1, pi)
    matrix = [[F(0) for _ in range(n+1)] for _ in range(n+1)]
    for i in range(n):
        matrix[i][i] = F(a[i])
        matrix[i][-1] = F(-1)
        matrix[-1][i] = F(1)
    matrix[-1][-1] = -b
    q = [[F(0) for _ in range(n)] for _ in range(n)]
    for j in range(n):
        rhs = [F(int(i == j)) for i in range(n)] + [F(0)]
        answer = solve(matrix, rhs)
        for i in range(n):
            q[i][j] = answer[i]
    return pi, q


def quadratic(q, v):
    return sum((v[i]*q[i][j]*v[j] for i in range(len(v))
                for j in range(len(v))), F(0))


def cap_tests() -> None:
    patterns = 0
    for n in range(3, 9):
        for exceptional in range(3):
            for positions in combinations(range(n), exceptional):
                for orders in product(range(2, 7), repeat=exceptional):
                    a = [1]*n
                    for i, order in zip(positions, orders):
                        a[i] = order
                    a = tuple(a)
                    for t in range(3-exceptional):
                        for inherited in product(range(2, 7), repeat=t):
                            pi = prod(a)*prod(inherited)
                            q = [[F(int(i == j), a[i])-F(pi, a[i]*a[j])
                                  for j in range(n)] for i in range(n)]
                            regular = [i for i, x in enumerate(a) if x == 1]
                            if len(regular) >= 2:
                                v = [0]*n
                                v[regular[0]], v[regular[1]] = 1, -1
                                require(quadratic(q, v) == 2, "regular annulus square")
                            else:
                                require(n == 3 and exceptional == 2 and t == 0,
                                        "only remaining cone-slot pattern")
                                large = max(positions, key=lambda i: a[i])
                                require(-1 < q[large][large] < 0,
                                        "exceptional framing is not integral")
                            # Independent full linear-system reconstruction in a
                            # deterministic sample, including asymmetric orders.
                            if patterns % 79 == 0:
                                pi2, oracle = trace_from_relations(a, inherited)
                                require(pi == pi2 and q == oracle, "transfer-system oracle")
                            # Equation (12) is strictly negative for every pattern.
                            numerator = F(2-n-t) + sum((F(1,x) for x in inherited), F(0)) \
                                        - sum((F(1,x) for x in a), F(0))
                            require(numerator < 0, "Euler sign")
                            patterns += 1
    # Wrong linking sign must be detected; this is not a second proof.
    for pi in range(1, 11):
        q_bad = [[F(1-pi),F(pi)],[F(pi),F(1-pi)]]
        require(quadratic(q_bad, [1,-1]) != 2, "link-sign mutation")
    # A negative Stein-compatible control is not excluded by the sphere test.
    q_control = [[F(-2),F(-1)],[F(-1),F(-2)]]
    require(quadratic(q_control,[1,-1]) == -2, "negative-matrix control")
    print(f"PASS cap patterns h=3..8, cone orders=2..6: {patterns}; exact rational oracle")


def torus_tests() -> None:
    patterns = 0
    for e in range(1, 7):
        for f in range(1, 7):
            for carry in range(e):
                points = [(i,j) for j in range(f) for i in range(e)]
                def m(p):
                    i,j = p
                    return ((i+1) % e,j)
                def ell(p):
                    i,j = p
                    return (i,j+1) if j+1 < f else ((i+carry) % e,0)
                for k in range(-3, 4):
                    h = {p: ell(((p[0]+k) % e,p[1])) for p in points}
                    require(all(m(ell(p)) == ell(m(p)) for p in points),
                            "commuting peripheral generators")
                    cycle_images = {j: h[(0,j)][1] for j in range(f)}
                    require(cycle_images == {j:(j+1) % f for j in range(f)},
                            "once-around action on meridian cycles")
                    is_identity = all(h[p] == p for p in points)
                    require(not is_identity or f == 1, "trivial fibre implies residue one")
                    patterns += 1
    # The unit once-around coefficient is essential: ell^f*m^-carry
    # is identity even with f>1. This deliberately violates equation (3).
    e,f,carry = 3,2,1
    def long(p):
        i,j = p
        return (i,j+1) if j+1 < f else ((i+carry) % e,0)
    for i,j in product(range(e),range(f)):
        p = ((i-carry) % e,j)
        for _ in range(f):
            p = long(p)
        require(p == (i,j), "non-unit longitude coefficient control")
    print(f"PASS peripheral cycle tests e,f=1..6: {patterns}; unit-coefficient mutation checked")


if __name__ == '__main__':
    cap_tests()
    torus_tests()
    print(f"PASS: {checks} exact assertions; bounded checks, not a topology review")
