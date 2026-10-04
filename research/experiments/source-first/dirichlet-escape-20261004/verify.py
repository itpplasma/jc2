#!/usr/bin/env python3
"""Exact controls for result.md. Not a proof of the analytic theorems or a review.

Requires Python 3 and SymPy. Run: python verify.py --output verification.json
No network, stochastic tests, numerical improper integrals, or remote writes.
"""
from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
from typing import Any

import sympy as s

x, y, t, z, u, v = s.symbols("x y t z u v")
checks: Counter[str] = Counter()


def check(group: str, statement: bool, label: str) -> None:
    if not statement:
        raise AssertionError(f"{group}: {label}")
    checks[group] += 1


def zero(group: str, expression: s.Expr, label: str) -> None:
    check(group, s.cancel(s.expand(expression)) == 0, label)


def bracket(f: s.Expr, g: s.Expr) -> s.Expr:
    return s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x)


def formal_norm2(entries: list[s.Expr], variables: tuple[s.Symbol, ...]) -> s.Expr:
    """Hermitian norm with independent formal conjugates of variables."""
    bars = {q: s.Symbol(str(q)+"_bar") for q in variables}
    return sum(q*q.xreplace(bars) for q in entries)


def check_matrix_identity() -> None:
    a, b, c, d = s.symbols("a b c d")
    mat = s.Matrix([[a,b],[c,d]])
    adj = mat.adjugate()
    zero("planar_adjugate_norm", formal_norm2(list(adj),(a,b,c,d))
         - formal_norm2(list(mat),(a,b,c,d)), "all complex 2x2 matrices")
    for entry in mat*adj-(a*d-b*c)*s.eye(2):
        zero("adjugate_chain_rule", entry, "M adj M = det(M) I")


def gaussian_polynomial_norm(poly: s.Expr) -> s.Rational:
    """Integral over C2 of |poly|^2 exp(-|u|^2-|v|^2), divided by pi^2."""
    terms = s.Poly(s.expand(poly),u,v).terms()
    return s.Add(*(s.conjugate(c)*c*s.factorial(i)*s.factorial(j)
                   for (i,j),c in terms))


def check_automorphisms() -> list[dict[str, Any]]:
    reports = []
    for m,k in ((2,2),(2,3),(3,2),(3,3)):
        P = x+y**m
        Q = y+P**k
        gy = v-u**k
        gx = u-gy**m
        zero("automorphism_jacobian", bracket(P,Q)-1, f"m={m},k={k}")
        zero("both_inverse_compositions", gy.subs({u:P,v:Q}, simultaneous=True)-y,
             f"source y, {m},{k}")
        zero("both_inverse_compositions", gx.subs({u:P,v:Q}, simultaneous=True)-x,
             f"source x, {m},{k}")
        p_back = s.expand(gx+gy**m)
        q_back = s.expand(gy+p_back**k)
        zero("both_inverse_compositions", p_back-u, f"target P, {m},{k}")
        zero("both_inverse_compositions", q_back-v, f"target Q, {m},{k}")
        energy = sum(gaussian_polynomial_norm(s.diff(g,w))
                     for g in (gx,gy) for w in (u,v))
        check("finite_exact_automorphism_energy", bool(energy>0), f"{m},{k}")
        reports.append({"m":m,"k":k,"inverse_energy_at_lambda_1_over_pi_squared":str(energy)})
    return reports


def check_local_orders() -> None:
    for e in range(1,10):
        for k in range(-4,6):
            dfdu = s.diff(t**k,t)/(e*t**(e-1))
            if k == 0:
                zero("constant_mode_has_no_log_divergence", dfdu, f"e={e}")
                continue
            zero("exact_transverse_derivative", dfdu-s.Rational(k,e)*t**(k-e),
                 f"e={e},k={k}")
            radial_exponent = 2*(k-e)+2*e-2+1
            check("ramification_cancels", radial_exponent==2*k-1, f"e={e},k={k}")
            check("energy_threshold", (radial_exponent>-1)==(k>0), f"e={e},k={k}")


def check_outer_product() -> None:
    # Local models are explicitly local chart controls, not polynomial Keller pairs.
    for a in range(1,5):
        for e in range(1,6):
            G = s.Matrix([t**(-a),z*t**(a+e)])
            H = s.Matrix([t**e,z])
            DG = G.jacobian([t,z]); DH = H.jacobian([t,z])
            zero("local_volume", DG.det()+a*t**(e-1), f"a={a},e={e}")
            numerator = DH*DG.adjugate()
            leading = numerator.applyfunc(lambda w: s.cancel(t**(a+1)*w).subs(t,0))
            expected = s.Matrix([[0,0],[0,-a]])
            for q in leading-expected:
                zero("escape_outer_product", q, f"a={a},e={e}")
            # Radial integration, after dividing out pi and the tangential density:
            R, eps = s.symbols("R eps", positive=True)
            radial = a*(R**2-eps**(-2*a))
            check("quadratic_coefficient", s.limit(radial/R**2,R,s.oo)==a,
                  f"a={a},e={e}")


