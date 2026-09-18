#!/usr/bin/env python3
"""Exact scoped checks for R27-A trace/residue bridge.

This is not a JC2 proof.  It checks the residue identity against direct-fibre
oracles on several controls and checks the local pole-order formulas used by
research/r27-trace-residue/01-trace-residue-bridge.md.
"""

import sympy as sp


def residue_at_infinity(expr, var):
    """Residue at infinity of expr*dvar."""
    w = sp.symbols("w")
    transformed = -expr.subs(var, 1 / w) / w**2
    return sp.simplify(sp.residue(transformed, w, 0))


def assert_zero(expr, label):
    got = sp.simplify(expr)
    if got != 0:
        raise AssertionError(f"{label}: expected 0, got {got}")


def check_automorphism_control():
    # P=x+y^3, Q=y.  On P=c use y=z, x=c-z^3.
    z, c, d = sp.symbols("z c d")

    omega_x = (c - z**3) / (z - d)
    direct_x = c - d**3
    finite_x = sp.residue(omega_x, z, d)
    inf_x = residue_at_infinity(omega_x, z)
    assert_zero(finite_x - direct_x, "automorphism x direct fibre")
    assert_zero(direct_x + inf_x, "automorphism x residue theorem")

    omega_y = z / (z - d)
    direct_y = d
    finite_y = sp.residue(omega_y, z, d)
    inf_y = residue_at_infinity(omega_y, z)
    assert_zero(finite_y - direct_y, "automorphism y direct fibre")
    assert_zero(direct_y + inf_y, "automorphism y residue theorem")



def check_nonproper_control():
    # P=xy, Q=x.  For c!=0 use x=z, y=c/z on P=c.
    z, c, d = sp.symbols("z c d")

    omega_y = c / (z * (z - d))
    direct_y = c / d
    affine_y = sp.residue(omega_y, z, d)
    escape_y = sp.residue(omega_y, z, 0)
    inf_y = residue_at_infinity(omega_y, z)
    assert_zero(affine_y - direct_y, "xy/x y direct fibre")
    assert_zero(direct_y + escape_y + inf_y, "xy/x y residue theorem")
    assert_zero(escape_y + c / d, "xy/x finite-escape pole")
    assert_zero(inf_y, "xy/x no infinity contribution for y")

    omega_x = z / (z - d)
    direct_x = d
    affine_x = sp.residue(omega_x, z, d)
    escape_x = sp.residue(omega_x, z, 0)
    inf_x = residue_at_infinity(omega_x, z)
    assert_zero(affine_x - direct_x, "xy/x x direct fibre")
    assert_zero(direct_x + escape_x + inf_x, "xy/x x residue theorem")



def check_finite_branched_control():
    # P=x^2, Q=y.  Put c=a^2.  The two fibre components are x=+a,-a,
    # each parametrized by y=z.  For f=x^2+y the direct field trace is
    # 2(c+d)=2(a^2+d).
    z, d, a = sp.symbols("z d a")
    omega = (a**2 + z) / (z - d)
    per_branch = sp.residue(omega, z, d)
    per_branch_inf = residue_at_infinity(omega, z)
    direct = 2 * (a**2 + d)
    assert_zero(2 * per_branch - direct, "x^2/y direct degree-two trace")
    assert_zero(direct + 2 * per_branch_inf, "x^2/y residue theorem")



def check_local_pole_bounds():
    # Sharp monomial models for equations (7) and (10): e=2, A=3, k=2.
    # Then floor(k*A/e)=3.
    t, d = sp.symbols("t d")

    # Finite escape Q=t^2, f=t^-6 gives residue -2/d^3.
    finite = t**(-6) * (2 * t) / (t**2 - d)
    finite_res = sp.simplify(sp.residue(finite, t, 0))
    assert_zero(finite_res + 2 / d**3, "finite escape pole order three")

    # Infinite escape Q=t^-2, f=t^-6 gives polynomial residue -2*d^3.
    infinite = t**(-6) * (-2 * t**-3) / (t**-2 - d)
    infinite_res = sp.simplify(sp.residue(infinite, t, 0))
    assert_zero(infinite_res + 2 * d**3, "infinite escape polynomial degree three")



def check_newton_detector_identity():
    # Degree-three Newton identities: coefficients of the characteristic
    # polynomial are rational polynomials in the first three power traces.
    p1, p2, p3 = sp.symbols("p1 p2 p3")
    e1 = p1
    e2 = (p1**2 - p2) / 2
    e3 = (p1**3 - 3 * p1 * p2 + 2 * p3) / 6

    assert_zero(p1 - e1, "Newton k=1")
    assert_zero(p2 - e1 * p1 + 2 * e2, "Newton k=2")
    assert_zero(p3 - e1 * p2 + e2 * p1 - 3 * e3, "Newton k=3")



def check_common_power_guard():
    # P=H^3,Q=H^5 is algebraically dependent: the trace field extension
    # required by the theorem is not finite/generically finite.
    H = sp.symbols("H")
    P = H**3
    Q = H**5
    assert_zero(Q**3 - P**5, "common-power algebraic dependence")



def main():
    check_automorphism_control()
    check_nonproper_control()
    check_finite_branched_control()
    check_local_pole_bounds()
    check_newton_detector_identity()
    check_common_power_guard()
    print("R27 trace-residue bridge checks: PASS")


if __name__ == "__main__":
    main()
