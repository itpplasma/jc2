#!/usr/bin/env python3
"""Exact controls for the transverse residue-image theorem and moment action.

The proofs, not these bounded checks, establish the unbounded statements.
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import sympy as sp

COUNTS: dict[str, int] = {}


def check(section: str, condition: bool) -> None:
    if not condition:
        raise AssertionError(f"failed: {section}")
    COUNTS[section] = COUNTS.get(section, 0) + 1


def zero(section: str, expr: sp.Expr) -> None:
    check(section, sp.cancel(expr) == 0)


def derivative_exponent(power: int, e: int, order: int) -> tuple[int, Fraction]:
    coefficient = Fraction(1)
    for j in range(order):
        coefficient *= Fraction(power, e) - j
    return power - e * order, coefficient


def main() -> None:
    z, s, p = sp.symbols("z s p")
    # Differential saturation of t^m N, t=s^e. Compare exact derivatives
    # with all monomial exponents in the proposed completed lattice.
    for e in range(1, 9):
        for multiplicity in range(5):
            for depth in range(5):
                max_order = multiplicity + depth
                generated: set[int] = set()
                for a in range(e):
                    for order in range(max_order + 1):
                        power, coeff = derivative_exponent(e*multiplicity+a, e, order)
                        if coeff:
                            for shift in range(16):
                                generated.add(power + e*shift)
                targets = {e*i for i in range(5)}
                targets.update(a + e*i for a in range(1,e) for i in range(-depth,5))
                check("shifted_lattice_inclusion", targets.issubset(generated))
                check("no_negative_integral_mode", all(n >= 0 or n % e != 0 for n in generated))
                for a in range(e):
                    power = e*multiplicity+a
                    oracle = s**power
                    for order in range(max_order + 1):
                        target_power, coefficient = derivative_exponent(power,e,order)
                        zero("differentiation_oracle", oracle-sp.Rational(coefficient.numerator, coefficient.denominator)*s**target_power)
                        oracle = sp.diff(oracle,s)/(e*s**(e-1))

    # On p=z^e the residue lattice has every nonintegral ladder, with D onto.
    for e in range(1,10):
        for exponent in range(-25,26):
            allowed = exponent >= 0 or exponent % e != 0
            if allowed:
                check("surjective_lattice_primitive", exponent+e != 0)
                primitive = sp.Rational(e,exponent+e)*z**(exponent+e)
                zero("surjective_lattice_primitive", sp.diff(primitive,z)/(e*z**(e-1))-z**exponent)
            else:
                # Some polynomial multiple creates a nonzero residue over p=0.
                j = -exponent//e - 1
                zero("integral_pole_obstruction", sp.residue(z**(e*j+exponent)*e*z**(e-1),z,0)-e)
        for depth in range(8):
            exponents = {a-e*j for a in range(1,e) for j in range(1,depth+1)}
            check("exact_growth", len(exponents) == depth*(e-1))

    # A hypothetical finite-p pole of the boundary q-value is excluded
    # by the powers of ONE native simple-pole representative.
    for e in range(1,9):
        for multiplicity in range(5):
            for pole in range(1,7):
                power = e*(multiplicity+1)
                valuation = e*multiplicity-power*pole
                check("boundary_pole_exclusion", valuation < 0 and valuation % e == 0)
                # Independent residue oracle after a polynomial p multiplier.
                j = -valuation//e-1
                monomial = z**(e*multiplicity)*(z**(-pole))**power
                zero("boundary_pole_residue_oracle", sp.residue(z**(e*j)*monomial*e*z**(e-1),z,0)-e)

    # Individual integral-character moments, without aggregating places.
    for e in range(1,6):
        q0 = p**3+p
        dq0 = sp.diff(q0,p)
        f = sum((p**2+(j+20)*p+1)*s**j for j in range(-4*e,3))
        Dq = lambda h: sp.diff(h,s)/(e*s**(e-1))
        Dp = lambda h: sp.diff(h,p)-dq0*Dq(h)
        moment = lambda h, j: e*sp.expand(h).coeff(s,-e*(j+1))
        for j in range(6):
            lower = 0 if j == 0 else moment(f,j-1)
            zero("moment_Dq", moment(Dq(f),j)+j*lower)
            zero("moment_Dp", moment(Dp(f),j)-sp.diff(moment(f,j),p)-j*dq0*lower)
            zero("moment_Q", moment((q0+s**e)*f,j)-q0*moment(f,j)-moment(f,j+1))
        zero("commuting_moment_frame", Dp(Dq(f))-Dq(Dp(f)))
        # Native derivative iterations can create arbitrarily deep new jets.
        simple = p/(e*s**e)
        for r in range(5):
            zero("highest_transverse_moment", moment(simple,r)-sp.factorial(r)*dq0**r*p)
            simple = Dp(simple)

    # Constructive native preimage for the transverse connection, not a
    # coherence assumption: f=Dp(P_x integral_x f)+Dq(Q_x integral_x f).
    x, y = sp.symbols("x y")
    for n in range(1,5):
        for k in range(1,3):
            P = x+y**n
            Q = y+P**k
            Dp = lambda h: sp.diff(Q,y)*sp.diff(h,x)-sp.diff(Q,x)*sp.diff(h,y)
            Dq = lambda h: -sp.diff(P,y)*sp.diff(h,x)+sp.diff(P,x)*sp.diff(h,y)
            for i in range(3):
                for j in range(3):
                    f = x**i*y**j
                    H = x**(i+1)*y**j/sp.Integer(i+1)
                    zero("native_transverse_preimage", Dp(sp.diff(P,x)*H)+Dq(sp.diff(Q,x)*H)-f)
    P, Q, H = x**2+y, x+y**2, x
    J = sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)
    Dp = lambda h: (sp.diff(Q,y)*sp.diff(h,x)-sp.diff(Q,x)*sp.diff(h,y))/J
    Dq = lambda h: (-sp.diff(P,y)*sp.diff(h,x)+sp.diff(P,x)*sp.diff(h,y))/J
    residual = Dp(sp.diff(P,x)*H)+Dq(sp.diff(Q,x)*H)-sp.diff(H,x)
    zero("nonconstant_J_guard", residual-sp.diff(J,x)*H/J)
    check("nonconstant_J_guard", sp.cancel(residual) != 0)

    # Two infinity points are a real obstruction to transverse surjectivity.
    p_z = z+1/z
    a = z/(z**2-1)
    zero("two_infinity_control", a*sp.diff(p_z,z)-1/z)
    check("two_infinity_control", sp.residue(1/z,z,0) == 1)
    # Polynomial normalization examples have no finite poles in p or q(z).
    for e in range(1,7):
        for degree in range(1,6):
            check("polynomial_boundary_control", sp.denom(z**e+z+1) == 1)
            check("polynomial_boundary_control", sp.denom(z**degree-z) == 1)

    script = Path(__file__)
    print(json.dumps({
        "status": "PASS",
        "scope": "exact local algebra controls, not a terminal JC2 or repository-gate certificate",
        "python": platform.python_version(),
        "sympy": sp.__version__,
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "assertions": sum(COUNTS.values()),
        "by_section": COUNTS,
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