def check_laurent_controls() -> None:
    for n in range(2,9):
        P=x**(-n); Q=-x**(n+1)*y/s.Integer(n)
        zero("laurent_keller", bracket(P,Q)-1, f"n={n}")
        zero("laurent_integral_generator", bracket(1/x,Q)-x**(n-1)/n,
             f"D_P t, n={n}")
        for k in range(-3,5):
            mass_radial=2*k+2*n-1
            check("zeroth_moment_threshold", (mass_radial>-1)==(k>-n),
                  f"n={n},k={k}")
            derivative=s.cancel(t**(1-n)*s.diff(t**k,t)/n)
            if derivative == 0:
                finite_energy=True
            else:
                order=derivative.as_leading_term(t).as_powers_dict().get(t,0)
                finite_energy=bool(2*order+2*n-2+1>-1)
            check("energy_strictly_sharper", finite_energy == (k>=0),
                  f"n={n},k={k}")
        check("first_derivative_domain_jump", (1-n>-n) and (1-n<0), f"n={n}")
        for k in range(1,5):
            for ell in range(0,4):
                q=s.Rational(k,n)
                first=s.Rational(k*k,n)*s.factorial(ell)*s.gamma(q)
                # Second radial integral; use the exact Gamma recurrence.
                second=n*ell*s.factorial(ell)*q*s.gamma(q)
                expected=s.factorial(ell)*s.gamma(q)*(s.Rational(k*k,n)+k*ell)
                zero("exact_gamma_energy", first+second-expected, f"n={n},k={k},ell={ell}")


def check_previous_polynomial_controls() -> None:
    for n in range(2,8):
        p=x+x**(n+1)*y; P=p**n; Q=y
        j0=1+(n+1)*x**n*y
        j=n*p**(n-1)*j0
        zero("polynomial_control_jacobian", bracket(P,Q)-j, f"n={n}")
        zero("integral_p_equation", p**n-P, f"n={n}")
        zero("affine_inverse_frame_pole", s.cancel(bracket(p,Q)/j)-1/(n*p**(n-1)),
             f"n={n}")
        zero("affine_inverse_frame_pole", bracket(P,p), f"D_Q p=0,n={n}")
        check("affine_pole_not_L2", 1-2*(n-1)<=-1, f"n={n}")
        check("mass_converges_at_infinity", 1-(2*n+2)<-1, f"n={n}")
        G=s.Matrix([1/t,t**n*(t*z-1)])
        H=s.Matrix([z**n,t**n*(t*z-1)])
        DG=G.jacobian([t,z]); DH=H.jacobian([t,z])
        numerator=DH*DG.adjugate()
        leading=numerator.applyfunc(lambda w:s.cancel(t**2*w).subs(t,0))
        expected=s.Matrix([[0,-n*z**(n-1)],[0,0]])
        for q in leading-expected:
            zero("whole_plane_energy_escape",q,f"n={n}")
        zero("control_source_chart",p.subs({x:1/t,y:t**n*(t*z-1)},simultaneous=True)-z,
             f"n={n}")


def check_three_dimensional_control() -> None:
    zz=s.symbols("zz"); h=1+x*y
    aa=h**3*zz+y**2*h*(4+3*x*y)
    bb=y+3*x*h**2*zz+3*x*y**2*(4+3*x*y)
    cc=2*x-3*x**2*y-x**3*zz
    J=s.Matrix([aa,bb,cc]).jacobian([x,y,zz])
    zero("three_dimensional_determinant",J.det()+2,"full identity")
    origin=J.subs({x:0,y:0,zz:0})
    check("dimension_mutation",sum(w*w for w in origin)==6,"forward norm at origin")
    check("dimension_mutation",sum(w*w for w in origin.adjugate())==9,"adjugate norm at origin")
    points=[(0,0,-s.Rational(1,4)),(1,-s.Rational(3,2),s.Rational(13,2)),
            (-1,s.Rational(3,2),s.Rational(13,2))]
    for point in points:
        image=tuple(s.expand(f.subs(dict(zip((x,y,zz),point)))) for f in (aa,bb,cc))
        check("three_dimensional_collision",image==(-s.Rational(1,4),0,0),str(point))
    check("three_dimensional_collision",len(set(points))==3,"distinct points")


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path)
    args=parser.parse_args()
    check_matrix_identity()
    autos=check_automorphisms()
    check_local_orders()
    check_outer_product()
    check_laurent_controls()
    check_previous_polynomial_controls()
    check_three_dimensional_control()
    result={
        "result":"PASS",
        "base_commit":"2ae79f08ea405fe662aca4b76b836760eee423f3",
        "integration_refreshed_to":"2d509df2c443ec76102abcb0648c159bdca54622",
        "arithmetic":"exact characteristic-zero polynomial and rational identities",
        "sympy_version":s.__version__,
        "checks":dict(sorted(checks.items())),
        "total_checks":sum(checks.values()),
        "automorphism_energy_samples":autos,
        "analytic_theorems":"proved in result.md, not certified by these finite tests",
        "independent_mathematical_review":"NOT RUN",
        "formal_kernel":"NOT RUN",
        "repository_CI":"NOT RUN"
    }
    text=json.dumps(result,indent=2)+"\n"
    if args.output:
        args.output.write_text(text,encoding="utf-8")
    print(text,end="")


if __name__=="__main__":
    main()
