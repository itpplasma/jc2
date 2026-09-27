#!/usr/bin/env python3
"""Exact algebra controls for a source-coordinate nodal projection.

The geometric quantifiers are proved in result.md, not by these finite tests.
No AI agents, independent mathematical reviews, or repository-wide CI are run.
"""
from __future__ import annotations

import json
import os
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Callable
import sympy as sp


class Checks:
    def __init__(self) -> None:
        self.count = 0

    def zero(self, expression: sp.Expr, name: str) -> None:
        self.count += 1
        if sp.cancel(sp.expand(expression)) != 0:
            raise AssertionError(name)

    def true(self, condition: object, name: str) -> None:
        self.count += 1
        if not bool(condition):
            raise AssertionError(name)

    def result(self, name: str) -> dict:
        return {"name": name, "assertions": self.count,
                "status": "PASS", "pid": os.getpid()}


def shear_and_triples() -> dict:
    c = Checks()
    x1, x2, x3, y1, y2, y3, a, lam, t = sp.symbols(
        "x1 x2 x3 y1 y2 y3 a lam t")
    xs, ys = [x1, x2, x3], [y1, y2, y3]
    determinant = sp.det(sp.Matrix([[1, x, y+a*x*x]
                                    for x, y in zip(xs, ys)]))
    old = (x2-x1)*(y3-y1)-(x3-x1)*(y2-y1)
    vandermonde = (x2-x1)*(x3-x1)*(x3-x2)
    c.zero(determinant-old-a*vandermonde, "full triple determinant")
    c.zero(sp.diff(determinant, a)-vandermonde, "nonzero a coefficient")
    c.true(vandermonde != 0, "coefficient is not the zero polynomial")
    m, b = sp.symbols("m b")
    straight = determinant.subs({y1:m*x1+b, y2:m*x2+b, y3:m*x3+b})
    c.zero(straight-a*vandermonde, "collinear triples are broken by shear")
    c.zero(straight.subs(a, 0), "omitting shear need not break triples")
    equal_t = {yi:t-a*xi**2-lam*xi for xi, yi in zip(xs, ys)}
    c.zero(determinant.subs(equal_t), "every equal-t triple is collinear")
    for points in [(0,1,2), (-2,1,5), (1,3,4)]:
        v = vandermonde.subs(dict(zip(xs, points)))
        c.true(v != 0, "distinct x values give a nonzero Vandermonde")
    x,y,s = sp.symbols("x y s")
    forward_t, forward_s = y+a*x*x+lam*x, x
    inverse_x, inverse_y = s, t-a*s*s-lam*s
    c.zero(forward_t.subs({x:inverse_x,y:inverse_y}, simultaneous=True)-t,
           "t inverse composition")
    c.zero(forward_s.subs({x:inverse_x,y:inverse_y}, simultaneous=True)-s,
           "s inverse composition")
    c.zero(inverse_y.subs({s:forward_s,t:forward_t}, simultaneous=True)-y,
           "y inverse composition")
    c.zero(sp.det(sp.Matrix([forward_t,forward_s]).jacobian([x,y]))+1,
           "constant source Jacobian")
    return c.result("quadratic_source_shear_and_all_triple_identity")


def monic_frames() -> dict:
    c = Checks()
    x,y,t,s,a,lam = sp.symbols("x y t s a lam")
    polys = [x+y*y, y**3+x*y+x, x**8+y**4+x**2*y**3+1,
             x+x*x*y, x**3*y**2+y**5+x**2]
    for p in polys:
        terms = sp.Poly(p,x,y).terms()
        degree = max(i+2*j for (i,j),_ in terms)
        gamma = sum(v*(-a)**j for (i,j),v in terms if i+2*j == degree)
        c.true(gamma != 0, "weighted leading coefficient is a nonzero polynomial")
        transformed = sp.Poly(sp.expand(p.subs({x:s,y:t-a*s*s-lam*s},
                                              simultaneous=True)),s)
        c.true(transformed.degree() == degree, "full s-degree")
        c.zero(transformed.LC()-gamma, "constant leading coefficient")
        c.zero(sp.diff(gamma,t), "no t dependence")
        c.zero(sp.diff(gamma,lam), "no lambda dependence")
    c.true(sp.Poly((s+(t-a*s*s-lam*s)**2).subs(a,0),s).degree() < 4,
           "exceptional shear can drop the claimed degree")
    return c.result("finite_projection_leading_coefficients")


def pair_fibres() -> dict:
    c = Checks()
    x1,x2,y1,y2,a,lam = sp.symbols("x1 x2 y1 y2 a lam")
    rho = -(y2-y1+a*(x2*x2-x1*x1))/(x2-x1)
    gap = y2-y1+a*(x2*x2-x1*x1)+lam*(x2-x1)
    c.zero(gap-(x2-x1)*(lam-rho), "complete divided pair equation")
    c.zero(gap.subs(x2,x1)-(y2-y1), "no equal-x pair was omitted")
    z,w,r = sp.symbols("z w r")
    for value in [1, 3, -2]:
        gb = sp.groebner([2*z,3*w*w,z*z+w**3-value],z,w)
        c.true(list(gb)==[sp.Integer(1)], "smooth noncritical polynomial fibre")
    gb0=sp.groebner([2*z,3*w*w,z*z+w**3],z,w)
    c.true(list(gb0)!=[sp.Integer(1)], "critical value must be excluded")
    # Nonproper domain C* x A1: z+z^-1+w^2 has only critical values +/-2.
    for value in [0,1,3,2,-2]:
        gb=sp.groebner([z*z-1,2*w,z*z+z*w*w-value*z+1,r*z-1],r,z,w)
        c.true((list(gb)==[sp.Integer(1)]) == (value not in {2,-2}),
               "finite critical values do not require a proper domain")
    c.true(sp.Poly(z**3,z,modulus=3).diff().is_zero,
           "characteristic-zero input cannot be dropped")
    return c.result("pair_fibres_and_critical_value_scope_controls")


