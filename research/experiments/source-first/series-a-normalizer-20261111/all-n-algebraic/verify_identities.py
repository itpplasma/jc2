# Exact checks (sympy) of the identities used in attempt.md.  theta = r d/dr, L = 1 - 2 theta.
import sympy as sp
r = sp.symbols('r')
th = lambda f: sp.expand(r*sp.diff(f, r))
def poly(name, lo, hi): return sum(sp.Symbol('%s%d' % (name, j))*r**j for j in range(lo, hi+1))
ok = True
def check(label, expr):
    global ok
    z = sp.expand(expr) == 0; ok &= z; print('%-58s %s' % (label, z))
n = 3; d = 2*n+1
K = 1 + poly('k', 1, d); be = poly('b', 1, n); g = r*be**2; U = K + g
III = 3*(K**2 - K - r) - 2*U*sp.diff(r*U - r, r)
# (1) (III) <=> K*LK - K - 3r = 2(2+theta)(K g) - 2g + (2+theta)(g^2)
A = K*(K - 2*th(K)) - K - 3*r - (2*(2*K*g + th(K*g)) - 2*g + (2*g**2 + th(g**2)))
check('(III) = form (IIIg)', III - A)
# (2) (2+theta)(g^2) = 4 r^2 beta^3 (r beta)'
check('(2+theta)(g^2) = 4 r^2 beta^3 (r beta)\'', 2*g**2 + th(g**2) - 4*r**2*be**3*sp.diff(r*be, r))
# (3) Artin-Schreier form, g arbitrary: k1 + k1^2 = r + (2/3)(1+Y)(1+theta)Y, k1 = K-1, Y = U-1
Ug = 1 + poly('u', 1, d); k1 = K - 1; Y = Ug - 1
IIIg = 3*(K**2 - K - r) - 2*Ug*sp.diff(r*Ug - r, r)
check('(III) = 3*(AS form)', IIIg - 3*(k1 + k1**2 - r - sp.Rational(2, 3)*(1 + Y)*(Y + th(Y))))
# (4) parity split, g arbitrary.  Ke,Ko,Ue,Uo even/odd parts; B1 = (r Uo)'/2
ev = lambda f: sp.expand((f + f.subs(r, -r))/2); od = lambda f: sp.expand((f - f.subs(r, -r))/2)
Ke, Ko, Ue, Uo = ev(K), od(K), ev(Ug), od(Ug); Cp, Pp = Ke - 1, Ue - 1; B1 = sp.diff(r*Uo, r)/2
O = 3*(Ko - r) + 6*Cp*Ko - 4*B1 - 2*(2*Pp*Uo + th(Pp*Uo))
E = 3*Ke*Cp + 3*Ko**2 - 2*Ue*(Pp + th(Pp)) - 4*Uo*B1
check('odd part of (III)  = (O)', od(IIIg) - O)
check('even part of (III) = (E)', ev(IIIg) - E)
# (5) Keller system: (III) <=> (I),(II) with V := (U - 1 - 2 r U' - 6 g)/(3 r)
V3r = U - 1 - 2*r*sp.diff(U, r) - 6*g
check('3r*(U V - (1 - b^2 - r b^4)) = (III), V from (II)', U*V3r - 3*r*(1 - be**2 - r*be**4) - III)
# (6) coefficient equations E_m: 3[K^2]_m - 3k_m - 3[m=1] = (m+2)[U^2]_m - 2u_m
P1 = sp.Poly(sp.expand(IIIg), r); K2 = sp.Poly(sp.expand(K**2), r); U2 = sp.Poly(sp.expand(Ug**2), r)
kc = sp.Poly(K, r); uc = sp.Poly(Ug, r)
good = all(sp.expand(P1.coeff_monomial(r**m) - (3*K2.coeff_monomial(r**m) - 3*kc.coeff_monomial(r**m) - (3 if m == 1 else 0)
            - (m+2)*U2.coeff_monomial(r**m) + 2*uc.coeff_monomial(r**m))) == 0 for m in range(0, 2*d+1))
ok &= good; print('%-58s %s' % ('coefficient form E_m, 0 <= m <= 2d', good))
print('ALL OK' if ok else 'FAILURE')
