"""Exact check of the d=6 first support-cut control in result.md."""

import sympy as sp

s, t, z = sp.symbols("s t z")
c = -3 * s**2 + 2 * s + 2
u = sp.Rational(-1844647168, 43046721)
v = sp.Rational(-3313410560, 129140163)
A = -s**17 + u * s + v
U = sp.cancel((-2 * A + sp.Rational(2, 9) * (s + 1) * sp.diff(A, s)) / c)
V = sp.cancel((-2 * A + sp.Rational(1, 3) * s**2 * sp.diff(A, s)) / c)
assert sp.Poly(c * U - (-2 * A + sp.Rational(2, 9) * (s + 1) * sp.diff(A, s)), s).is_zero
assert sp.Poly(c * V - (-2 * A + sp.Rational(1, 3) * s**2 * sp.diff(A, s)), s).is_zero
assert sp.Poly(V - U + sp.diff(A, s) / 9, s).is_zero
assert (sp.degree(U, s), sp.degree(V, s)) == (15, 16)

chi = s + s**3 * t
y = s**2 * t
L = sp.expand(chi * sum((-y) ** j for j in range(8)))
assert sp.Poly(L - (s - s**17 * t**8), t, s).is_zero
rho = s**9 * (s - 1) ** 3
P = sp.expand(L + (A + s**17) * t**8 + U * t**9 + rho**2 * t**12)
Q = sp.expand(L + 1 + t + (A + s**17) * t**8 + V * t**9 + rho**3 * t**18)


def check_membership(F, N):
    coeffs = sp.Poly(F, t)
    for j in range(N + 1):
        H = sum(
            (-1) ** (n - j)
            * sp.binomial(n, j)
            * z ** (2 * n + j)
            * coeffs.coeff_monomial(t**n).subs(s, 1 / z)
            for n in range(j, N + 1)
        )
        assert sp.Poly(sp.cancel(H), z, domain=sp.QQ).is_univariate
        sp.Poly(sp.cancel(H), z, domain=sp.QQ)


check_membership(P, 12)
check_membership(Q, 18)
W_expr = sp.expand(Q**2 - P**3)
W = sp.Poly(W_expr, t)
check_membership(W_expr, W.degree())
assert W.degree() > 8

J_expr = sp.expand(sp.diff(P, s) * sp.diff(Q, t) - sp.diff(P, t) * sp.diff(Q, s))
J = sp.Poly(J_expr, t)
for n in range(9):
    assert sp.Poly(J.coeff_monomial(t**n) - (1 if n == 0 else 0), s).is_zero

PC, QC = sp.Poly(P, t), sp.Poly(Q, t)
def coefficient(poly, n):
    return poly.coeff_monomial(t**n)


def ell(n):
    p_low = sum(coefficient(PC, i) * t**i for i in range(n))
    q_low = sum(coefficient(QC, i) * t**i for i in range(n))
    return sp.Poly(q_low**2 - p_low**3, t).coeff_monomial(t**n)


def jrow(n):
    return sp.expand(
        sum(
            (n - i) * sp.diff(coefficient(PC, i), s) * coefficient(QC, n - i)
            - i * coefficient(PC, i) * sp.diff(coefficient(QC, n - i), s)
            for i in range(1, n)
        )
    )


a0, b0 = coefficient(PC, 0), coefficient(QC, 0)
for n in range(1, 10):
    tau = (1 if n == 1 else 0) - jrow(n)
    R = coefficient(W, n) - ell(n)
    an, bn = coefficient(PC, n), coefficient(QC, n)
    assert sp.Poly(R - (2 * b0 * bn - 3 * a0**2 * an), s).is_zero
    assert sp.Poly(n * (sp.diff(a0, s) * bn - an * sp.diff(b0, s)) - tau, s).is_zero
    assert sp.Poly(c * an - (sp.diff(a0, s) * R - sp.Rational(2, n) * b0 * tau), s).is_zero
    assert sp.Poly(c * bn - (sp.diff(b0, s) * R - sp.Rational(3, n) * a0**2 * tau), s).is_zero

assert sp.Poly(coefficient(W, 9), s).is_zero
assert sp.Poly(coefficient(W, 10), s).is_zero is False
r = sp.expand(b0**2 - a0**3)
assert sp.Poly(r - (-s**3 + s**2 + 2 * s + 1), s).is_zero
assert sp.Poly(c - sp.diff(r, s), s).is_zero
assert sp.Poly(2 * a0 * sp.diff(b0, s) - 3 * b0 * sp.diff(a0, s) + s + 3, s).is_zero

print("P,Q H rows and actual-degree W H rows pass; deg_t(W)=", W.degree())
print("J[t^0..t^8]=(1,0,...,0); B_n and its r'-cokernel forms pass for n=1..9")
print("g_9=0; g_10!=0; this is a finite same-array control, not a full pair")