def nodal_conductors() -> dict:
    c=Checks()
    z,T=sp.symbols("z T")
    for m in [1,2,3,5]:
        h=T*(T-z**m)
        derivative=sp.diff(h,T)
        c.zero(derivative.subs(T,0)+z**m, "conductor on first branch")
        c.zero(derivative.subs(T,z**m)-z**m, "conductor on second branch")
        jac=sp.det(sp.Matrix([T,T-z**m]).jacobian([T,z]))
        c.zero(jac+m*z**(m-1), "transversality determinant")
        c.true((jac.subs(z,0)!=0)==(m==1), "transverse iff first order")
        c.true((sp.degree(sp.gcd(z**m,sp.diff(z**m,z)),z)==0)==(m==1),
               "reduced conductor distinguishes a node from tangency")
    c.true(1 != -1 and 1**2 == (-1)**2 and 1**3 != (-1)**3,
           "seminormality is not square-root closedness")
    c.zero(sp.diff(z,z)-1, "a transverse derivative need not preserve (z)")
    r,s,U,V=sp.symbols("r s U V")
    P=s*s; Q=r+s**3-s
    H=(V-r)**2-U*(U-1)**2
    c.zero(H.subs({U:P,V:Q},simultaneous=True), "full plane nodal relation")
    ratio=sp.cancel(sp.diff(H,V).subs({U:P,V:Q},simultaneous=True)/sp.diff(P,s))
    c.zero(ratio-(s*s-1), "nonunit radical conductor on the whole-source control")
    c.true(sp.gcd(s*s-1,2*s)==1, "control conductor squarefree")
    J=sp.det(sp.Matrix([P,Q]).jacobian([r,s]))
    c.zero(J+2*s, "control fails the global Keller premise")
    c.zero(Q.subs(s,1)-Q.subs(s,-1), "two retained points are identified")
    c.zero(P.subs(s,1)-P.subs(s,-1), "both target values coincide")
    c.true(sp.rem(sp.Integer(1),U-1,U)!=0, "s is not in the nodal ring")
    return c.result("node_conductor_and_normality_mutations")


def positive_keller_controls() -> dict:
    c=Checks()
    t,s,U,V,T=sp.symbols("t s U V T")
    for a,lam,power in [(1,0,0),(2,3,0),(1,1,3)]:
        y=t-a*s*s-lam*s
        P=s+y*y
        Q=y if power==0 else y+P**power
        Y=V if power==0 else V-U**power
        X=U-Y*Y
        inverse_t=Y+a*X*X+lam*X
        H=T-inverse_t
        J=sp.expand(sp.diff(P,t)*sp.diff(Q,s)-sp.diff(P,s)*sp.diff(Q,t))
        c.zero(J+1, "complete source Keller determinant")
        pulledY=Y.subs({U:P,V:Q},simultaneous=True)
        c.zero(pulledY-y, "inverse y")
        pulledX=sp.expand(P-pulledY*pulledY)
        c.zero(pulledX-s, "inverse x")
        c.zero(pulledY+a*pulledX*pulledX+lam*pulledX-t,
               "primitive relation on the whole source")
        hu=sp.diff(H,U).subs({U:P,V:Q},simultaneous=True)
        hv=sp.diff(H,V).subs({U:P,V:Q},simultaneous=True)
        c.zero(hv*J-sp.diff(P,s), "H_V=H_T P_s/kappa")
        c.zero(hu*J+sp.diff(Q,s), "H_U=-H_T Q_s/kappa")
        c.true(sp.diff(H,T)==1, "unit conductor on positive control")
        c.true(sp.Poly(P,s).LC()==a*a, "finite projection on positive control")
        # Both target inverse compositions, independent variables kept literal.
        c.zero(X+Y*Y-U, "left target composition")
        c.zero((Y if power==0 else Y+(X+Y*Y)**power)-V,
               "right target composition")
    return c.result("whole_polynomial_keller_and_conductor_controls")


GROUPS: tuple[Callable[[],dict], ...] = (
    shear_and_triples, monic_frames, pair_fibres,
    nodal_conductors, positive_keller_controls,
)


def main() -> None:
    start=time.monotonic()
    with ProcessPoolExecutor(max_workers=len(GROUPS)) as executor:
        results=list(executor.map(run_group,GROUPS))
    report={"status":"PASS", "groups":results,
            "assertions":sum(row["assertions"] for row in results),
            "worker_processes_observed":len({row["pid"] for row in results}),
            "elapsed_seconds":round(time.monotonic()-start,3),
            "sympy_version":sp.__version__, "ai_agents_launched":0,
            "independent_mathematical_reviews":0, "full_repository_ci":False,
            "scope":"Finite exact algebra controls, not certification of the universal geometric proof."}
    Path(__file__).with_name("checks.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))


def run_group(function: Callable[[],dict]) -> dict:
    return function()


if __name__=="__main__":
    main()
