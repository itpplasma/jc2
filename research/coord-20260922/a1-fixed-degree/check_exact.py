"""Exact author checks (sympy) for research/coord-20260922/a1-fixed-degree.
AUTHOR CHECK, not an independent review.  Base revision aeebf746."""
from sympy import (symbols, expand, simplify, factor, Poly, diff, discriminant,
                   gcd, degree, cancel, together, series, oo, Rational, sqf_part)
s, t, T, k, x, y, w, g0 = symbols('s t T k x y w g0')
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond); print(('PASS ' if cond else 'FAIL ') + name)

# ---------- R1: retained-pole rational control ----------
K = 1 + s**2*t
P = s*K*(3*K - 2)
G = K**2*(K - 1)                      # = t*s^2*K^2
Q = t/(3*K - 2)**2
jac = lambda A, B: expand(diff(A, s)*diff(B, t) - diff(A, t)*diff(B, s))
check('R1 Jac(P,Q)=1 exactly', simplify(jac(P, Q) - 1) == 0)
check('R1 Q = G/P^2 identically', simplify(Q - G/P**2) == 0)
check('R1 Jac(P,G)=P^2', expand(jac(P, G) - P**2) == 0)
# top forms in x=s+t, y=t
sub = {s: x - y, t: y}
Pt = Poly(expand(P.subs(sub, simultaneous=True)), x, y)
top = sum(c*x**i*y**j for (i, j), c in Pt.terms() if i + j == 7)
check('R1 top form = 3(x-y)^5 y^2', expand(top - 3*(x-y)**5*y**2) == 0)
# generic fibre parametrisation by k
sk = T/(k*(3*k - 2)); tk = (k - 1)*k**2*(3*k - 2)**2/T**2
check('R1 fibre param: P(s(k),t(k))=T', simplify(P.subs({s: sk, t: tk}, simultaneous=True) - T) == 0)
check('R1 param inverse: K(s(k),t(k))=k', simplify(K.subs({s: sk, t: tk}, simultaneous=True) - k) == 0)
# omega = ds/P_t pulled back: ds = s'(k)dk
om = cancel(diff(sk, k)/diff(P, t).subs({s: sk, t: tk}, simultaneous=True))
check('R1 omega = -k(3k-2)dk/T^2', simplify(om + k*(3*k - 2)/T**2) == 0)
QT = cancel(Q.subs({s: sk, t: tk}, simultaneous=True))
check('R1 Q_T = (k^3-k^2)/T^2', simplify(QT - (k**3 - k**2)/T**2) == 0)
check('R1 dQ_T = -omega (kappa=1)', simplify(diff(QT, k) + om) == 0)
xk = sk + tk
# pole orders of x at k=oo,0,2/3
ordx_inf = degree(Poly(expand(tk*T**2), k)) - 0  # at k=oo: s=O(k^-2)->0, t ~ 9k^5/T^2
check('R1 e(k=oo)=5', ordx_inf == 5)
for r in (0, Rational(2, 3)):
    val = cancel(xk*(k - r)).subs(k, r)
    check(f'R1 simple pole of x at k={r}', val != 0 and val != oo)
# T-pole is not removable by C[T]: G nonconstant on fibre
check('R1 G|fibre nonconstant in k', degree(Poly(cancel(G.subs({s: sk, t: tk}, simultaneous=True)), k)) == 3)
# fibre P=0 components pairwise disjoint: s=0 (K=1), K=0, K=2/3
# P=s*K*(3K-2); on {s=0} K=1, and K=0, K=2/3 are distinct level sets: pairwise disjoint
check('R1 fibre P=0 = {s=0} u {K=0} u {3K=2}, pairwise disjoint', K.subs(s, 0) == 1)

from sympy import groebner
check('R1 P is a submersion: (P_s,P_t)=(1)', groebner([diff(P, s), diff(P, t)], s, t).exprs == [1])
# component constants of G on the three components of P=0 (pole order exactly 2)
Gk = cancel(G.subs({s: sk, t: tk}, simultaneous=True))       # = k^3-k^2 in the fibre coordinate
vals = {'s=0 (K=1)': G.subs(s, 0), 'K=0': (k**2*(k-1)).subs(k, 0), '3K=2': (k**2*(k-1)).subs(k, Rational(2, 3))}
print('G on components of P=0:', vals)
check('R1 G takes different constants on P=0 components (no gamma with P|G-gamma)', len(set(vals.values())) == 2)

# ---------- R2: (8,12) control ----------
g = s**3*t + s
P2 = expand(g**2 + t); Q2 = -g**3
check('R2 Jac(P2,Q2)=3g^2(3s^2t+1)', expand(jac(P2, Q2) - 3*g**2*(3*s**2*t + 1)) == 0)
Pt2 = Poly(expand(P2.subs(sub, simultaneous=True)), x, y)
top2 = sum(c*x**i*y**j for (i, j), c in Pt2.terms() if i + j == 8)
check('R2 top form = (x-y)^6 y^2', expand(top2 - (x-y)**6*y**2) == 0)
Fc = s**3*g0**2 + g0 - s**3*T - s          # fibre in (s,g0), t=T-g0^2
check('R2 fibre iso: g - s^3(T-g^2) - s vanishes', expand(Fc.subs(g0, g).subs(T, P2)) == 0)
check('R2 P_t equals dF/dg0 on fibre', expand((diff(P2, t) - diff(Fc, g0).subs(g0, g))) == 0)
disc = expand((2*s**3*g0 + 1)**2 - 4*s**3*Fc)
check('R2 (2s^3g0+1)^2 = 1+4s^4+4Ts^6 mod fibre', expand(disc - (1 + 4*s**4 + 4*T*s**6)) == 0)
D6 = Poly(1 + 4*s**4 + 4*T*s**6, s)
check('R2 sextic squarefree for generic T (disc != 0)', discriminant(D6, s) != 0)
print('discriminant factor:', factor(discriminant(D6, s)))
# ---------- T4: infinite branch expansion of an automorphism is harmless ----------
# P=x+y^3, Q=y, Jac=1.  Branch y=(T-x)^(1/3) has an infinite expansion in x^(-1/3),
# yet Q_branch = -kappa * d/dT int y dx equals the polynomial y.
Pa = x + y**3
check('T4 Jac_xy(x+y^3, y)=1', expand(diff(Pa, x)*diff(y, y) - diff(Pa, y)*diff(y, x)) == 1)
yb = (T - x)**Rational(1, 3)
Yint = -Rational(3, 4)*(T - x)**Rational(4, 3)
check('T4 int y dx', simplify(diff(Yint, x) - yb) == 0)
check('T4 Q_branch = -d/dT int y dx = y', simplify(-diff(Yint, T) - yb) == 0)
# ---------- T3: an actual automorphism with an oversized root in ST's scope ----------
# P=x+(x+y)^3, Q=x+y; chart x=u^-1, y=z (L=0, q=eta=1): f(Z)=(Z+1)^3, m=3 > eta*d/(q+eta)=3/2
u_, Z_ = symbols('u Z')
Pb = x + (x + y)**3
check('T3 Jac_xy(P,x+y)=1', expand(diff(Pb, x)*diff(x+y, y) - diff(Pb, y)*diff(x+y, x)) == 1)
Abar = expand(Pb.subs({x: 1/u_, y: Z_/u_}, simultaneous=True)*u_**3)   # weight eta=1: z=Z/u
check('T3 face f(Z)=(Z+1)^3 (u^3*Abar at u=0)', expand(Abar.subs(u_, 0) - (Z_ + 1)**3) == 0)
print('ALL PASS' if ok else 'SOME FAIL')
