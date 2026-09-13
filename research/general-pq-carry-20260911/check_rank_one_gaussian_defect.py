#!/usr/bin/env python3
"""Exact behavioral controls for the rank-one Gaussian defect bound.

Behavioral oracles: inverse-coordinate Gaussian moments, Laurent principal
part index matrices. No sample is used
to prove the universal claims in rank-one-gaussian-defect-bound.md.
"""
import json
import math
import sympy as sp

checks = 0


def require(condition, label):
    global checks
    if not condition:
        raise AssertionError(label)
    checks += 1


def zero(expr, label):
    require(sp.expand(expr) == 0, label)


x, y, r, s, a, eps, u, v, t = sp.symbols("x y r s a eps u v t")
P = x + y**2
Q = y + P**2
J = sp.Matrix([P, Q]).jacobian([x, y])
zero(J.det() - 1, "genuine polynomial Keller determinant")
g1 = r - (s-r**2)**2
g2 = s-r**2
for expr, expected in [(P, r), (Q, s)]:
    zero(expr.subs({x: g1, y: g2}, simultaneous=True)-expected,
         "target inverse composition")
for expr, expected in [(g1, x), (g2, y)]:
    zero(expr.subs({r: P, s: Q}, simultaneous=True)-expected,
         "source inverse composition")


def D1(f):
    return sp.expand(J[1, 1]*sp.diff(f, x)-J[1, 0]*sp.diff(f, y))


def D2(f):
    return sp.expand(-J[0, 1]*sp.diff(f, x)+J[0, 0]*sp.diff(f, y))


def reduce_fiber(f):
    # P=a, with the independent fiber coordinate Q=s.
    return sp.expand(f.subs({x: a-(s-a**2)**2, y: s-a**2},
                           simultaneous=True))


def source_gaussian(f):
    current = sp.expand(f)
    ans = sp.Integer(0)
    derivative_order = 0
    # Every probe has finite r-degree after the displayed inverse; this
    # loop terminates by the independently known polynomial inverse.
    while current != 0:
        require(derivative_order <= 24, "finite control termination")
        if derivative_order % 2 == 0:
            j = derivative_order // 2
            ans += eps**j * reduce_fiber(current)/(2**j*sp.factorial(j))
        current = D1(current)
        derivative_order += 1
    return sp.expand(ans)


def coordinate_gaussian(f):
    h = sp.Symbol("h")
    in_coordinates = sp.expand(f.subs({x: g1, y: g2}, simultaneous=True))
    centered = sp.Poly(in_coordinates.subs(r, a+h), h)
    ans = sp.Integer(0)
    for (power,), coefficient in centered.terms():
        if power % 2 == 0:
            j = power // 2
            moment = sp.factorial(2*j)*eps**j/(2**j*sp.factorial(j))
            ans += coefficient*moment
    return sp.expand(ans)


probes = [1+x*0, x, y, x*y, x**2, y**2, P, Q]
for f in probes:
    E = source_gaussian(f)
    zero(E-coordinate_gaussian(f), "independent inverse-coordinate oracle")
    zero(eps*source_gaussian(D1(f))-source_gaussian((P-a)*f),
         "exact Gaussian annihilation")
    zero(source_gaussian(D2(f))-sp.diff(E, s), "commuting tangent derivation")

# The fiber is A^1 with coordinate s: ordinary differentiation is onto,
# and partial_s-1 has a finite geometric-series inverse on polynomials.
for n in range(9):
    rhs = s**n
    preimage = -sum(sp.diff(rhs, s, j) for j in range(n+1))
    zero(sp.diff(preimage, s)-preimage-rhs, "affine-line exponential inverse")
    zero(sp.diff(s**(n+1)/(n+1), s)-rhs, "affine-line antiderivative")

# For C*, Q=t^m, compare full finite principal-part lattice dimensions.
# d-lambda dQ maps Laurent functions [-N,N] to differential exponents
# [-N-1,N+m-1] for lambda=1, and [-N-1,N-1] for lambda=0.
laurent = []
for m in range(1, 7):
    N = m+3
    for lam in [0, 1]:
        top = N+m-1 if lam else N-1
        exponents = list(range(-N-1, top+1))
        position = {power: index for index, power in enumerate(exponents)}
        columns = []
        for n in range(-N, N+1):
            column = [sp.Integer(0)]*len(exponents)
            if n != 0:
                column[position[n-1]] += n
            if lam:
                column[position[n+m-1]] -= m
            columns.append(column)
        matrix = sp.Matrix.hstack(*(sp.Matrix(c) for c in columns))
        rank = matrix.rank()
        expected_cokernel = m if lam else 1
        expected_kernel = 0 if lam else 1
        require(len(exponents)-rank == expected_cokernel,
                "Laurent full pole-window index")
        require(len(columns)-rank == expected_kernel,
                "Laurent full pole-window kernel")
        # Independent residue-class basis: coefficient functions t^-j
        # correspond to forms m*t^(m-1-j) dt.
        basis_js = list(range(1, m+1)) if lam else [m]
        basis_columns = []
        for j in basis_js:
            column = [sp.Integer(0)]*len(exponents)
            column[position[m-1-j]] = m
            basis_columns.append(sp.Matrix(column))
        require(matrix.row_join(sp.Matrix.hstack(*basis_columns)).rank()
                == len(exponents), "Laurent printed basis spans cokernel")
        laurent.append({"m": m, "N": N, "lambda": lam,
                        "kernel": len(columns)-rank,
                        "cokernel": len(exponents)-rank})

print(json.dumps({"status": "PASS", "assertions": checks,
                  "gaussian_source_probes": len(probes),
                  "laurent_controls": laurent,
                  "scope": "finite behavioral controls; proofs are in rank-one-gaussian-defect-bound.md"},
                 sort_keys=True, indent=2))
