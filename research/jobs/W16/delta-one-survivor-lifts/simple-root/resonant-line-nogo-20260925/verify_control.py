import sympy as s

x, t = s.symbols('s t')
p = t**4 + t**3 - t + s.Rational(31, 64)
q = t**6 + s.Rational(3, 2)*t**5 + s.Rational(3, 8)*t**4 - s.Rational(25, 16)*t**3 + s.Rational(1, 16)*t
r = -4*(876*t**2 + 1713*t + 1052)/2641
v = -3*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)/10564
assert p.subs(t, 1) == p.subs(t, -1) == s.Rational(95, 64)
assert q.subs(t, 1) == q.subs(t, -1) == s.Rational(11, 8)
assert s.expand(r*s.diff(q, t) - s.diff(p, t)*v) == 1
assert s.degree(s.expand(q**2-p**3), t) == 7
c = x + x**3*t
P = s.expand(p + c*r + x**6*t**12)
Q = s.expand(q + c*v + x**9*t**18)
W = s.Poly(s.expand(Q**2-P**3), t)
assert W.degree() == 28
assert W.coeff_monomial(t**28) == -3*x**12
assert all(W.coeff_monomial(t**j) == 0 for j in range(29, 37))
J = s.expand(s.diff(P, x)*s.diff(Q, t)-s.diff(P, t)*s.diff(Q, x))
assert s.expand(J.subs(x, 0)-1) == 0
assert s.Poly(s.expand(J-1), x, t).coeff_monomial(x*t**0) == s.Rational(6852, 2641)
assert s.expand(P.subs(x,0)-p) == s.expand(Q.subs(x,0)-q) == 0
print('exact line collision, line Jacobian, membership form, and first global R/J failures verified')
