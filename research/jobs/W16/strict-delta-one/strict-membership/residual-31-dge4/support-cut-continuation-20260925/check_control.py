"""Exact SymPy check of the scoped n=w+1 control in result.md."""

import sympy as sp

s, t, z = sp.symbols("s t z")
c = -3 * s**2 + 2 * s + 2
u = sp.Rational(-10571456, 531441)
v = sp.Rational(-45371264, 3720087)
A = -s**13 + u * s + v
U = sp.cancel((-2 * A + sp.Rational(2, 7) * (s + 1) * sp.diff(A, s)) / c)
V = sp.cancel(U - sp.diff(A, s) / 7)
assert sp.Poly(U, s).degree() == 11
assert sp.Poly(V, s).degree() == 12

chi = s + s**3 * t
y = s**2 * t
rho = s**6 * (s - 1) ** 2
L = sp.expand(chi * sum((-y) ** j for j in range(6)))
P = sp.expand(L + (A + s**13) * t**6 + U * t**7 + t**8 * rho**2)
Q = sp.expand(L + 1 + t + (A + s**13) * t**6 + V * t**7 + t**12 * rho**3)
assert sp.expand(L - (s - s**13 * t**6)) == 0

def check_membership(F, N):
    coefficients = sp.Poly(F, t)
    for j in range(N + 1):
        H = sum(
            (-1) ** (n - j)
            * sp.binomial(n, j)
            * z ** (2 * n + j)
            * coefficients.coeff_monomial(t**n).subs(s, 1 / z)
            for n in range(j, N + 1)
        )
        sp.Poly(sp.cancel(H), z, domain=sp.QQ.frac_field(s))


check_membership(P, 8)
check_membership(Q, 12)

W_expr = sp.expand(Q**2 - P**3)
W = sp.Poly(W_expr, t)
check_membership(W_expr, W.degree())
assert W.degree() == 23

J_expr = sp.expand(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s))
J = sp.Poly(J_expr, t)
for n in range(7):
    assert sp.expand(J.coeff_monomial(t**n) - (1 if n == 0 else 0)) == 0
assert sp.Poly(J.coeff_monomial(t**7), s).is_zero is False

a = sp.Poly(P, t)
b = sp.Poly(Q, t)
def coeff(poly, n):
    return poly.coeff_monomial(t**n)


def ell(n):
    P_low = sum(coeff(a, i) * t**i for i in range(n))
    Q_low = sum(coeff(b, i) * t**i for i in range(n))
    return sp.Poly(sp.expand(Q_low**2 - P_low**3), t).coeff_monomial(t**n)


def jrow(n):
    return sp.expand(
        sum(
            (n - i) * sp.diff(coeff(a, i), s) * coeff(b, n - i)
            - i * coeff(a, i) * sp.diff(coeff(b, n - i), s)
            for i in range(1, n)
        )
    )


a0, b0 = coeff(a, 0), coeff(b, 0)
for n in range(1, 8):
    j_n = jrow(n)
    tau = (1 if n == 1 else 0) - j_n
    R = coeff(W, n) - ell(n)
    assert sp.expand(R - (2 * b0 * coeff(b, n) - 3 * a0**2 * coeff(a, n))) == 0
    assert sp.expand(n * (sp.diff(a0, s) * coeff(b, n) - coeff(a, n) * sp.diff(b0, s)) - tau) == 0
    assert sp.expand(c * coeff(a, n) - (sp.diff(a0, s) * R - sp.Rational(2, n) * b0 * tau)) == 0
    assert sp.expand(c * coeff(b, n) - (sp.diff(b0, s) * R - sp.Rational(3, n) * a0**2 * tau)) == 0

r = sp.expand(b0**2 - a0**3)
c2 = sp.expand(2 * a0 * sp.diff(b0, s) - 3 * b0 * sp.diff(a0, s))
assert sp.expand(c2 + s + 3) == 0
assert sp.expand(b0 * c2 - (a0 * sp.diff(r, s) - 3 * r * sp.diff(a0, s))) == 0
assert sp.expand(a0**2 * c2 - (b0 * sp.diff(r, s) - 2 * r * sp.diff(b0, s))) == 0
assert sp.expand(coeff(W, 7)) == 0
assert sp.expand(coeff(W, 8) - (2 * V - 3 * s**2 * rho**2)) == 0
assert sp.Poly(coeff(W, 8), s).is_zero is False

print("all P,Q H rows; all actual-degree W H rows; B_n power/Jacobian rows n=1..7 pass")
print("g_7=0; g_8!=0; J[t^0..t^6]=1,0,...,0; J[t^7]!=0")
