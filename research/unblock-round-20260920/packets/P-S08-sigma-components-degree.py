#!/usr/bin/env python3
"""S08 controls: degree of Sigma = V(a(P,Q)).

Claim (D1): deg a(P,Q) <= D_w(a) := max{i*deg P + j*deg Q : a_ij != 0}
            <= deg(a) * max(deg P, deg Q),
with deg a(P,Q) = D_w(a) iff Lambda := a_w(alpha,beta) != 0, where
P_top = alpha*H^r, Q_top = beta*H^s (the Keller top-form shape) and a_w is
the (r,s)-weighted leading form of a.

Claim (D2, "Lambda' lemma"): if h is the image of a birational
parametrization xi -> (a*xi^(m r)+lower, b*xi^(m s)+lower) and a_h is its
reduced equation, then the (r,s)-weighted leading form of a_h vanishes at
(a,b).
"""
import sympy as sp

x, y, u, v, t = sp.symbols('x y u v t')


def wdeg_data(a, wu, wv):
    """weighted degree and weighted leading form of a(u,v)."""
    p = sp.Poly(sp.expand(a), u, v)
    best = max(wu*i + wv*j for (i, j) in p.monoms())
    top = sum(c*u**i*v**j for (i, j), c in zip(p.monoms(), p.coeffs())
              if wu*i + wv*j == best)
    return best, sp.expand(top)


def tdeg(f):
    f = sp.expand(f)
    return sp.Poly(f, x, y).total_degree() if f != 0 else -sp.oo


def banner(s):
    print('=' * 68); print(s); print('=' * 68)


# ------------------------------------------------------------------ (D1)
banner('(D1) degree law for a(P,Q), Keller-shaped top forms')
H = x**2 + x*y - y**2                      # K = 2
r, s = 2, 3
alpha, beta = sp.Integer(3), sp.Integer(5)
P = sp.expand(alpha*H**r + x*y + 7*x)      # deg P = K*r = 4
Q = sp.expand(beta*H**s + x**4 - y)        # deg Q = K*s = 6
print('  H =', H, ' r,s =', r, s, ' alpha,beta =', alpha, beta)
print('  deg P =', tdeg(P), ' deg Q =', tdeg(Q))

tests = [
    ('generic a (Lambda != 0)',            u**3 + v**2 + u*v + 1),
    ('single weighted-top monomial',       u**3 + u + v),
    ('MUTATION: Lambda = 0 by design',     None),
    ('NEGATIVE: a with deg drop to zero',  None),
]
cases = []
cases.append(('generic a', u**3 + v**2 + u*v + 1))
cases.append(('one top monomial', u**4 + v + 1))
# mutation: weighted top {u^3, v^2} has w = 6; Lambda = c3*alpha^3 + c2*beta^2
# choose c3 = beta^2, c2 = -alpha^3  ->  Lambda = 0
cases.append(('MUTATION Lambda=0', beta**2*u**3 - alpha**3*v**2 + u*v + 1))
for name, a in cases:
    wd, aw = wdeg_data(a, tdeg(P), tdeg(Q))
    w_rs, aw_rs = wdeg_data(a, r, s)
    Lam = sp.expand(aw_rs.subs({u: alpha, v: beta}))
    A = sp.expand(a.subs({u: P, v: Q}))
    print(f'  {name}:')
    print(f'    a = {a}')
    print(f'    D_w = {wd}   deg(a)*max(degP,degQ) = {sp.Poly(a,u,v).total_degree()*max(tdeg(P),tdeg(Q))}')
    print(f'    (r,s)-weighted top form = {aw_rs}, Lambda = {Lam}')
    print(f'    deg a(P,Q) = {tdeg(A)}   ->  equality with D_w: {tdeg(A) == wd}')

# ------------------------------------------------------------------ (D2)
banner("(D2) Lambda' lemma: weighted leading form of a_h vanishes at (a,b)")


def implicit(f, g):
    """reduced implicit equation of the image of t -> (f(t), g(t))."""
    R = sp.resultant(sp.expand(u - f), sp.expand(v - g), t)
    R = sp.expand(R)
    return sp.prod([p for p, _ in sp.factor_list(R)[1]])


cases2 = [
    ('r,s,m = 2,3,1', 2, 3, 1, sp.Integer(3), sp.Integer(5)),
    ('r,s,m = 2,3,2', 2, 3, 2, sp.Integer(2), sp.Integer(7)),
    ('r,s,m = 3,4,1', 3, 4, 1, sp.Integer(1), sp.Integer(-2)),
    ('r,s,m = 1,1,3', 1, 1, 3, sp.Integer(5), sp.Integer(2)),
]
for name, r2, s2, m2, aa, bb in cases2:
    f = aa*t**(m2*r2) + 2*t**(m2*r2 - 1) - t + 1
    g = bb*t**(m2*s2) - 3*t**(m2*s2 - 2) + 4
    ah = implicit(f, g)
    w, aw = wdeg_data(ah, r2, s2)
    Lam = sp.expand(aw.subs({u: aa, v: bb}))
    # mutation: evaluate the same weighted top form at a WRONG leading pair
    Lam_mut = sp.expand(aw.subs({u: aa + 1, v: bb}))
    print(f'  {name}:  param leading (a,b) = ({aa},{bb})')
    print(f'    a_h has bidegree {sp.Poly(ah,u,v).total_degree()}, (r,s)-w-degree {w}')
    print(f'    weighted top form: {aw}')
    print(f"    Lambda' = a_w(a,b)     = {Lam}")
    print(f"    MUTATION a_w(a+1,b)    = {Lam_mut}")
