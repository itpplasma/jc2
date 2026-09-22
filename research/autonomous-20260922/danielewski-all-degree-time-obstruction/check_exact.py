#!/usr/bin/env python3
"""Author checks for the all-degree time-form obstruction.

These are exact identity, leading-order, and mutation checks, NOT an
independent review or a finite computation proving the universal theorem.
Run: python3 check_exact.py (requires SymPy).
"""
from __future__ import annotations

from fractions import Fraction
import hashlib
from pathlib import Path
import platform
import sympy as s

x, v, a, w, z, t, c = s.symbols("x v a w z t c")


def require_zero(expr: s.Expr, label: str) -> None:
    if s.cancel(expr) != 0:
        raise AssertionError(label + ": " + str(s.factor(expr)))


def require_nonzero(expr: s.Expr, label: str) -> None:
    if s.cancel(expr) == 0:
        raise AssertionError(label + ": mutation did not fail")


def bracket(f: s.Expr, g: s.Expr, h: int = 2) -> s.Expr:
    return s.cancel(x**h * (s.diff(f, x)*s.diff(g, v)
                            - s.diff(f, v)*s.diff(g, x)))


def plane_jac(f: s.Expr, g: s.Expr, p: s.Symbol, q: s.Symbol) -> s.Expr:
    return s.cancel(s.diff(f, p)*s.diff(g, q)-s.diff(f, q)*s.diff(g, p))


def check_intrinsic_and_native() -> None:
    p = v*(v-a)
    ww = p/x**2
    require_zero(bracket(x, v)-x**2, "intrinsic xv")
    require_zero(bracket(x, ww)-(2*v-a), "intrinsic xw")
    require_zero(bracket(v, ww)-2*x*ww, "intrinsic vw")
    require_nonzero(bracket(v, ww)+2*x*ww, "wrong bracket sign")
    # Check through BOTH actual birational plane charts, not through the
    # rational bracket routine being tested.
    u = s.symbols("u")
    for vv, www in [(x**2*u, x**2*u**2-a*u),
                    (a+x**2*u, x**2*u**2+a*u)]:
        require_zero(x**2*www-vv*(vv-a), "chart surface equation")
        require_zero(plane_jac(x, vv, x, u)-x**2, "chart xv")
        require_zero(plane_jac(x, www, x, u)-(2*vv-a), "chart xw")
        require_zero(plane_jac(vv, www, x, u)-2*x*www, "chart vw")
    ss, tt = s.symbols("ss tt")
    k = 1+ss**2*tt
    PP = ss*k*(3*k-2)
    VV = k**2*(k-1)
    WW = tt*(3*k+1)/27
    aa = -s.Rational(4, 27)
    require_zero(PP**2*WW-VV*(VV-aa), "cubic decoder surface")
    require_zero(plane_jac(PP,VV,ss,tt)-PP**2, "cubic decoder xv")
    require_zero(plane_jac(PP,WW,ss,tt)-(2*VV-aa), "cubic decoder xw")
    require_zero(plane_jac(VV,WW,ss,tt)-2*PP*WW, "cubic decoder vw")
    require_zero(plane_jac(PP,tt/(3*k-2)**2,ss,tt)-1,
                 "rational retained-pole control")


def check_cleared_families() -> None:
    # Examples test implementation and formulas; their ranges are NOT a
    # cutoff or the reason that all M and all coefficient degrees are covered.
    cases = [(2,2,1,0),(2,2,1,1),(2,2,2,1),(2,2,5,1),
             (3,2,2,1),(4,3,6,2)]
    for n, d, M, r in cases:
        pp = s.prod(v-i for i in range(d))
        lead = s.Integer(1) if r == 0 else v**r+x+x**7
        coeffs = [sum((x**(e+j+1)+(j+1)*(e+2))*v**e
                      for e in range(d)) for j in range(M)] + [lead]
        H = s.Poly(sum(x**(n*(M-j))*coeffs[j]*pp**j
                       for j in range(M+1)), v)
        require_zero(H.LC()-1, "cleared leading coefficient")
        if H.degree() != d*M+r:
            raise AssertionError("cleared v degree")
        require_zero(H.as_expr().subs(x,0)-lead.subs(x,0)*pp**M,
                     "entire boundary polynomial")
        factors = s.factor_list(H.as_expr().subs(x,0),v)[1]
        smax = max(multiplicity for _, multiplicity in factors)
        if not smax <= M+r:
            raise AssertionError("boundary multiplicity bound")
        if not n*M <= (d*M+r)*(n-1):
            raise AssertionError("infinity condition")
        if not n*M >= smax*(n-1):
            raise AssertionError("finite condition")
        if M == 2 and n == d == 2 and r == 1 and smax != 3:
            raise AssertionError("must retain a repeated finite root")
    # Arithmetic equality/strictness checked separately with rationals.
    assert Fraction(2, 2) == 1  # n=2, M=1, r=1 at repeated finite root
    for M in (2,3,7,19):
        assert Fraction(2*M, M+1)>1 and Fraction(2*M,2*M+1)<1


