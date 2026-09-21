# make_nongeneric.py -- construct non-generic no-fold controls for falsification (c):
#  C25: p = t^2 + t^3, q = int A p' with A = a0 + a1 t + t^2 chosen so that the cusp at t = 0 has type (2,5)
#       (the w^3 coefficient of the odd Puiseux part vanishes; w^2 = p), the other critical point t = -2/3 ordinary;
#  H5:  (t^5 + 5t^3, 5t^7 + 21t^5): a (3,5) unibranch point at t = 0 (p' has a double root), two A2 cusps.
# Prints the pairs and the W2 certificate (which must FAIL: these are outside U_{n,s}).
import sympy as sp
from gen_curves import certify
t, w, a0, a1 = sp.symbols('t w a0 a1')
p = t**2 + t**3
A = a0 + a1*t + t**2
q = sp.integrate(sp.expand(A * sp.diff(p, t)), t)
# Puiseux: t as a series in w with p(t) = w^2:  t = w - w^2/2 + ... (solve t^2 + t^3 = w^2)
ser = w
for _ in range(6):
    ser = sp.series(w * (1 + ser)**sp.Rational(-1, 2), w, 0, 7).removeO()
tw = sp.expand(ser)
qw = sp.series(q.subs(t, tw), w, 0, 7).removeO()
c3 = sp.expand(qw).coeff(w, 3); c5 = sp.expand(qw).coeff(w, 5)
sol = sp.solve([c3], [a0, a1], dict=True)
print("t(w) =", tw); print("odd coefficients: w^3:", sp.factor(c3), " w^5:", sp.factor(c5))
print("solutions of c3 = 0:", sol)
# pick a1 = 1 and solve for a0
s0 = sp.solve(c3.subs(a1, 1), a0)
print("a1 = 1 -> a0 =", s0)
for a0v in s0:
    qq = sp.expand(q.subs({a0: a0v, a1: 1}))
    den = sp.lcm([sp.fraction(sp.together(c))[1] for c in sp.Poly(qq, t).all_coeffs()])
    qq = sp.expand(qq * den)
    print("C25: p =", p, "; q =", qq, "; w^5 coeff:", c5.subs({a0: a0v, a1: 1}), "; certificate:", certify(p, qq))
pH = t**5 + 5*t**3; qH = 5*t**7 + 21*t**5
print("H5: p =", pH, "; q =", qH, "; certificate:", certify(pH, qH))
pF = t**4 - t**2; qF = 12*t**5 - 10*t**3
print("F4: certificate:", certify(pF, qF))
pH3 = t**5 + 5*t**3; qH3 = 10*t**6 + 45*t**4
print("H3: certificate:", certify(pH3, qH3))
