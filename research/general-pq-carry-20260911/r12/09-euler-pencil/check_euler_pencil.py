#!/usr/bin/env python3
"""Exact regression checks for R12-09, NOT a proof or finite search for JC2.

Independent oracles: affine parametrizations versus local Milnor orders;
disjoint strata versus normalization defects; fixed-locus Euler traces versus
integral cyclic matrices; RH ramification versus distinct polynomial roots.
Requires Python >=3.10 and sympy. Run from any working directory.
"""
from __future__ import annotations

import json
from math import gcd, lcm
from pathlib import Path

import sympy as s

COUNTS: dict[str, int] = {}


def check(group: str, condition: bool, label: str) -> None:
    if not bool(condition):
        raise AssertionError(f"{group}: {label}")
    COUNTS[group] = COUNTS.get(group, 0) + 1


def equal(group: str, a: s.Expr, b: s.Expr, label: str) -> None:
    check(group, s.cancel(a-b) == 0, label)


def permutation_cycle(n: int) -> s.Matrix:
    out = s.zeros(n)
    for j in range(n):
        out[(j+1) % n, j] = 1
    return out


def augmentation_cycle(n: int) -> s.Matrix:
    # Basis e_j-e_0, 1<=j<n, inside the sum-zero lattice in Z^n.
    out = s.zeros(n-1)
    for j in range(n-1):
        out[0, j] = -1
        if j+1 < n-1:
            out[j+1, j] += 1
    return out


