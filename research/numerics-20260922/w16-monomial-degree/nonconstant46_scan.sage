#!/usr/bin/env sage
"""Exact bounded scan for the nonconstant-leading (4,6) monomial-J case.

The leading coefficients are h^2 and h^3, h=u or u+1.  Every lower
coefficient of A has u-degree <=2, but at most two individual coefficient
monomials are nonzero and each is +/-1.  Every lower coefficient of B is
free with u-degree <=3.  For each A the condition J=lambda*u^r is an exact
affine QQ-linear system in the full B box and lambda.

The support cutoff is a named cheap falsifier, not a completeness claim.
"""
from itertools import combinations, product
import argparse
from sage.all import QQ, PolynomialRing, matrix, vector


def sparse_assignments(box, support, values):
    yield {}
    for s in range(1, support + 1):
        for positions in combinations(box, s):
            for coeffs in product(values, repeat=s):
                yield dict(zip(positions, coeffs))


def coeff_equations(poly, Z, u):
    return {(i, j): c for (i, j), c in poly.dict().items() if c != 0}


def solve_affine_linear(equations, unknowns, lam):
    rows, rhs = [], []
    zero = {v: QQ(0) for v in unknowns}
    for e in equations:
        c0 = QQ(e.subs(zero))
        rows.append([QQ(e.derivative(v)) for v in unknowns])
        rhs.append(-c0)
    M = matrix(QQ, rows); b = vector(QQ, rhs)
    try:
        x0 = M.solve_right(b)
    except ValueError:
        return None
    li = unknowns.index(lam)
    if x0[li] != 0:
        return x0
    for k in M.right_kernel().basis():
        if k[li] != 0:
            return x0 + k
    return None


def run(h_name, support):
    R = PolynomialRing(QQ, names=("Z", "u"))
    Z, u = R.gens()
    h = u if h_name == "u" else u + 1
    Abox = [(i, j) for i in range(4) for j in range(3)]
    Bbox = [(i, j) for i in range(6) for j in range(4)]
    print(f"NONCONSTANT (4,6), h={h}; a4=h^2, b6=h^3")
    print(f"A lower box: i=0..3, j=0..2 ({len(Abox)} slots), support<={support}, alphabet +/-1")
    print(f"B lower box: i=0..5, j=0..3 ({len(Bbox)} free coefficients)")
    cases = survivors = 0
    for assn in sparse_assignments(Abox, support, (QQ(-1), QQ(1))):
        cases += 1
        A = h**2 * Z**4 + sum(c * Z**i * u**j for (i, j), c in assn.items())
        names = [f"b_{i}_{j}" for i, j in Bbox] + ["lam"]
        P = PolynomialRing(QQ, names=names)
        pgens = P.gens(); bvars, lam = pgens[:-1], pgens[-1]
        S = PolynomialRing(P, names=("Z", "u")); Zs, us = S.gens()
        Bs = S(h**3 * Z**6) + sum(v * Zs**i * us**j for v, (i, j) in zip(bvars, Bbox))
        As = S(A)
        J = As.derivative(Zs) * Bs.derivative(us) - As.derivative(us) * Bs.derivative(Zs)
        max_r = max([j for (i, j) in J.dict()] + [0])
        for r in range(max_r + 1):
            sol = solve_affine_linear(coeff_equations(J-lam*us**r, Zs, us).values(), list(pgens), lam)
            if sol is None:
                continue
            survivors += 1
            B = h**3 * Z**6 + sum(QQ(sol[k])*Z**i*u**j for k,(i,j) in enumerate(Bbox))
            print(f"SURVIVOR case={cases} r={r} lambda={sol[-1]} A_support={assn}")
            print(f"  A={A}")
            print(f"  B={B}")
            break
    print(f"SUMMARY h={h} A_cases={cases} survivors={survivors}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--h", choices=("u", "u+1"), required=True)
    ap.add_argument("--support", type=int, default=2)
    ns = ap.parse_args()
    run(ns.h, ns.support)
