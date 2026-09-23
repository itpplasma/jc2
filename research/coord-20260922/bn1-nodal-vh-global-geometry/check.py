# Prop D check (sympy): degree and top form of fH = g(F) for pairs with
# F|L0=(u^2,u^3+eta u) and top forms (alpha S^2, beta S^3), S=f*S1.
# Keller is NOT imposed: Prop D (a)-(c) are identities in the line data.
import random
from sympy import symbols, Poly, expand, Rational, factor_list, cancel
f, u = symbols('f u')
random.seed(20260923)
def r(): return Rational(random.randint(-9, 9), random.randint(1, 5)) or Rational(1)
def form(d):  # random binary form of degree d
    return sum(r()*f**i*u**(d-i) for i in range(d+1))
def poly_le(d):  # random poly of degree <= d
    return sum(r()*f**i*u**j for i in range(d+1) for j in range(d+1-i))
def top(p):
    P = Poly(expand(p), f, u); D = P.total_degree()
    return D, expand(sum(c*f**m[0]*u**m[1] for m, c in P.terms() if sum(m) == D))
eta = Rational(3, 7)
res = []
def run(name, P, Q, gfun, pred_deg, pred_top):
    assert expand(P.subs(f, 0) - u**2) == 0
    GF = expand(gfun(P, Q))
    assert expand(GF.subs(f, 0)) == 0          # f | g(F)
    D, T = top(GF)
    ok = (D == pred_deg) and expand(T - pred_top) == 0
    res.append((name, D, pred_deg, ok)); print(name, 'deg g(F)=', D, 'pred', pred_deg, 'PASS' if ok else 'FAIL')
g0 = lambda P, Q: Q**2 - P*(P+eta)**2
for G in (2, 3):
    S = expand(f*form(G-1)); al, be = r(), r()
    while al**3 == be**2: be += 1
    P = al*S**2 + f*poly_le(2*G-2) + u**2
    Q = be*S**3 + f*poly_le(3*G-2) + u**3 + eta*u
    run('I  c0!=1 G=%d' % G, P, Q, g0, 6*G, expand((be**2-al**3)*S**6))
    P = S**2 + f*poly_le(2*G-2) + u**2
    Q = S**3 + f*poly_le(3*G-2) + u**3 + eta*u
    Rr = expand(P**3 - Q**2); dR, tR = top(Rr)
    assert dR > 4*G
    run('III c0=1 degR=%d>4G G=%d' % (dR, G), P, Q, g0, dR, -tR)
    a2, a1 = r(), r()        # IV: original (2G,3G) pair, Q(0,u) has u^4
    A = lambda x: a2*x**2 + a1*x
    Qo = be*S**3 + f*poly_le(3*G-2) + A(u**2) + u**3 + eta*u
    Po = al*S**2 + f*poly_le(2*G-2) + u**2
    gA = lambda P, Q: (Q - A(P))**2 - P*(P+eta)**2
    run('IV deg A=2 G=%d' % G, Po, Qo, gA, 8*G, expand(a2**2*al**4*S**8))
G = 4                         # II: c0=1, deg R < 4G
S = expand(f*form(G-1))
p = u**2 + f*poly_le(2); q2 = u**3 + eta*u + f*poly_le(2)
P = S**2 + p; Q = S**3 + Rational(3, 2)*S*p + q2
dR, tR = top(expand(P**3 - Q**2)); assert dR < 4*G
run('II c0=1 degR=%d<4G G=4' % dR, P, Q, g0, 4*G, expand(-2*eta*S**4))
# roots at infinity of H_top = T/f are the roots of S (case I, II)
print('ALL PASS' if all(x[3] for x in res) else 'SOME FAIL', len(res))
