import sympy as s

p, q, v, t, dq = s.symbols("p q v t qprime")

I = 24*v*(q + 1) - 12*p**2
K = 3*v**2 - 24*p*q**2 - 24*p*q

res = s.factor(s.resultant(I, K, v))
expected = 432*p*(p**3 - 32*q**4 - 96*q**3 - 96*q**2 - 32*q)
assert s.expand(res - expected) == 0
assert s.expand(I.subs({p: 0, v: 0})) == 0
assert s.expand(K.subs({p: 0, v: 0})) == 0

# Derive the form from the literal restricted F,G rather than copying
# equation (10.3).
F = t**4 + q*t
G = (t**6 + s.Rational(3, 2)*q*t**3 + s.Rational(3, 8)*q**2
     + t**3 + s.Rational(3, 4)*q)
jac_qt = s.expand(s.diff(F, q)*s.diff(G, t)
                  - s.diff(F, t)*s.diff(G, q))
expected_jac_qt = -s.Rational(3, 4)*q*(q + 1)
assert s.expand(jac_qt - expected_jac_qt) == 0
omega = s.expand(jac_qt*dq)
assert s.expand(omega + s.Rational(3, 4)*q*(q + 1)*dq) == 0

# Behavioral mutation: deleting the B3 contribution must change the
# restricted Jacobian.
G_mutant = G - t**3 - s.Rational(3, 4)*q
mutant_jac = s.expand(s.diff(F, q)*s.diff(G_mutant, t)
                      - s.diff(F, t)*s.diff(G_mutant, q))
assert s.expand(mutant_jac - expected_jac_qt) != 0

print("PASS coefficient-curve factor, literal Jacobian form, and mutation")
