#!/usr/bin/env python3
"""Exact regressions for the 2026-09-09 JC2 ten-strategy screen.

Run from the repository root with Python 3 and SymPy. No network, randomness,
external code, or numerical inference. These checks do not prove JC2.
The mathematical arguments and source attribution are in screen.md.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Sequence

import sympy as sp

COUNTS: dict[str, int] = {}


def check(group: str, assertion: bool, label: str) -> None:
    if not assertion:
        raise AssertionError(f"{group}: {label}")
    COUNTS[group] = COUNTS.get(group, 0) + 1


def zero(group: str, expr: sp.Expr, label: str) -> None:
    check(group, sp.cancel(sp.expand(expr)) == 0, label)


def compose(expressions: Sequence[sp.Expr], variables: Sequence[sp.Symbol],
            values: Sequence[sp.Expr]) -> list[sp.Expr]:
    substitution = dict(zip(variables, values, strict=True))
    return [sp.expand(e.subs(substitution, simultaneous=True)) for e in expressions]


def homogeneous(expr: sp.Expr, variables: Sequence[sp.Symbol], degree: int) -> sp.Expr:
    return sp.Add(*(coefficient * sp.prod(v ** e for v, e in zip(variables, powers))
                    for powers, coefficient in sp.Poly(sp.expand(expr), *variables).terms()
                    if sum(powers) == degree))


def inverse_jet(mapping: Sequence[sp.Expr], variables: Sequence[sp.Symbol],
                order: int) -> list[sp.Expr]:
    """Inverse jet of a map with zero constant term and identity linear part."""
    if order < 1:
        raise ValueError("order must be positive")
    for component, variable in zip(mapping, variables, strict=True):
        if homogeneous(component, variables, 0) != 0 or homogeneous(component, variables, 1) != variable:
            raise ValueError("mapping is not normalized")
    result = list(variables)
    nonlinear = [sp.expand(f - v) for f, v in zip(mapping, variables, strict=True)]
    for degree in range(2, order + 1):
        correction = [homogeneous(f, variables, degree)
                      for f in compose(nonlinear, variables, result)]
        result = [sp.expand(g - c) for g, c in zip(result, correction, strict=True)]
    return result


def main() -> None:
    x, y, z, t, r, s, w = sp.symbols("x y z t r s w")
    a, b, c, d, e, f = sp.symbols("a b c d e f")

    # Universal degree-two certificate over the actual coefficient ideal,
    # not just selected numerical quadratic maps.
    H = [a*x*x + b*x*y + c*y*y, d*x*x + e*x*y + f*y*y]
    F = [x + H[0], y + H[1]]
    determinant = sp.expand(sp.Matrix(F).jacobian([x, y]).det() - 1)
    generators = sp.Poly(determinant, x, y).coeffs()
    gb = sp.groebner(generators, a, b, c, d, e, f, order="lex", domain=sp.QQ)
    G = [x - H[0], y - H[1]]
    for side, residuals in (("FG", [p-v for p,v in zip(compose(F,[x,y],G),[x,y])]),
                            ("GF", [p-v for p,v in zip(compose(G,[x,y],F),[x,y])])):
        for component, residual in enumerate(residuals):
            for monomial, coefficient in sp.Poly(sp.expand(residual), x, y).terms():
                quotients, remainder = gb.reduce(coefficient)
                zero("quadratic_coefficient_certificates", remainder, f"{side}:{component}:{monomial}")
                reconstruction = sum(q*g.as_expr() for q,g in zip(quotients,gb.polys))
                zero("quadratic_certificate_replay", coefficient-reconstruction, f"{side}:{component}:{monomial}")
    zero("inverse_jet", inverse_jet(F,[x,y],2)[0]-G[0], "universal quadratic first component")
    zero("inverse_jet", inverse_jet(F,[x,y],2)[1]-G[1], "universal quadratic second component")

    # Plane nonlinear degree-four fixture; all four identities are separate.
    F4 = [x+y*y, y+(x+y*y)**2]
    G4 = [x-(y-x*x)**2, y-x*x]
    jet4 = inverse_jet(F4,[x,y],4)
    for i in range(2):
        zero("inverse_jet",jet4[i]-G4[i],f"degree-four jet component {i}")
    for label, result in (("FG",compose(F4,[x,y],G4)),("GF",compose(G4,[x,y],F4))):
        for i, coordinate in enumerate([x,y]):
            zero("plane_inverse_identities",result[i]-coordinate,f"{label}:{i}")

    # Sharp dimension gate: an actual 3-variable quadratic automorphism has
    # inverse degree four, so 'inverse degree <= d' is NOT dimension-free.
    T = [x+y*y, y+z*z, z]
    Tinv = [x-(y-z*z)**2, y-z*z, z]
    check("dimension_gate",max(sp.Poly(p,x,y,z).total_degree() for p in T)==2,"forward degree")
    check("dimension_gate",max(sp.Poly(p,x,y,z).total_degree() for p in Tinv)==4,"inverse degree")
    for side, result in (("TTinv",compose(T,[x,y,z],Tinv)),("TinvT",compose(Tinv,[x,y,z],T))):
        for i, coordinate in enumerate([x,y,z]):
            zero("dimension_gate",result[i]-coordinate,f"{side}:{i}")
    Tjet2 = inverse_jet(T,[x,y,z],2)
    check("dimension_gate",sp.expand(compose(T,[x,y,z],Tjet2)[0]-x)!=0,"degree-two truncation must fail")

    # The actual cubic-field-degree three-variable control, independently
    # implemented from its printed formulas, with its three collisions.
    h = 1+x*y
    C = [h**3*z+y*y*h*(4+3*x*y),
         y+3*x*h*h*z+3*x*y*y*(4+3*x*y),
         2*x-3*x*x*y-x**3*z]
    JC = sp.Matrix(C).jacobian([x,y,z])
    zero("three_variable_control",JC.det()+2,"Jacobian -2")
    points = [(0,0,-sp.Rational(1,4)),
              (1,-sp.Rational(3,2),sp.Rational(13,2)),
              (-1,sp.Rational(3,2),sp.Rational(13,2))]
    for number, point in enumerate(points):
        for i, value in enumerate(compose(C,[x,y,z],point)):
            zero("three_variable_control",value-[-sp.Rational(1,4),0,0][i],f"collision {number}:{i}")
    frame = JC.adjugate().applyfunc(lambda q:sp.expand(-q/2))
    for i in range(3):
        for j in range(3):
            zero("three_variable_control",sum(frame[k,i]*sp.diff(C[j],[x,y,z][k]) for k in range(3))-int(i==j),f"frame {i}:{j}")

    # Exact p-th powers of the polynomial inverse frame, modulo 3 and 5.
    # The all-prime argument is in the note; these are regression examples.
    for prime in [3,5]:
        field = sp.GF(prime)
        def modpoly(expr: sp.Expr) -> sp.Poly:
            qpoly = sp.Poly(sp.expand(expr), x,y,z,domain=sp.QQ)
            return sp.Poly.from_dict({power:(int(coefficient.p)*pow(int(coefficient.q),-1,prime))%prime
                                     for power,coefficient in qpoly.terms()},(x,y,z),domain=field)
        vectors = [[modpoly(frame[k,i]) for k in range(3)] for i in range(3)]
        for i, vector in enumerate(vectors):
            for j, coordinate in enumerate([x,y,z]):
                value = modpoly(coordinate)
                for _ in range(prime):
                    value = sum((vector[k]*value.diff(k) for k in range(3)),modpoly(sp.Integer(0)))
                check("automatic_p_curvature",value.is_zero,f"p={prime}, D_{i}^{prime}({j})")

    # Selected-divisor regularity cannot be promoted to global regularity.
    P,Q = z,t*t*z+t
    J = sp.diff(P,t)*sp.diff(Q,z)-sp.diff(P,z)*sp.diff(Q,t)
    Hr = r*t*t+t-s
    zero("incidence_local_control",Hr.subs({r:P,s:Q}),"minimal equation identity")
    Dr,Ds = sp.diff(Q,z)/J,-sp.diff(P,z)/J
    HT = 2*P*t+1
    zero("incidence_local_control",t*t+Dr*HT,"r derivative identity")
    zero("incidence_local_control",-1+Ds*HT,"s derivative identity")
    zero("incidence_local_control",J.subs(z,0)+1,"regular above selected divisor")
    zero("incidence_local_control",J.subs({t:1,z:-sp.Rational(1,2)}),"critical divisor elsewhere")
    zero("incidence_local_control",(r+w-s*w*w).subs(r,-w+s*w*w),"missing projective root")
    missing_Dr = Dr.subs({z:-w+s*w*w,t:1/w},simultaneous=True)
    zero("incidence_local_control",sp.limit(w*w*missing_Dr,w,0)-1,"missing-root pole order two")

    # Ruled-pencil lemma fixture: inverse derivatives of t are polynomial,
    # although the full map is not Keller. The coordinate t already descends.
    p=t**3+2*t
    q=2*p-3*t+5
    h=t*t+1
    P,Q=p+z*h,q+2*z*h
    J=sp.expand(sp.diff(P,t)*sp.diff(Q,z)-sp.diff(P,z)*sp.diff(Q,t))
    zero("ruled_pencil",J-3*h,"factorization of Jacobian")
    zero("ruled_pencil",sp.diff(P,z)/J-sp.Rational(1,3),"first inverse coefficient")
    zero("ruled_pencil",sp.diff(Q,z)/J-sp.Rational(2,3),"second inverse coefficient")
    zero("ruled_pencil",(2*P-Q+5)/3-t,"polynomial descent")

    # A constant determinant supplies no uniform inverse-Levi bound.
    v=sp.symbols("v",real=True)
    M=sp.Matrix([[1,0],[v,1]])
    gram=M.T*M
    zero("levi_control",gram.det()-1,"unit determinant")
    zero("levi_control",sp.trace(gram)-(2+v*v),"unbounded trace")
    # det=1 and trace -> infinity force the smaller positive eigenvalue -> 0.

    # Hénon maps must survive any legitimate degree-one boundary argument.
    for degree in [2,3,5]:
        Hmap=[y,y**degree-x]
        Hinv=[x**degree-y,x]
        zero("henon_control",sp.Matrix(Hmap).jacobian([x,y]).det()-1,f"J degree {degree}")
        for side,result in (("FG",compose(Hmap,[x,y],Hinv)),("GF",compose(Hinv,[x,y],Hmap))):
            for i,coordinate in enumerate([x,y]):
                zero("henon_control",result[i]-coordinate,f"degree {degree}:{side}:{i}")
    for lam in [2,3,5]:
        for pole in [1,2,4]:
            kappa=sp.Rational(3,2)
            germ=sp.Matrix([z**lam,kappa/lam*z**((lam-1)*pole)*w+z+z*z])
            pullback=sp.factor(germ.jacobian([z,w]).det()*germ[0]**(-pole-1))
            zero("infinity_volume_germ",pullback-kappa*z**(-pole-1),f"lambda={lam}, r={pole}")

    # Divisorial saturation and exact residue scaling are locally compatible
    # with ramification > 1; global plane geometry is still essential.
    for ramification in [2,3,5]:
        local=sp.Matrix([z**ramification,w/sp.Integer(ramification)])
        zero("divisorial_log_volume",local.jacobian([z,w]).det()/local[0]-1/z,
             f"total ramification {ramification} preserves dz/z wedge dw")

    report = {
        "status":"PASS",
        "scope":"Exact regression and universal quadratic coefficient checks; not a proof of unrestricted JC2.",
        "sympy_version":sp.__version__,
        "assertions":sum(COUNTS.values()),
        "groups":COUNTS,
        "source_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "not_checked":"The all-degree ideal membership, the global incidence lemma, and the global dynamical boundary exclusion remain open. No independent review or formal kernel ran.",
    }
    print(json.dumps(report,indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
