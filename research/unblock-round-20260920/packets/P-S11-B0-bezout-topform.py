"""S11-B0-bezout, script 3: the leading forms of the eigenfield pair.
Claim (L3): if the top forms of P,Q are p = c*h^(a/d), q = c'*h^(b/d) with
h a form of degree d, a=deg P, b=deg Q, d=gcd(a,b), then the degree-(a+b-1)
parts of  F = S_x = r Q_x P - s P_x Q  and  G = S_y+(r+s)x = r Q_y P - s P_y Q
are
    F_(a+b-1) =  (c c' (s a - r b)/d) h^((a+b)/d - 1) h_x
    G_(a+b-1) = -(c c' (s a - r b)/d) h^((a+b)/d - 1) h_y .
In particular both vanish iff  s a = r b  (resonance) ; and their gcd always
contains h^((a+b)/d - 1).
"""
import sympy as sp
x, y, r, s, c1, c2 = sp.symbols('x y r s c1 c2')


def toppart(f, deg):
    P = sp.Poly(f, x, y)
    return sp.expand(sum(cf*x**m[0]*y**m[1]
                         for m, cf in zip(P.monoms(), P.coeffs())
                         if sum(m) == deg))


def test(h, d, ka, kb, lower_P, lower_Q):
    a, b = d*ka, d*kb
    P = sp.expand(c1*h**ka + lower_P)
    Q = sp.expand(c2*h**kb + lower_Q)
    F = sp.expand(r*sp.diff(Q, x)*P - s*sp.diff(P, x)*Q)
    G = sp.expand(r*sp.diff(Q, y)*P - s*sp.diff(P, y)*Q)
    pref = c1*c2*(r*kb - s*ka)
    predF = sp.expand(pref*h**(ka+kb-1)*sp.diff(h, x))
    predG = sp.expand(pref*h**(ka+kb-1)*sp.diff(h, y))
    print('  h =', h, ' deg h =', d, ' a =', a, ' b =', b,
          ' ka =', ka, ' kb =', kb)
    print('  F_top - predicted =', sp.simplify(toppart(F, a+b-1) - predF))
    print('  G_top - predicted =', sp.simplify(toppart(G, a+b-1) - predG))
    print('  resonance r*b = s*a  =>  both predicted top parts vanish:',
          sp.simplify(predF.subs(s, sp.Rational(r*b, a) if False else r*b/a)) == 0
          and sp.simplify(predG.subs(s, r*b/a)) == 0)
    print('  gcd(F_top,G_top) divisible by h^(ka+kb-1)? ',
          sp.simplify(sp.rem(sp.Poly(sp.gcd(toppart(F, a+b-1), toppart(G, a+b-1)), x, y),
                             sp.Poly(h**(ka+kb-1), x, y))) == 0
          if (toppart(F, a+b-1) != 0 and toppart(G, a+b-1) != 0) else 'top parts vanish')


print('sympy', sp.__version__)
print('T1 h = x^2+x*y+y^2, P ~ h, Q ~ h^2  (a=2,b=4,d=2)')
test(x**2 + x*y + y**2, 2, 1, 2, y, x*y**2 + 1)
print('T2 h = y (so h_x = 0), P ~ h^2, Q ~ h^4  [the automorphism control shape]')
test(y, 1, 2, 4, x, x**2 + 2*x*y**2)
print('T3 h = x, P ~ h, Q ~ h^3  [the shear control shape]')
test(x, 1, 1, 3, y, y)
print('T4 h = x^3 - y^3 + x*y^2, P ~ h^2, Q ~ h^3 (a=6,b=9,d=3)')
test(x**3 - y**3 + x*y**2, 3, 2, 3, x*y, y**5)
