#!/usr/bin/env python3
"""Exact finite regression checks for R9/01 foundations.

PREDICTIONS FROZEN BEFORE COMPUTATION
P1. On each listed (rho,h) fixture, the H6 source exponent map
    (i,j) -> (i,(rho-1)i-hj) is exactly bijective onto the stated finite
    congruence cone, including h>1 cases and negative Laurent exponents.
P2. Direct differentiation gives the raw determinant
    -h*w^(rho-h-2) and translated determinant -h*t^(rho-h-1) on every
    listed fixture.
P3. The upper-binomial translation matrix and the signed upper-binomial
    inverse multiply to the identity for every tested degree 0..9.
P4. The full translated coefficient dictionary recovers every coefficient
    of deterministic source polynomials, including deliberately inserted
    zero coefficients, for h=1,2,3 fixtures.
P5. The strict-successor inequality at the highest-y row admits only
    i=rU in every listed rational-slope fixture.
P6. For an explicit nonlinear polynomial automorphism and nontrivial affine
    source/target changes, the inverse-transport formula
    G = U o G' o T has both compositions equal to the identity; the opposite
    orientation is not used.

These are finite exact regressions only. They do not prove universal H9/H10,
GGV applicability, or the universal algebraic statements in the paper notes.
"""

from fractions import Fraction
from math import comb
import sympy as sp

checks = 0

def require(name, condition):
    global checks
    checks += 1
    if not bool(condition):
        raise AssertionError(name)
    print(f"PASS {name}")

# P1: exact raw H6 exponent image and inverse.
for rho, h, U, V, r in [
    (4, 1, 2, 5, 2),
    (5, 2, 3, 7, 2),
    (7, 3, 2, 6, 3),
]:
    image = {(i, (rho - 1) * i - h * j)
             for i in range(r * U + 1)
             for j in range(r * V + 1)}
    cone = set()
    for i in range(r * U + 1):
        lo = (rho - 1) * i - h * r * V
        hi = (rho - 1) * i
        for k in range(lo, hi + 1):
            if (k - (rho - 1) * i) % h == 0:
                cone.add((i, k))
                j = ((rho - 1) * i - k) // h
                require(f"P1 inverse rho={rho} h={h} i={i} k={k}",
                        0 <= j <= r * V)
    require(f"P1 image=cone rho={rho} h={h}", image == cone)

# P2: direct Jacobian determinants.
z, w, u, t = sp.symbols("z w u t", nonzero=True)
for rho, h in [(4, 1), (5, 2), (7, 3), (9, 4)]:
    x_raw = z * w ** (rho - 1)
    y_raw = w ** (-h)
    det_raw = sp.diff(x_raw, z) * sp.diff(y_raw, w) - sp.diff(x_raw, w) * sp.diff(y_raw, z)
    require(f"P2 raw rho={rho} h={h}",
            sp.simplify(det_raw + h * w ** (rho - h - 2)) == 0)

    x_tr = 1 + u * t ** rho
    y_tr = t ** (-h)
    det_tr = sp.diff(x_tr, u) * sp.diff(y_tr, t) - sp.diff(x_tr, t) * sp.diff(y_tr, u)
    require(f"P2 translated rho={rho} h={h}",
            sp.simplify(det_tr + h * t ** (rho - h - 1)) == 0)

# P3: exact binomial matrices.
for N in range(10):
    A = sp.zeros(N + 1)
    B = sp.zeros(N + 1)
    # b_k = sum_{i>=k} binom(i,k)c_i; c_i = sum_{k>=i}(-1)^(k-i)binom(k,i)b_k.
    for k in range(N + 1):
        for i in range(k, N + 1):
            A[k, i] = comb(i, k)
    for i in range(N + 1):
        for k in range(i, N + 1):
            B[i, k] = (-1) ** (k - i) * comb(k, i)
    require(f"P3 BA=I N={N}", B * A == sp.eye(N + 1))
    require(f"P3 AB=I N={N}", A * B == sp.eye(N + 1))

