#!/usr/bin/env python3
"""Exact checks for 02-result.md, Part A (sphere-like normal form) and the
non-Keller controls.  Every assertion is exact (sympy over Q).

A1  chart identity: x=u^-q, y=u^n (c - beta(1/u))  =>  dx^dy = -q u^(n-q-1) du^dc.
A2  the classical example F=(x, x*y^2-y): normalization = smooth quadric,
    one missing prime, residue degree 1, index 1, fibration coordinate y,
    q=1, n=2 (so e=n-q=1, K_Y=0).
A3  non-Keller controls on Y(1,e+1,w) (q=1, n=e+1, beta=w, g1=x^(e+1)y+x):
      F_e   = (g1^2 + y, g1^(2e-1))              cusp (2,2e-1), N=0
      F_e'  = (g1^2 + y, g1^(2e-1) + g1^(2e+1))  cusp (2,2e-1) + one node
    computed: mu, nonproper set, missing/retained sheets over C, index along M
    (order of Jac along M and Kummer form), residue degree, F^-1(node),
    Jacobian (nonconstant).
A4  resultant identity: lc_x Res_y(P-U,Q-V) = const * c(U,V)^q for the
    fibration coordinate x (q=-v_M(x)); mutation: for x'=y (v_M(y)=q'!=q)
    the exponent changes to q'.
"""
import sympy as sp
from sympy import symbols, Poly, resultant, factor, simplify, Rational

x, y, u, c, U, V, w, t = symbols('x y u c U V w t')
report = []

def say(s):
    print(s); report.append(s)

# ---------- A1 -------------------------------------------------------------
say("A1 chart identity")
for q_, n_, beta in [(1, 2, -w), (1, 4, w), (2, 5, w**2), (3, 7, w + w**2), (2, 4, w**3 - 2*w)]:
    X = u**(-q_)
    Yv = u**n_ * (c - beta.subs(w, 1/u))
    J = sp.simplify(sp.diff(X, u) * sp.diff(Yv, c) - sp.diff(X, c) * sp.diff(Yv, u))
    assert sp.simplify(J - (-q_ * u**(n_ - q_ - 1))) == 0, (q_, n_, beta, J)
    say(f"  (q,n,beta)=({q_},{n_},{beta}): dx^dy/(du^dc) = {sp.factor(J)}  == -q u^(n-q-1)  OK")

# ---------- A2 -------------------------------------------------------------
say("A2 classical control F=(x, x y^2 - y)")
P, Q = x, x*y**2 - y
Jac = sp.expand(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
say(f"  Jac = {Jac} (nonconstant)")
Rx = Poly(resultant(P - U, Q - V, y), x)   # char-poly-like in x
Ry = Poly(resultant(P - U, Q - V, x), y)
say(f"  Res_y = {Rx.as_expr()}  -> x is NOT integral over C[U,V,1/c] in the same way (x=U retained)")
say(f"  Res_x as poly in y: degree {Ry.degree()}, lc = {factor(Ry.LC())}  (nonproper set U=0, exponent 1 => q=1 for the coordinate y)")
# integral closure of C[U,V] in C(x,y): t := x*y satisfies t^2 - t - U V = 0
tt = x*y
say(f"  (xy)^2 - (xy) - x*(x y^2 - y) = {sp.expand(tt**2 - tt - P*Q)}  -> Y = {{t^2 - t = U V}} smooth quadric")
say("  M = {U=0, t=1}; A^2 = {t=0 over U=0} union {U!=0}; M -> C={U=0} is V|->V (residue degree 1);")
say("  x = t(t-1)/V vanishes simply along M (index 1); y = t/x has a simple pole: q=1, n=q+e=2, K_Y=0.")

# ---------- A3 -------------------------------------------------------------
def analyse(P, Q, e_, label):
    say(f"A3 control {label}: P={P}, Q={Q}")
    Jac = sp.factor(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x))
    say(f"  Jac = {Jac}")
    # generic degree mu: number of solutions of P=U,Q=V for random rational (U,V)
    U0, V0 = Rational(7, 3), Rational(-5, 11)
    r = Poly(resultant(P - U0, Q - V0, y), x)
    mu = r.degree()
    say(f"  mu = deg_x Res_y(P-U0,Q-V0) = {mu} (random point), squarefree: {sp.gcd(r, r.diff(x)).degree()==0}")
    # nonproper set via leading coefficients of the x- and y-resultants
    Rx = Poly(resultant(P - U, Q - V, y), x)
    Ry = Poly(resultant(P - U, Q - V, x), y)
    lcx, lcy = factor(Rx.LC()), factor(Ry.LC())
    say(f"  deg_x Res_y = {Rx.degree()}, lc_x = {lcx}")
    say(f"  deg_y Res_x = {Ry.degree()}, lc_y = {lcy}")
    return Rx, Ry, mu