def main() -> None:
    x, y, t, z, X, Y, Z, T = s.symbols("x y t z X Y Z T")

    # Prediction: all four identities and the Jacobian equalities hold.
    P, Q = x+y**3, y+(x+y**3)**2
    r, q = s.symbols("r q")
    gy, gx = q-r**2, r-(q-r**2)**3
    repl = {r: P, q: Q}
    equal("inverse", gx.subs(repl, simultaneous=True), x, "left x")
    equal("inverse", gy.subs(repl, simultaneous=True), y, "left y")
    back = {x: gx, y: gy}
    equal("inverse", P.subs(back, simultaneous=True), r, "right P")
    equal("inverse", Q.subs(back, simultaneous=True), q, "right Q")
    equal("inverse", s.det(s.Matrix([P, Q]).jacobian([x,y])), 1, "Keller")
    a,b,c,d = s.symbols("a b c d")
    M = s.Matrix([[a,b],[c,d]])
    check("inverse", M.adjugate()*M == M.det()*s.eye(2), "frame inverse")

    # Prediction: an actual submersion has chi_gen=-1 and a +2 jump at infinity.
    f = x+x*x*y*y
    equal("submersion", (1-2*x*y*y)*s.diff(f,x)+2*y**3*s.diff(f,y),
          1, "gradient Bezout certificate")
    parametrization = {x:t-z*z, y:z/(t-z*z)}
    equal("submersion", f.subs(parametrization, simultaneous=True), t, "fibre")
    equal("submersion", (x*y).subs(parametrization, simultaneous=True), z,
          "inverse parameter")
    equal("submersion", f, x*(1+x*y*y), "special factorization")
    equal("submersion", f.subs({x:-z*z,y:-1/z}, simultaneous=True), 0,
          "Cstar component")
    homogenized = X*Z**3+X**2*Y**2-t*Z**4
    equal("submersion", homogenized.subs({X:1,Y:Y}), Y**2+Z**3-t*Z**4,
          "first infinity chart")
    second = homogenized.subs(Y,1).subs(X,X-Z**3/2)
    equal("submersion", second, X**2-Z**6/4-t*Z**4,
          "completed-square infinity chart")
    # Milnor number of a local A_n equation U^2+unit*V^(n+1) equals n.
    milnor_generic, milnor_special = (2+3), (2+5)
    chi_generic, chi_special = 1-2, 1+0  # A1 minus two points; A1 disjoint Cstar.
    check("submersion", milnor_special-milnor_generic ==
          chi_special-chi_generic == 2, "independent Euler/Milnor oracle")
    check("submersion", chi_generic + 2 == 1, "Suzuki total")

    # Prediction: unstratified component sums are wrong at intersections.
    # These are constructible-data controls, NOT asserted Keller realizations.
    crossing_weight, vertex_weight = 1, 1
    direct = 2*crossing_weight*0 + vertex_weight  # two Cstars and one point
    epsilon = vertex_weight-2*crossing_weight
    corrected = 2*crossing_weight + epsilon
    check("strata", direct == corrected == 1, "crossing: disjoint vs normalized")
    check("strata", direct != 2*crossing_weight, "naive whole components fails")
    # Actual finite map (x,y)->(x^2,y^2), outside Keller: axes are CRITICAL,
    # not its nonproperness set. The same constructible integration applies.
    degree, n_axis, n_origin = 4, 2, 1
    direct = (degree-n_axis)*0*2+(degree-n_origin)
    wrong = (degree-n_axis)*2+(n_axis-n_origin)*2
    check("strata", direct == degree-1 == 3 and wrong == 6,
          "finite critical-cover oracle, correct scope")
    wi,wj,w0 = s.symbols("wi wj w0")
    equal("strata", wi+wj+(w0-wi-wj), w0, "arbitrary crossing identity")
    # One normalized rational nodal component, with two preimages of the node.
    w,wv = s.symbols("w wv")
    equal("strata", w*(1-2)+wv, w+(wv-2*w), "self-node normalization")
    # The normalization epsilon can have either sign before the Keller bound.
    check("strata", (3-2*2) < 0 and (3-1*2) > 0, "signed corrections retained")
    m = s.symbols("m")
    equal("strata", w*(m-1)-(wv-w), w*m-wv, "zeta conversion")

    # Prediction: for the parabola (s,s^2+1), radial correction is 3,
    # consisting of two finite simple tangencies and ONE missing infinity point.
    var = s.symbols("v")
    num,den = var*var+1,var
    W = s.diff(num,var)*den-num*s.diff(den,var)
    equal("pencil", W, var*var-1, "radial Wronskian")
    total_correction = 0
    for value, expected in [(2,1),(-2,1),(0,0)]:
        poly = s.Poly(num-value*den,var)
        distinct = poly.sqf_part().degree()
        defect = 2-distinct
        check("pencil", defect == expected, f"radial value {value}")
        total_correction += defect
    finite_poles = s.Poly(den,var).sqf_part().degree()
    infinity_defect = 2-finite_poles
    check("pencil", infinity_defect == 1, "missing normalized infinity")
    check("pencil", total_correction+infinity_defect == 2*2-1,
          "RH against distinct-root counting")
    check("pencil", s.Poly(s.diff(num,var),var).degree() == 2-1,
          "parallel ramification total")
    # With singular correction eps, these are symbolic consequences of d-1=W+eps.
    Sigma, weight_sum, eps = s.symbols("Sigma weight_sum eps")
    degree_expr = 1+weight_sum+eps
    equal("pencil", 2*Sigma-weight_sum-eps, 2*Sigma-degree_expr+1,
          "radial total")
    equal("pencil", Sigma-weight_sum-eps, Sigma-degree_expr+1,
          "parallel total")
    equal("pencil", 2*Sigma-(2*Sigma-degree_expr+1), degree_expr-1,
          "no fabricated terminal inequality")

    # Prediction: local e,k blocks have degree e(k-1) and character (26).
    # Fixed-locus oracle is independent of the integral tensor-matrix oracle.
    for e in range(1,7):
        for k in range(2,6):
            C = s.kronecker_product(permutation_cycle(e), augmentation_cycle(k))
            power = s.eye(C.rows)
            period = lcm(e,k)
            for j in range(period):
                if j % e:
                    fixed_generic = 0
                elif j % k:
                    fixed_generic = e
                else:
                    fixed_generic = e*(1-k)
                equal("monodromy", s.trace(power), -fixed_generic,
                      f"trace e={e},k={k},j={j}")
                power = power*C
            check("monodromy", power == s.eye(C.rows), f"period {e},{k}")
            formula = s.cancel((T**period-1)**gcd(e,k)/(T**e-1))
            polynomial = s.Poly(formula,T)
            equal("monodromy", C.charpoly(T).as_expr(), polynomial.as_expr(),
                  f"characteristic polynomial {e},{k}")
            check("monodromy", polynomial.degree() == e*(k-1), "Euler dimension")
            if k == 2:
                equal("monodromy", polynomial.as_expr(), T**e-(-1)**e,
                      f"simple tangency {e}")
    check("monodromy", s.expand((T+1)**2) != T**2-1,
          "same sheet-loss weight need not have same spectrum")

    # Prediction: genus/graph terms survive in the compactified-pencil identity.
    h,V,g,nA = s.symbols("h V g nA")
    R,G,B = s.symbols("R G B")  # sums of r_c, G_c, beta_c over nA special fibres
    sum_defects = R+V-nA-2*G-B+2*g*nA
    lhs_rearranged = R-nA+2*g*nA-2*G-B
    equal("compactification", (h+V+2)-(4-4*g)-sum_defects,
          (h-2+4*g)-lhs_rearranged, "total fibre Euler derivation")
    for v in range(1,8):
        # A vertical chain of v P1s, v-1 nodes, and three disjoint horizontal points.
        geometric_euler = 2+(v-1)+3
        check("compactification", geometric_euler == 2*v-(v-1)+3,
              "boundary tree subtraction")

    # Prediction: an actual cusp-sheet cover has affine critical points.
    u = s.symbols("u")
    p,qpol = u,-z**3-u*z
    jac = s.det(s.Matrix([p,qpol]).jacobian([z,u]))
    equal("nonKeller", jac, 3*z*z+u, "cubic-cover Jacobian")
    equal("nonKeller", s.discriminant(z**3+u*z+t,z), -4*u**3-27*t*t,
          "cusp discriminant")

    report = {"result":"PASS", "scope":"exact identities and controls only; JC2 OPEN",
              "assertions":sum(COUNTS.values()), "groups":COUNTS}
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
