import sympy as S

s, t = S.symbols('s t')
p = t**4 + t**3 - t + S.Rational(31, 64)
q = t**6 + S.Rational(3, 2)*t**5 + S.Rational(3, 8)*t**4 - S.Rational(25, 16)*t**3 + t/S.Integer(16)
r = -4*(876*t**2 + 1713*t + 1052)/2641
v = -3*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)/10564
T = (3069504*t**5 + 12772080*t**4 + 22111068*t**3 +
     19865535*t**2 + 9266128*t + 1508011)
U = 24*(876*t**2 + 1713*t + 1052)*T/18420660721
V = 9*(7008*t**4 + 17208*t**3 + 14392*t**2 - 571*t - 3872)*T/36841321442

# Taylor data for P=p+s*r+s^2*U+..., Q=q+s*v+s^2*V+...
W0 = S.expand(q**2-p**3)
W1 = S.expand(2*q*v-3*p**2*r)
assert S.degree(W0, t) == 7 and S.degree(W1, t) == 5
assert S.expand(r*S.diff(q,t)-S.diff(p,t)*v-1) == 0
assert S.expand(2*U*S.diff(q,t)-2*S.diff(p,t)*V + r*S.diff(v,t)-S.diff(r,t)*v) == 0
assert S.expand(r*S.diff(W0,t)-S.diff(p,t)*W1-2*q) == 0
assert p.subs(t,1) == p.subs(t,-1) == S.Rational(95,64)
assert q.subs(t,1) == q.subs(t,-1) == S.Rational(11,8)

# Literal source-ring realization in I=C[t,st,s^2*t,c], c=s+s^3*t.
c = s+s**3*t
P = S.expand(p+c*r+s**6*t**12+c**2*U)
Q = S.expand(q+c*v+s**9*t**18+c**2*V)
# Membership certificates: p,q,U,V in C[t]; c*r,c*v,c^2*U,c^2*V in (c);
# s^6*t^12=(s^2*t)^3*t^9 and s^9*t^18=(s^2*t)^4*(st)*t^13.
assert S.expand(P.subs(s,0)-p) == S.expand(Q.subs(s,0)-q) == 0
J = S.Poly(S.expand(S.diff(P,s)*S.diff(Q,t)-S.diff(P,t)*S.diff(Q,s)-1), s,t)
assert J.coeff_monomial(1) == J.coeff_monomial(s) == 0
W = S.Poly(S.expand(Q**2-P**3), t)
assert W.degree() == 33
assert W.coeff_monomial(t**33) == -S.Rational(193599756288,18420660721)*s**18
assert all(W.coeff_monomial(t**j) == 0 for j in range(34,37))
assert J.coeff_monomial(s**2) == -S.Rational(70424856,6974881)
print('PASS: line collision; W0/W1 support; J coefficients x^0,x^1; bracket identity; literal-I representation.')
print('Next failures in this particular extension: [t^33](Q^2-P^3)=', W.coeff_monomial(t**33),
      '; [s^2 t^0](J-1)=', J.coeff_monomial(s**2))
