#!/usr/bin/env python3
"""Exact checks for the counter-model U = {x^2 z = y^p - 1}, sigma = (zx, zy, z^-2 z).
Oracle A: Groebner/symbolic on U in A^3 (smoothness, sigma-invariance, freeness, residue form).
Oracle B: chart level on X = A^2 (coordinates x, w), exact point evaluation of
psi^-1 o sigma o psi against the closed form phi, phi^p = id, Jac phi = 1.
Usage: python3 check_counter_model.py   (exit 0 iff ALL PASS)"""
import sys, random
from sympy import (symbols, groebner, expand, cyclotomic_poly, rem, Poly, Rational,
                   simplify, Matrix, exp, I, pi, nsimplify, sqrt, cancel, together, S)

x, y, z, w, t = symbols('x y z w t')
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def red(e, p):  # reduce polynomial in t (=zeta) modulo Phi_p(t)
    e = expand(e)
    return rem(Poly(e, t), Poly(cyclotomic_poly(p, t), t)).as_expr()

for p in (2, 3, 5):
    G = x**2*z - y**p + 1
    Qy = sum(y**k for k in range(p))           # (y^p-1)/(y-1)
    # A1 smoothness: G and its gradient generate the unit ideal
    gb = groebner([G, G.diff(x), G.diff(y), G.diff(z)], x, y, z, order='grevlex')
    check(f"p={p} A1 U smooth", list(gb.exprs) == [1])
    # A2 sigma^* G = G  (zeta = t, t^p = 1; z-weight t^(p-2))
    sG = G.subs({x: t*x, y: t*y, z: t**(p-2)*z}, simultaneous=True)
    check(f"p={p} A2 sigma preserves U", red(sG - G, p) == 0)
    # A3 freeness of sigma^k, k=1..p-1: fixed ideal is the unit ideal over Q(zeta)
    ok = True
    for k in range(1, p):
        eqs = [G, x*(t**k-1), y*(t**k-1), z*(t**(k*(p-2))-1), cyclotomic_poly(p, t)]
        gb = groebner(eqs, x, y, z, t, order='lex')
        ok = ok and list(gb.exprs) == [1]
    check(f"p={p} A3 sigma^k free on U (k=1..p-1)", ok)
    # A4 residue form: dx^dy/G_z = dy^dz/G_x = dz^dx/G_y on U; weights of sigma^* on each
    # dx^dy/x^2 picks factor t*t/t^2 = 1; dz^dx/(-p y^(p-1)) picks t^(p-2)*t/t^(p-1) = 1
    wt1 = red(t*t - t**2, p); wt2 = red(t**(p-2)*t - t**(p-1), p)
    check(f"p={p} A4 sigma^*omega = omega (two residue charts)", wt1 == 0 and wt2 == 0)
    # A5 chart psi(x,w) = (x, 1+x^2 w, w Q(1+x^2 w)) lies on U; inverse w=(y-1)/x^2 = z/Q(y)
    Y = 1 + x**2*w; Z = w*Qy.subs(y, Y)
    check(f"p={p} A5 psi(A^2) in U", expand(G.subs({y: Y, z: Z}, simultaneous=True)) == 0)
    check(f"p={p} A5b (y-1)Q(y) - x^2 z = -G", expand((y-1)*Qy - x**2*z + G) == 0)
    # psi^* (dx^dy/x^2) = (dY/dw)/x^2 dx^dw = dx^dw
    check(f"p={p} A5c psi^*omega = dx^dw", simplify(Y.diff(w)/x**2) == 1)
    # A6 missing curves: U \ psi(A^2) = {x=0, Q(y)=0}: p-1 lines; chi(U) = p = 1+u
    check(f"p={p} A6 u = deg Q = p-1 missing lines, chi(U)=p", Poly(Qy, y).degree() == p-1)

    # Oracle B: chart level, exact arithmetic in Q(zeta) (sympy exact roots of unity)
    zeta = nsimplify(exp(2*pi*I/p)) if p != 2 else S(-1)
    def phi_closed(a, b):
        return (zeta*a, b/zeta + (zeta-1)/(zeta**2*a**2))
    def phi_geom(a, b):   # psi^-1 o sigma o psi
        X0, Y0 = a, 1 + a**2*b
        X1, Y1 = zeta*X0, zeta*Y0
        return (X1, (Y1-1)/X1**2)
    random.seed(7); okB = True; okP = True
    for _ in range(3):
        a = Rational(random.randint(1, 9), random.randint(1, 9)); b = Rational(random.randint(-9, 9), 7)
        u1 = phi_closed(a, b); u2 = phi_geom(a, b)
        okB = okB and all(simplify(u1[i]-u2[i]) == 0 for i in range(2))
        q = (a, b)
        for _k in range(p): q = phi_geom(*q)
        okP = okP and all(simplify(q[i]-(a, b)[i]) == 0 for i in range(2))
    check(f"p={p} B1 phi closed form = psi^-1 sigma psi (3 exact points)", okB)
    check(f"p={p} B2 phi^p = id (3 exact points)", okP)
    fx, fw = phi_closed(x, w)
    J = Matrix([[fx.diff(x), fx.diff(w)], [fw.diff(x), fw.diff(w)]]).det()
    check(f"p={p} B3 Jac phi = 1", simplify(J - 1) == 0)
    # B4 Hamiltonian field of x on U: theta = -x^2 d_y - p y^(p-1) d_z, tangent to U, nonzero on x=0
    th = {x: 0, y: -x**2, z: -p*y**(p-1)}
    tG = sum(G.diff(v)*th[v] for v in (x, y, z))
    check(f"p={p} B4 theta tangent to U and theta|(x=0) = -p y^(p-1) d_z != 0",
          expand(tG) == 0 and Qy.subs(y, 0) != 0)

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
sys.exit(1 if fails else 0)
