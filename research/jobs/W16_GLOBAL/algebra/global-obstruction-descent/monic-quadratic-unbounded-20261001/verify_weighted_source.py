"""Direct exact behavioral checks; universal proofs are in the adjacent notes."""
import sympy as s

u, c, v, t, T, al, a = s.symbols('u c v t T al a')
mm, dd = s.symbols('m d', integer=True, positive=True)


def jac(A, B, first=u):
    return s.expand(s.diff(A, first)*s.diff(B, c)-s.diff(A, c)*s.diff(B, first))


for m in range(1, 5):
    d = 2*m+2
    Av = c**d*v**2+c*v
    Bv = 0
    for k in range(m+1):
        coef = -s.binomial(m, k)*(-s.Rational(1, 2))**(m-k)/m
        for ell in range(k, 2*k+2):
            if ell > k:
                coef *= s.Rational(2*(2*k+2-ell), 2*ell-2*k-1)
            Bv += coef*c**((2*m+1)*ell-m*(2*k+1))*v**ell
    A = s.expand(Av.subs(v, u+1/(2*c)))
    B = s.expand(Bv.subs(v, u+1/(2*c)))
    s.Poly(A, u, c)
    s.Poly(B, u, c)
    assert jac(A, B) == u**m
    assert jac(A, B+u) != u**m
    assert s.expand((c+c**(2*m+1))**2-4*c**d*A.subs(u, 0)) == c**2
    assert s.simplify(A.subs({u: -t/2, c: 1/t}, simultaneous=True)) == 0
    assert s.simplify(B.subs({u: -t/2, c: 1/t}, simultaneous=True)) == -(-s.Rational(1, 2))**m*t**m/m
    print('PASS direct counterfamily, mutation and escape checks m=', m)

# Independent chain-rule calculation of the three core operator formulas.
F = s.Function('F')
for d, sig, power, pref in [(1, 0, mm-1, 1), (2, 0, mm, c), (dd, 1, mm, 1)]:
    core = al*c**d*u**2+a*c**sig*u
    tv = c**(d-sig)*u
    H = pref*u**power*F(tv)
    actual = jac(core, H)/u**mm
    if sig == 1:
        expected = (d-2)*tv*(al*tv+a)*s.Subs(s.Derivative(F(T), T), T, tv)-mm*(d*al*tv+a)*F(tv)
    elif d == 1:
        expected = (al*tv+a)*s.Subs(s.Derivative(F(T), T), T, tv)-al*(mm-1)*F(tv)
    else:
        expected = (a-2*al*(mm-1)*tv)*F(tv)+2*tv*(al*tv+a)*s.Subs(s.Derivative(F(T), T), T, tv)
    assert s.simplify(actual-expected) == 0
print('PASS three symbolic core differential identities')
