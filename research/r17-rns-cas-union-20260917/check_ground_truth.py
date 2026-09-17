"""Ground-truth oracle for one committed four-term family.

Family: P = x^4*y^6 + x + y + c*x*y + d*x^2*y^3 (committed case 0).
Claim: no Q with deg_x<=6, deg_y<=9 and J(P,Q)=1, for every complex c,d.

Oracle 1 (universal, already committed): polynomial dual w(c,d) with
L(J(P,Q))=0 for all 69 rectangle monomials and L(1)=1, replayed from
pilot-certificate.json.

Oracle 2 (per-point, exhaustive): for fixed concrete (c,d) the Jacobian
equation is LINEAR in the coefficients of Q. Exact rational Gauss
elimination decides solvability completely for that (c,d); no Q sampling
and no floating point. A finite search over Q candidates could never
confirm the exclusion; this solve can, for the sampled points.

Positive control: the same elimination must FIND the mate of P0=x (namely
Q=y), proving the oracle detects consistent systems.
"""
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

import sympy as S

x, y, c, d = S.symbols("x y c d")
BASE = Path(__file__).resolve().parent
SU, SV = 6, 9
POINTS = [(1, 1), (0, 0), (1, 0), (0, 1), (2, -3), (5, 7), (-3, 2)]


def P_of(cv, dv):
    return x**4 * y**6 + x + y + cv * x * y + dv * x**2 * y**3


def matrix_and_target(cv, dv):
    P = P_of(cv, dv)
    columns = []
    exponents = {(0, 0)}
    for k, l in product(range(SU + 1), range(SV + 1)):
        if (k, l) == (0, 0):
            continue
        monomial = x**k * y**l
        bracket = (S.diff(P, x) * S.diff(monomial, y)
                   - S.diff(P, y) * S.diff(monomial, x))
        poly = S.Poly(bracket, x, y)
        columns.append(poly)
        exponents.update(e for e, _ in poly.terms())
    rows = sorted(exponents)
    M = S.zeros(len(rows), len(columns))
    for col, poly in enumerate(columns):
        for e, coefficient in poly.terms():
            M[rows.index(e), col] += coefficient
    b = S.zeros(len(rows), 1)
    b[rows.index((0, 0)), 0] = 1
    return M, b


def solvable(M, b):
    augmented = M.row_join(b)
    rref, pivots = augmented.rref(iszerofunc=lambda v: v == 0)
    for row in range(rref.rows):
        if all(v == 0 for v in rref[row, :-1]) and rref[row, -1] != 0:
            return False
    return True


def positive_control():
    P0 = x
    columns = []
    for k, l in product(range(SU + 1), range(SV + 1)):
        if (k, l) == (0, 0):
            continue
        monomial = x**k * y**l
        columns.append(S.Poly(S.diff(P0, x) * S.diff(monomial, y)
                              - S.diff(P0, y) * S.diff(monomial, x), x, y))
    rows = sorted(product(range(SU + 1), range(SV + 1)))
    M = S.zeros(len(rows), len(columns))
    for col, poly in enumerate(columns):
        for e, coefficient in poly.terms():
            M[rows.index(e), col] += coefficient
    b = S.zeros(len(rows), 1)
    b[rows.index((0, 1)), 0] = 1
    assert solvable(M, b), "positive control failed: solver reports consistent system inconsistent"
    return True


def symbolic_oracle():
    record = json.loads((BASE / "pilot-certificate.json").read_text())
    weights = {(i, j): S.sympify(w, locals={"c": c, "d": d})
               for i, j, w in record["dual"]}
    assert weights[(0, 0)] == 1
    P = P_of(c, d)
    for k, l in product(range(SU + 1), range(SV + 1)):
        if (k, l) == (0, 0):
            continue
        monomial = x**k * y**l
        bracket = (S.diff(P, x) * S.diff(monomial, y)
                   - S.diff(P, y) * S.diff(monomial, x))
        residual = sum(weights.get(e, 0) * coefficient
                       for e, coefficient in S.Poly(bracket, x, y).terms())
        assert S.expand(residual) == 0, (k, l)
    return len(weights)


def main():
    checked = symbolic_oracle()
    print(f"universal dual over Q[c,d]: {checked} nonzero rows, 69 columns, L(1)=1")
    for cv, dv in POINTS:
        M, b = matrix_and_target(cv, dv)
        consistent = solvable(M, b)
        assert not consistent, f"MATE FOUND at c={cv}, d={dv}"
        print(f"exhaustive linear solve at c={cv}, d={dv}: INCONSISTENT (no mate in rectangle)")
    positive_control()
    print("positive control: J(x,y)=1 recovered consistently")
    print("GROUND TRUTH CONFIRMED for sampled c,d; universal claim carried by the verified dual")
    print("OPEN: unrestricted Q degree, other supports, unrestricted JC2")


if __name__ == "__main__":
    main()
