"""Full power-array test for the fixed nonzero boundary-class representative."""
import sympy as S

s, t, u, c = S.symbols("s t u c")


def chart(f):
    return S.cancel(f.subs({s: 1/u, t: u**3*c-u**2}, simultaneous=True))


def tc(f, n):
    return S.Poly(S.expand(f), t).coeff_monomial(t**n)


# Keep the exact nonzero boundary principal-part representative from the prior
# control, with the same source frame and complete P-array.
H = s**6*t**3 + t**2
E = s**2*t*(s**3*t+s)**3
P = S.expand(H**2+E)
assert S.Poly(chart(P), u, c)
assert tc(P, 6) == s**12 and tc(P, 5) == 2*s**6
V = S.cancel((tc(P, 4)-1)/(2*s**6))
assert V == s**5/2
assert S.cancel(u**3*V.subs(s, 1/u)) == 1/(2*u**2)

# If Q is a polynomial of degree 9 and deg_t(Q^2-P^3)<=5, its coefficients
# q_9,...,q_2 are forced successively by the required rows t^18,...,t^11.
# q_9 and q_8 are the exact leading and shared first-face coefficients.
q = {9: s**18, 8: 3*s**12}
for j in range(7, 1, -1):
    partial = sum(q[i]*t**i for i in q)
    # The t^(9+j) row is linear in q_j with coefficient 2*q_9.
    known = tc(S.expand(partial**2-P**3), 9+j)
    qj = S.cancel(-known/(2*q[9]))
    q[j] = S.factor(qj)
    assert tc(S.expand((partial+qj*t**j)**2-P**3), 9+j) == 0

for j in range(9, 2, -1):
    assert S.denom(S.cancel(q[j])) == 1
assert S.denom(S.cancel(q[2])) == 16*s**2
assert S.limit(s**2*q[2], s, 0) == -S.Rational(3, 8)

# Exact row certificate: the t^11 equation forces a pole in q_2, so no
# polynomial Q with these fixed P, top coefficients, and required defect exists.
Qprefix = sum(q[i]*t**i for i in q)
assert tc(S.expand(Qprefix**2-P**3), 11) == 0
assert S.cancel(q[2] + 3*(3*s**15-40*s**12-s**11+30*s**8-12*s**4+2)/(16*s**2)) == 0
assert S.denom(S.cancel(q[2])) != 1

print("PASS: fixed boundary representative has V_inf=1/(2u^2)")
print("PASS: required power rows force polynomial q_9,...,q_3")
print("NO-GO: row t^11 forces q_2 with pole -3/(8s^2); Q cannot be polynomial")
print("Scope: fixed P representative only; no general boundary-class vanishing claim")