# P4: translated full coefficient dictionary, including zero strata.
for rho, h, U, V in [(4, 1, 4, 5), (5, 2, 4, 5), (7, 3, 5, 4)]:
    c = {}
    for i in range(U + 1):
        for j in range(V + 1):
            value = 0 if (2 * i + j) % 5 == 0 else (-1) ** (i + j) * (i + 2) * (j + 3)
            c[(i, j)] = value
    b = {}
    for (i, j), value in c.items():
        for k in range(i + 1):
            key = (k, rho * k - h * j)
            b[key] = b.get(key, 0) + value * comb(i, k)
    for i in range(U + 1):
        for j in range(V + 1):
            recovered = sum(((-1) ** (k - i)) * comb(k, i) * b.get((k, rho * k - h * j), 0)
                            for k in range(i, U + 1))
            require(f"P4 recover rho={rho} h={h} i={i} j={j}", recovered == c[(i, j)])

# P5: highest-y strict-successor row is pure.
for U, V, r, slope in [
    (2, 5, 2, Fraction(3, 2)),
    (4, 9, 3, Fraction(7, 3)),
    (5, 13, 2, Fraction(11, 4)),
]:
    admitted = []
    j = r * V
    rhs = r * (Fraction(V) - slope * U)
    for i in range(r * U + 1):
        if Fraction(j) - slope * i <= rhs:
            admitted.append(i)
    require(f"P5 pure top U={U} V={V} r={r}", admitted == [r * U])

# P6: affine inverse transport orientation on an explicit automorphism.
x, y, rvar, svar = sp.symbols("x y r s")

def compose_pair(pair, subpair, vars_):
    return tuple(sp.expand(expr.subs({vars_[0]: subpair[0], vars_[1]: subpair[1]}, simultaneous=True))
                 for expr in pair)

# F(x,y)=(x+y^2,y), inverse G(r,s)=(r-s^2,s).
F = (x + y**2, y)
G = (rvar - svar**2, svar)
# U(x,y)=(x+2y+1,y-1), U^{-1}(x,y)=(x-2y-3,y+1).
U = (x + 2*y + 1, y - 1)
Uinv = (x - 2*y - 3, y + 1)
# T(r,s)=(2r+s+3,r+s-2), det=1; T^{-1}(r,s)=(r-s-5,-r+2s+7).
T = (2*rvar + svar + 3, rvar + svar - 2)
Tinv = (rvar - svar - 5, -rvar + 2*svar + 7)

FU = compose_pair(F, U, (x, y))
Fprime_xy = tuple(sp.expand(expr.subs({rvar: FU[0], svar: FU[1]}, simultaneous=True)) for expr in T)
# G' = U^{-1} o G o T^{-1}.
GTinv = compose_pair(G, Tinv, (rvar, svar))
Gprime_rs = tuple(sp.expand(expr.subs({x: GTinv[0], y: GTinv[1]}, simultaneous=True)) for expr in Uinv)
# Recover G via U o G' o T.
Gprime_T = compose_pair(Gprime_rs, T, (rvar, svar))
Grecovered = tuple(sp.expand(expr.subs({x: Gprime_T[0], y: Gprime_T[1]}, simultaneous=True)) for expr in U)
require("P6 recovered inverse formula", tuple(sp.expand(a-b) for a,b in zip(Grecovered,G)) == (0,0))

# Check both compositions of F' and G'.
Gp_at_Fp = tuple(sp.expand(expr.subs({rvar: Fprime_xy[0], svar: Fprime_xy[1]}, simultaneous=True))
                 for expr in Gprime_rs)
Fp_at_Gp = tuple(sp.expand(expr.subs({x: Gprime_rs[0], y: Gprime_rs[1]}, simultaneous=True))
                 for expr in Fprime_xy)
require("P6 G' o F'=id", tuple(sp.expand(a-b) for a,b in zip(Gp_at_Fp,(x,y))) == (0,0))
require("P6 F' o G'=id", tuple(sp.expand(a-b) for a,b in zip(Fp_at_Gp,(rvar,svar))) == (0,0))

print(f"PASS ALL {checks} exact finite checks")
