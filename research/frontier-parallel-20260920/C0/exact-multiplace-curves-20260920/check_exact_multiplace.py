#!/usr/bin/env python3
"""Finite author controls for the written all-degree curve theorems.

This is not an independent review, a geometric irreducibility oracle,
a repository gate, or a proof of JC2. The proof of genus/boundary
completeness is in the accompanying notes, not inferred from this script.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
from pathlib import Path

import sympy as s


def checked_m(text: str) -> int:
    m = int(text)
    if m < 3 or m % 2 == 0:
        raise argparse.ArgumentTypeError("m must be an odd integer at least 3")
    return m


def run_case(m: int) -> dict:
    checked_m(str(m))
    x, y, t, c = s.symbols("x y t c")
    a = x * (x*x - 1)
    F = x**(m+2) * (x*x-1)**(m-1) * y**m
    H = x*y*(m+2-m*x*x)/2
    P = x*(F-1)
    B = (3*m+1)*x*x-(m+3)
    R = x**(m+1)*(x*x-1)**(m-3)*y**(m+1)*B**2/m
    Q = -a*y/(2*F)
    names: list[str] = []

    def zero(expr, name: str) -> None:
        if s.cancel(expr) != 0:
            raise AssertionError(f"m={m}: {name}")
        names.append(name)

    def true(condition: bool, name: str) -> None:
        if not condition:
            raise AssertionError(f"m={m}: {name}")
        names.append(name)

    def J(f, g):
        return s.diff(f, x)*s.diff(g, y)-s.diff(f, y)*s.diff(g, x)

    Fx, Fy = s.diff(F, x), s.diff(F, y)
    Px, Py = s.diff(P, x), s.diff(P, y)
    zero(2*F*s.diff(H, x)+a*y*Fx, "primitive_dx")
    zero(2*F*(s.diff(H, y)-x)+a*y*Fy, "primitive_dy")
    zero(J(F, H)-x*Fx, "xdy_Jacobian_certificate")
    zero(J(x*y-H, F)-y*Fy, "ydx_Jacobian_certificate")
    zero(J(F, Q)-1, "rational_mate_Jacobian")
    zero(Q+1/(2*x**(m+1)*(x*x-1)**(m-2)*y**(m-1)),
         "rational_mate_poles")
    zero(a*Fx+(s.Rational(2,m)-s.diff(a,x))*y*Fy,
         "constant_divergence_first_integral")
    zero(x*x*(a*y)**m-c*(x*x-1)-(x*x-1)*(F-c),
         "normalization_equation")
    zero(x**3*(a*y)**(m-1)*y-F, "inverse_y_identity")
    zero(x*x*(a*y)**m-F*(x*x-1), "inverse_v_identity")
    zero(Px+1-x**(m+2)*(x*x-1)**(m-2)*y**m*B,
         "submersion_derivative")
    zero((Px+1)**2-R*Py, "gradient_square_identity")
    zero(R*Py-(Px+2)*Px-1, "gradient_Bezout_unit")
    zero(P-1-(x+1)*(x**(m+3)*(x-1)**(m-1)*(x+1)**(m-2)*y**m-1),
         "positive_special_fibre_factorization")
    zero(P+1-(x-1)*(x**(m+3)*(x-1)**(m-2)*(x+1)**(m-1)*y**m-1),
         "negative_special_fibre_factorization")

    Rt = (x+t)/(x**(m+3)*(x*x-1)**(m-1))
    b = 1/(m*(x+t))-s.Rational(m+3,m)/x-s.Rational(m-1,m)*(1/(x-1)+1/(x+1))
    zero(s.diff(Rt,x)/(m*Rt)-b, "generic_primitive_ODE")
    for p, expected in ((-t,s.Rational(1,m)), (0,-s.Rational(m+3,m)),
                        (1,-s.Rational(m-1,m)),(-1,-s.Rational(m-1,m))):
        zero(s.cancel((x-p)*b).subs(x,p)-expected, f"ODE_residue_{p}")
    zero(s.limit(x*b,x,s.oo)+3, "ODE_infinity_coefficient")
    zero(s.diff(a,x)+b.subs(t,1)*a-(3-x)/m, "positive_special_ODE")
    zero(s.diff(a,x)+b.subs(t,-1)*a-(3+x)/m, "negative_special_ODE")

    d0 = math.gcd(m,3)
    g_exact, punctures_exact = (m-1)//2, m+3
    g_generic, punctures_generic = m-(d0+1)//2, m+d0+2
    g_special = (m-d0)//2
    true(2*g_exact-2 == -4+(m+1), "exact_RH_arithmetic")
    true(2*g_generic-2 == -2*m+(m-1)+(m-d0)+2*(m-1),
         "generic_Kummer_RH_arithmetic")
    true(2*g_special-2 == -2*m+(m-d0)+2*(m-1),
         "special_Kummer_RH_arithmetic")
    true(2-2*g_generic-punctures_generic == 1-3*m,
         "generic_Euler_arithmetic")
    true(1+(2-2*g_exact-punctures_exact) == 1-2*m,
         "zero_fibre_Euler_arithmetic")
    true(1+(2-2*g_special-punctures_generic) == 1-2*m,
         "other_special_Euler_arithmetic")
    true((1-3*m)+3*m == 1, "whole_plane_Euler_arithmetic")

    # Negative controls: these changed formulas must NOT certify the claim.
    true(s.cancel(2*F*(s.diff(H+y,y)-x)+a*y*Fy) != 0,
         "mutation_primitive_plus_y_rejected")
    true(s.cancel(2*F*(s.diff(H+y,y)-x)+a*y*Fy-2*F) == 0,
         "mutation_defect_exactly_2F")
    true(s.cancel(J(F,-Q)-1) != 0, "mutation_mate_sign_rejected")
    true(s.cancel(R*Py-(Px+1)*Px-1) != 0,
         "mutation_Bezout_coefficient_rejected")

    return {"m":m,"exact_curve_genus":g_exact,
            "exact_curve_punctures":punctures_exact,
            "generic_submersion_fibre_genus":g_generic,
            "generic_submersion_fibre_punctures":punctures_generic,
            "assertion_count":len(names),"checks":names}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--m", nargs="+", type=checked_m, default=[3,5,7,9])
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    records = [run_case(m) for m in args.m]
    rejected = []
    for invalid in (0,1,2,4,-3):
        try:
            checked_m(str(invalid))
        except argparse.ArgumentTypeError:
            rejected.append(invalid)
        else:
            raise AssertionError(f"invalid contract accepted: m={invalid}")
    result = {
        "status":"PASS",
        "evidence_class":"AUTHOR-EXECUTION-ONLY; independent review pending",
        "scope":"finite exact identities, rational ODE coefficients, and RH arithmetic; not geometric coverage or an all-degree computer proof",
        "python_version":platform.python_version(),
        "sympy_version":s.__version__,
        "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "total_assertions":sum(r["assertion_count"] for r in records)+len(rejected),
        "out_of_contract_parameters_rejected":rejected,
        "records":records,
    }
    text = json.dumps(result,indent=2)+"\n"
    if args.output:
        args.output.write_text(text,encoding="utf-8")
    print(text,end="")


if __name__ == "__main__":
    main()