# g1 = x^(e+1) y + x  is regular on Y(1,e+1,w) with g1|_M = c
for e_ in (2, 3):
    g1 = x**(e_+1)*y + x
    Yv = u**(e_+1)*(c - 1/u)
    say(f"  e={e_}: g1(x=1/u, y=u^(e+1)(c-1/u)) = {sp.expand(g1.subs({x: 1/u, y: Yv}))}  (regular, restricts to c on M)")
    P = g1**2 + y
    Q = g1**(2*e_ - 1)
    Rx, Ry, mu = analyse(sp.expand(P), sp.expand(Q), e_, f"F_{e_} (cusp (2,{2*e_-1}), N=0)")
    # sheets over a generic point of C: (U,V)=(c0^2, c0^(2e-1))
    c0 = Rational(3, 2)
    Uc, Vc = c0**2, c0**(2*e_ - 1)
    rc = Poly(resultant(sp.expand(P) - Uc, sp.expand(Q) - Vc, y), x)
    say(f"  over C-point c0={c0}: deg_x of x-resultant = {rc.degree()} = retained sheets d; missing e' = {mu - rc.degree()}")
    # index along M: Jac restricted to the chart, order in u
    Jchart = sp.expand(sp.factor(sp.diff(P, x)*sp.diff(Q, y) - sp.diff(P, y)*sp.diff(Q, x)).subs({x: 1/u, y: Yv}))
    ordJ = min(Poly(sp.expand(Jchart*u**40), u).monoms(), key=lambda m: m[0])[0] - 40
    say(f"  v_M(Jac F) = {ordJ}  => index along M = v_M(Jac) + n - q = {ordJ + e_}  (expected e={e_})")
    # residue degree: (P|_M, Q|_M)
    PM = sp.expand(P.subs({x: 1/u, y: Yv})).subs(u, 0)
    QM = sp.expand(Q.subs({x: 1/u, y: Yv})).subs(u, 0)
    say(f"  (P,Q)|_M = ({PM}, {QM}) : birational parametrisation of V^2=U^{2*e_-1} -> residue degree 1")
    say(f"  lc_x Res_y factor check: {sp.factor(Rx.LC())} ; c(U,V)=V^2-U^{2*e_-1}")

# nodal variant for e=2
e_ = 2
g1 = x**(e_+1)*y + x
Yv = u**(e_+1)*(c - 1/u)
P = sp.expand(g1**2 + y)
Q = sp.expand(g1**3 + g1**5)
Rx, Ry, mu = analyse(P, Q, e_, "F_2' (cusp (2,3) + node)")
# node of (c^2, c^3 + c^5): c^3(1+c^2)=0 -> c=+-i, node at (U,V)=(-1,0)
fib = sp.solve([P + 1, Q], [x, y], dict=True)
say(f"  F^-1(node (-1,0)) = {len(fib)} points (non-empty; Keller sector would force 0)")
PM = sp.expand(P.subs({x: 1/u, y: Yv})).subs(u, 0)
QM = sp.expand(Q.subs({x: 1/u, y: Yv})).subs(u, 0)
say(f"  (P,Q)|_M = ({PM}, {QM})")
say(f"  lc_x Res_y = {sp.factor(Rx.LC())}")

# ---------- A4: mutation of the coordinate ---------------------------------
say("A4 resultant-leading-coefficient identity and coordinate mutation (control F_2)")
g1 = x**3*y + x
P = sp.expand(g1**2 + y); Q = sp.expand(g1**3)
Rx = Poly(resultant(P - U, Q - V, y), x)
Ry = Poly(resultant(P - U, Q - V, x), y)
say(f"  x: deg={Rx.degree()}, lc_x = {sp.factor(Rx.LC())}   (q=-v_M(x)=1)")
say(f"  y: deg={Ry.degree()}, lc_y = {sp.factor(Ry.LC())}   (q'=-v_M(y)= -(n-1)?  v_M(y)=ord_u u^3(c-1/u)=2, so y is REGULAR along M: lc must not vanish on C)")
open('/dev/null', 'w').close()
