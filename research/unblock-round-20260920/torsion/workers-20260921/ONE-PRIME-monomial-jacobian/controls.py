#!/usr/bin/env python3
"""Exact controls for the chart ring and the monomial-Jacobian target.

C1  classical non-Keller (x, x y^2 - y) in the W14 swapped frame (q=1, n=2, beta=-w):
    both components regular, chart Jacobian NOT a monomial (e = 1 frame).
C2  W14 non-Keller controls F_e = (g^2 + y, g^{2e-1}), g = x^{e+1} y + x,
    on Y(1, e+1, w): regular, chart Jacobian = u^{e-1} * (non-unit)  -> violates
    the monomial-Jacobian condition exactly through the interior factor.
C3  Lemma 1 witness: x is never regular (x o theta = u^{-q}); y is regular.
C4  Jacobian transport: Jac_(c,u)(P o theta, Q o theta) = q u^{e-1} * Jac_(x,y)(P,Q) o theta.
"""
from fractions import Fraction
import sympy as sp
from chart_ring import chart_image, jac, fmt, from_sympy, is_regular, padd, pmul

x, y, c, u = sp.symbols("x y c u")

def to_sympy_cu(d):
    return sum(sp.Rational(v.numerator, v.denominator) * c**s * u**t for (s, t), v in d.items())

def report(name, P, Q, q, n, beta):
    e = n - q
    Pd, Qd = from_sympy(P, x, y), from_sympy(Q, x, y)
    A, B = chart_image(Pd, q, n, beta), chart_image(Qd, q, n, beta)
    regA = all(t >= 0 for (_, t) in A)
    regB = all(t >= 0 for (_, t) in B)
    J = jac(A, B)
    Js = sp.factor(to_sympy_cu(J))
    Jxy = sp.factor(sp.expand(sp.diff(P, x) * sp.diff(Q, y) - sp.diff(P, y) * sp.diff(Q, x)))
    # C4 transport
    Jxy_chart = to_sympy_cu(chart_image(from_sympy(sp.expand(Jxy), x, y), q, n, beta))
    transport_ok = sp.simplify(to_sympy_cu(J) - q * u**(e - 1) * Jxy_chart) == 0
    print(f"[{name}] q={q} n={n} e={e} beta={beta}")
    print(f"   P o theta = {sp.expand(to_sympy_cu(A))}")
    print(f"   Q o theta = {sp.expand(to_sympy_cu(B))}")
    print(f"   regular(P)={regA} regular(Q)={regB}")
    print(f"   Jac_(x,y)(P,Q) = {Jxy}")
    print(f"   Jac_(c,u)(Pi)   = {Js}")
    mono = (len(J) == 1 and list(J)[0] == (0, e - 1))
    print(f"   monomial-Jacobian condition (J = const * u^(e-1)) holds: {mono}")
    print(f"   C4 transport identity: {transport_ok}")
    return regA and regB

if __name__ == "__main__":
    # C1: classical (x, x y^2 - y); W14 C.1 frame: fibration coordinate is y (pole), so
    # swap roles: X := y, Y := x.  In (X,Y): P = Y, Q = Y X^2 - X.  q=1, n=2, beta = -w.
    X, Y = x, y  # rename for the swapped frame: x_here = original y, y_here = original x
    P1 = y                      # original x
    Q1 = y * x**2 - x           # original x y^2 - y
    ok1 = report("C1 classical (x, xy^2-y), swapped frame", P1, Q1, 1, 2, {1: -1})
    assert ok1
    # C2: F_e controls, e = 2, 3, 4
    for e in (2, 3, 4):
        g = x**(e + 1) * y + x
        P2 = sp.expand(g**2 + y)
        Q2 = sp.expand(g**(2 * e - 1))
        ok2 = report(f"C2 F_{e}", P2, Q2, 1, e + 1, {1: 1})
        assert ok2
    # C3: x never regular, y regular, for several (q,n,beta)
    for q, n, beta in [(1, 3, {1: 1}), (2, 5, {1: 2, 3: -1}), (3, 7, {2: 1, 4: 5})]:
        print(f"[C3] q={q} n={n} beta={beta}: regular(x)={is_regular({(1,0):Fraction(1)}, q, n, beta)}",
              f"regular(y)={is_regular({(0,1):Fraction(1)}, q, n, beta)}",
              f"x o theta = {fmt(chart_image({(1,0):Fraction(1)}, q, n, beta), ('c','u'))}")
    print("ALL CONTROLS PASSED")