def check_time_forms_and_mutations() -> None:
    pp = v*(v-a)
    # In the equality case F=vW, generic parameter is t=-a*c^2.
    # v=c*x+c^2*x^2/(2a)+... gives the first parameter-dependent coefficient.
    beta = c*x+c**2*x**2/(2*a)
    residual = s.expand((v**2*(v-a)+a*c**2*x**2).subs(v,beta))
    assert s.Poly(residual,x).coeff_monomial(x**2) == 0
    assert s.Poly(residual,x).coeff_monomial(x**3) == 0
    eta_coeff = 1/(3*v**2-2*a*v)
    residue0 = s.limit(x*eta_coeff.subs(v,beta), x,0)
    require_zero(residue0+1/(2*a*c), "finite simple-pole residue")
    require_nonzero(residue0, "finite at-most-simple is not holomorphic")
    # F=W at infinity: x=1/z, v=c/z+a/2+O(z).
    residue_inf = s.limit(z*(-1/z**2)/(2*(c/z+a/2)-a),z,0)
    require_zero(residue_inf+1/(2*c), "infinity residue")
    require_nonzero(residue_inf, "infinity equality is not holomorphic")
    # Sharp family countercontrol: for n=3, M=1, r=1 the finite-place
    # inequality fails and F=vW has an explicit RATIONAL mate.
    F3 = v**2*(v-a)/x**3
    G3 = -x/(a*v)
    require_zero(bracket(F3,G3,3)-1, "finite-inequality countercontrol")
    vx = a/(1-t*z**3)
    xx = a*z/(1-t*z**3)
    require_zero(F3.subs({x:xx,v:vx})-t, "countercontrol parametrization")
    require_zero(G3.subs({x:xx,v:vx})+z/a, "countercontrol primitive")
    # Dropping the constant leading coefficient also permits rational mates.
    require_zero(bracket(pp,1/(x*(2*v-a)))-1,
                 "nonconstant-leading countercontrol")
    # M=0 and the infinity inequality must not be erased.
    require_zero(bracket(x,v/x**2)-1, "retained reciprocal rational mate")
    require_zero(bracket(v/x**2,-x)-1, "infinity-inequality countercontrol")
    require_nonzero(bracket(v/x**2,x)-1, "time-form sign mutation")


def check_three_dimensional_control() -> None:
    X,Y,Z = s.symbols("X Y Z")
    hh = 1+X*Y
    AA = hh**3*Z+Y**2*hh*(4+3*X*Y)
    BB = Y+3*X*hh**2*Z+3*X*Y**2*(4+3*X*Y)
    CC = 2*X-3*X**2*Y-X**3*Z
    J = s.Matrix([AA,BB,CC]).jacobian([X,Y,Z])
    require_zero(s.expand(J.det())+2, "actual 3D determinant")
    target = (-s.Rational(1,4),s.Integer(0),s.Integer(0))
    points = [(0,0,-s.Rational(1,4)),
              (1,-s.Rational(3,2),s.Rational(13,2)),
              (-1,s.Rational(3,2),s.Rational(13,2))]
    for pt in points:
        vals = tuple(s.expand(f).subs(dict(zip((X,Y,Z),pt)))
                     for f in (AA,BB,CC))
        if vals != target:
            raise AssertionError("3D collision replay")
    # No surface/time-form theorem is asserted for these two-dimensional
    # component fibres of a three-dimensional map.


def main() -> None:
    check_intrinsic_and_native()
    check_cleared_families()
    check_time_forms_and_mutations()
    check_three_dimensional_control()
    print("PASS: exact charts/decoder, cleared families, equality residues,")
    print("      sharp rational countercontrols, mutations, and actual 3D control")
    print("Universal nonexistence is proved in proof.md, not by these examples.")
    print(f"Python {platform.python_version()}; SymPy {s.__version__}")
    print("checker_sha256="+hashlib.sha256(Path(__file__).read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
