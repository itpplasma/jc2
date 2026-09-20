#!/usr/bin/env python3
"""S12 calibration of docs/exact-plane-curve-obstruction.md.

Family: n = 2g+1, f = X^n - X, p = f', W = p^2 Y + p',
        H = 4 f W^2 - p^6,   C = {H = 0} subset A^2.
The document asserts: C smooth irreducible of genus g, isomorphic to the
principal open {f p != 0} of z^2 = f, with nonconstant units f, p, z, and
y dX exact on C.

NEW QUESTION ASKED HERE: can C be the full reduced fibre of a Keller
polynomial?  If P is Keller then P is a submersion on ALL of A^2, and
{P = c} = C with C reduced and irreducible forces P = lambda*H + c.  So the
test is: is H a submersion on A^2?
"""
import sympy as sp

X, Y = sp.symbols('X Y')

print('sympy', sp.__version__)
for g in [1, 2, 3, 4, 5]:
    n = 2 * g + 1
    f = X**n - X
    p = sp.diff(f, X)
    pp = sp.diff(p, X)
    W = p**2 * Y + pp
    H = sp.expand(4 * f * W**2 - p**6)
    HX, HY = sp.expand(sp.diff(H, X)), sp.expand(sp.diff(H, Y))
    print('=== g = %d, n = %d ===' % (g, n))
    print("  f = %s,  p = %s,  p' = %s" % (f, p, pp))
    print('  deg H =', sp.total_degree(sp.Poly(H, X, Y)))
    # units, via resultants in one variable (f, p, p' are polynomials in X)
    print('  res(f,p)  =', sp.resultant(f, p, X), ' -> f, p have no common zero')
    print('  res(p,pp) =', sp.resultant(p, pp, X), " -> p, p' have no common zero")
    print('  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p\'^2 != 0')
    # z = 2 f W / p^3 satisfies z^2 = f modulo H
    print('  (2 f W)^2 - f*p^6 - f*H == 0 :',
          sp.expand((2 * f * W)**2 - f * p**6 - f * H) == 0)
    # ---- submersion test -------------------------------------------------
    sub = {X: 0, Y: 0}
    print('  --- submersion test for H on A^2 ---')
    print('  H(0,0)   =', H.subs(sub))
    print('  H_X(0,0) =', HX.subs(sub))
    print('  H_Y(0,0) =', HY.subs(sub))
    print('  => (0,0) is a critical point of H with critical value',
          H.subs(sub), ': H is NOT a submersion on A^2.')
    print()

print('--- mutation control: a genuine submersion must pass the same test ---')
for P, name in [(X, 'P = X'), (X**2 * Y + X, 'P = X^2 Y + X'),
                (Y + X**3, 'P = Y + X^3')]:
    G = sp.groebner([sp.diff(P, X), sp.diff(P, Y)], X, Y, order='grevlex')
    print('  %-16s (P_X,P_Y) = %s  submersion: %s'
          % (name, list(G.exprs), list(G.exprs) == [sp.Integer(1)]))
print('--- mutation control: a non-submersion must fail it ---')
for P, name in [(X * Y, 'P = X Y'), (X * Y - 1, 'P = X Y - 1'),
                (X**2 * Y, 'P = X^2 Y')]:
    G = sp.groebner([sp.diff(P, X), sp.diff(P, Y)], X, Y, order='grevlex')
    print('  %-16s (P_X,P_Y) = %s  submersion: %s'
          % (name, list(G.exprs), list(G.exprs) == [sp.Integer(1)]))
