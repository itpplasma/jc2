#!/usr/bin/env sage
"""Exact sparse-A / full-B scan for monomial-J chart controls.

For a degree pair (d,N), g=gcd(d,N), and an adapted face

    A_0=(Z^g+u^t)^(d/g),  B_0=(Z^g+u^t)^(N/g),

the lower terms are those of strict weight below the common face for
wt(Z)=t, wt(u)=g.  A is depressed (the Z^(d-1) coefficient is absent).
For each requested sparse choice of A-lower coefficients, this script uses
the *entire* strict-weight coefficient box for B and exact QQ-linear algebra
to decide whether J(A,B)=lambda*u^r with lambda != 0 for some r.

This is a bounded falsifier/control search, not a universal proof.
"""
from itertools import combinations, product
import argparse
from sage.all import QQ, PolynomialRing, gcd, matrix, vector


def strict_box(deg, t, g, omit):
    """Pairs (Z exponent, u exponent) of strict weight < deg*t."""
    out = []
    for i in range(deg):
        if i in omit:
            continue
        # g*j+t*i < t*deg, with integer j >= 0.
        jmax = ((t * (deg - i) - 1) // g)
        out.extend((i, j) for j in range(jmax + 1))
    return out


def sparse_assignments(box, support, values):
    yield {}
    for s in range(1, support + 1):
        for positions in combinations(box, s):
            for coeffs in product(values, repeat=s):
                yield dict(zip(positions, coeffs))


def coeff_equations(poly, Z, u):
    return {(i, j): c for (i, j), c in poly.dict().items() if c != 0}


def solve_affine_linear(equations, unknowns, lam):
    """Solve equations=0 over QQ; return one solution with lam != 0 or None."""
    rows, rhs = [], []
    zero = {v: QQ(0) for v in unknowns}
    for e in equations:
        c0 = QQ(e.subs(zero))
        rows.append([QQ(e.derivative(v)) for v in unknowns])
        rhs.append(-c0)
    M = matrix(QQ, rows)
    b = vector(QQ, rhs)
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


def scan(d, N, t, support, values, max_a_cases=0):
    g = gcd(d, N)
    assert g > 1 and d % g == 0 and N % g == 0
    R = PolynomialRing(QQ, names=("Z", "u"))
    Z, u = R.gens()
    H = Z**g + u**t
    A0, B0 = H**(d // g), H**(N // g)
    Abox = strict_box(d, t, g, omit={d - 1})
    Bbox = strict_box(N, t, g, omit=set())

    print(f"PAIR {(d,N)} g={g} t={t}; wt(Z,u)=({t},{g})")
    print(f"A strict box ({len(Abox)}): {Abox}")
    print(f"B strict box ({len(Bbox)}): {Bbox}")
    print(f"A coefficient alphabet={values}; support <= {support}")

    cases = survivors = 0
    first = None
    for assn in sparse_assignments(Abox, support, values):
        cases += 1
        if max_a_cases and cases > max_a_cases:
            break
        A = A0 + sum(c * Z**i * u**j for (i, j), c in assn.items())
        names = [f"b_{i}_{j}" for i, j in Bbox] + ["lam"]
        P = PolynomialRing(QQ, names=names)
        pgens = P.gens()
        bvars, lam = pgens[:-1], pgens[-1]
        S = PolynomialRing(P, names=("Z", "u"))
        Zs, us = S.gens()
        As = S(A)
        Bs = S(B0) + sum(v * Zs**i * us**j for v, (i, j) in zip(bvars, Bbox))
        J = As.derivative(Zs) * Bs.derivative(us) - As.derivative(us) * Bs.derivative(Zs)
        max_r = max([j for (i, j) in J.dict()] + [0])
        for r in range(max_r + 1):
            E = coeff_equations(J - lam * us**r, Zs, us).values()
            sol = solve_affine_linear(E, list(pgens), lam)
            if sol is None:
                continue
            survivors += 1
            B = R(B0) + sum(QQ(sol[k]) * Z**i * u**j
                            for k, (i, j) in enumerate(Bbox))
            lval = QQ(sol[-1])
            rec = (A, B, r, lval, assn)
            if first is None:
                first = rec
            print(f"SURVIVOR case={cases} r={r} lambda={lval} A_support={assn}")
            print(f"  A={A}")
            print(f"  B={B}")
            # One r per A is enough for a falsifier; continue scanning other A.
            break
    print(f"SUMMARY A_cases={cases if not max_a_cases or cases <= max_a_cases else max_a_cases} survivors={survivors}")
    return first


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("d", type=int)
    ap.add_argument("N", type=int)
    ap.add_argument("--top", type=int, default=1)
    ap.add_argument("--support", type=int, default=2)
    ap.add_argument("--values", default="-1,1")
    ap.add_argument("--max-a-cases", type=int, default=0)
    ns = ap.parse_args()
    vals = tuple(QQ(x) for x in ns.values.split(","))
    scan(ns.d, ns.N, ns.top, ns.support, vals, ns.max_a_cases)
