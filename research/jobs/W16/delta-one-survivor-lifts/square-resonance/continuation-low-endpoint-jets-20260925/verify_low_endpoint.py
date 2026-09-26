"""Exact check of the square-resonance endpoint-local control."""
import sympy as sp

s, t, U, kappa, lam = sp.symbols("s t U kappa lambda", nonzero=True)
c = s + s**3 * t
P = sp.expand(c - s * t * c**2)
Q = kappa * t

assert P == s - 2 * s**5 * t**2 - s**7 * t**3
assert sp.Poly(P, t).degree() == 3
assert sp.Poly(Q, t).degree() == 1

f, a1 = sp.expand(P).coeff(t, 0), sp.expand(P).coeff(t, 1)
g, b1 = sp.expand(Q).coeff(t, 0), sp.expand(Q).coeff(t, 1)
assert (f, a1, g, b1) == (s, 0, 0, kappa)
assert sp.diff(f, s) * b1 - a1 * sp.diff(g, s) == kappa

# Membership rows, with the source-degree sample bounds p=6, q=9 and zero padding.
for degree, poly in ((6, P), (9, Q)):
    for j in range(degree + 1):
        row = 0
        for ell in range(j, degree + 1):
            coeff = sp.expand(poly).coeff(t, ell)
            row += (-1) ** (ell - j) * sp.binomial(ell, j) * U ** (2 * ell + j) * coeff.subs(s, 1 / U)
        sp.Poly(sp.expand(row), U, domain="EX")

# Same-pair power coefficients and the low chain row at h=2, k=3.
W = sp.expand(Q**2 - lam * P**3)
W0, W1 = W.coeff(t, 0), W.coeff(t, 1)
assert sp.simplify(W0 + lam * s**3) == 0
assert W1 == 0
assert sp.diff(f, s) * W1 - a1 * sp.diff(W0, s) == 2 * kappa * g

# Explicit failure of the target support at the source-minimal sample.
d, h, k = 3, 2, 3
p, q = d * h, d * k
w = d * (h * k - h - k) + 2
assert (p, q, w) == (6, 9, 5)
assert sp.Poly(W, t).degree() == 9
assert sp.Poly(W, t).LC() == lam * s**21

print("PASS: endpoint Bezout row, same-pair W0/W1, padded H rows, and exact carrier mismatch")
print("LIMIT: local control does not have target p,q leading profiles or full W support")
