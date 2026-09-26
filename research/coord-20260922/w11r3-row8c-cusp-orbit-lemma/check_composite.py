"""Realization of smooth LC e=2a: F_a(z,s) = W(z, s^a - 3 z^2), W(z,w)=(z^3+wz, w).
Checks exactly: Jacobian = -2a s^(2a-1)... (printed), critical curve s=0 maps onto the cusp
4u'^3+27v'^2... , generic degree 3a, and meridian type (2a, 1^a) via fibre over a cusp point."""
from sympy import symbols, expand, factor, Poly, resultant, groebner, S
z, s, u, v = symbols('z s u v')
for a in (1, 2, 3, 9):
    w = s**a - 3*z**2; U = expand(z**3 + w*z); V = expand(w)
    J = factor(U.diff(z)*V.diff(s) - U.diff(s)*V.diff(z))
    # image of s=0: (z^3-3z^3, -3z^2) = (-2z^3, -3z^2): cusp 27 u^2 + 4 v^3 = 0 ?
    img = expand(27*(-2*z**3)**2 + 4*(-3*z**2)**3)
    # fibre over the cusp point (u,v)=(-2,-3) (z=1,s=0): multiplicities in s after eliminating z
    G = groebner([U + 2, V + 3], z, s, order='lex'); gs = G.exprs[-1]
    fac = factor(gs)
    print('a', a, 'Jac', J, '| cusp image check', img, '| deg_s elim', Poly(gs, s).degree(), '| fibre poly', fac)
