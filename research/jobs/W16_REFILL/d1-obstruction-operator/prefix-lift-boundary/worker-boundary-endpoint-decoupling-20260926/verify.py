"""Exact full-array control separating the low endpoint from the boundary class."""
import sympy as S

s, t, u, c = S.symbols("s t u c")


def chart(f):
    return S.expand(S.cancel(f.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True)))


def coeff(f, j):
    return S.Poly(f, t).coeff_monomial(t**j)


# Start with the same complete nonreduced-divisor control used by the capsule.
H = s**6*t**3 + t**2
E = s**2*t*(s**3*t+s)**3
P0 = S.expand(H**2 + E)
Q0 = S.expand(H**3 + S.Rational(3, 2)*H*E)

# These are complete arrays in the unchanged source frame. The added terms are
# the literal generators c=s^3*t+s and t, both in I.
P = S.expand(P0 + (s**3*t+s))
Q = S.expand(Q0 + t)
S.Poly(chart(P), u, c)
S.Poly(chart(Q), u, c)
assert S.Poly(P, t).degree() == 6
assert S.Poly(Q, t).degree() == 9

# The top three P coefficients, all Q coefficients above degree one, and hence
# the common-root second correction are unchanged.
for j in range(2, 7):
    assert coeff(P, j) == coeff(P0, j)
for j in range(2, 10):
    assert coeff(Q, j) == coeff(Q0, j)
r, U = s**6, S.Integer(1)
assert coeff(P, 6) == r**2 and coeff(Q, 9) == r**3
assert coeff(P, 5) == 2*r*U and coeff(Q, 8) == 3*r**2*U
V = S.cancel((coeff(P, 4)-U**2)/(2*r))
assert V == s**5/2
V_inf = S.cancel(u**3*V.subs(s, 1/u))
assert V_inf == 1/(2*u**2)

# The low endpoint determinant is exactly the t^0 coefficient of J(P,Q).
a0, a1 = coeff(P, 0), coeff(P, 1)
b0, b1 = coeff(Q, 0), coeff(Q, 1)
endpoint = S.expand(S.diff(a0, s)*b1-a1*S.diff(b0, s))
J = S.expand(S.diff(P, s)*S.diff(Q, t)-S.diff(P, t)*S.diff(Q, s))
assert endpoint == 1 == coeff(J, 0)

# The same higher obstruction remains: the complete power residual misses R4,
# and the Jacobian is nonconstant despite its corrected low endpoint row.
W = S.expand(Q**2-P**3)
assert S.Poly(W, t).degree() == 14
assert coeff(W, 14) == -S.Rational(3, 4)*s**34
assert S.Poly(J, t).degree() == 10
assert len(S.Poly(J, s, t).terms()) == 40
assert coeff(J, 10) == S.Rational(27, 2)*s**27

print("PASS: complete P,Q lie in the unchanged literal intersection I")
print("PASS: same leading divisor r=s^6, common U=1, and V_inf=1/(2u^2)")
print("PASS: low endpoint determinant is 1 while the boundary class is unchanged")
print("NO-GO: deg_t(Q^2-P^3)=14 (required 5); J is nonconstant (40 terms)")
print("Scope: endpoint row alone does not kill the boundary class; no source verdict")
