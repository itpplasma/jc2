#!/usr/bin/env python3
"""Exact two-root sample for the coupled R2 and top P/Q membership caps."""

import sympy as sp


s, u = sp.symbols("s u")
a, b = sp.Integer(2), sp.Integer(5)
d, h, k = 4, 3, 2
p, q = d * h, d * k
L = h * k - h - k
w = d * L + 2
rho = (s - a) ** 5 * (s - b)
A0, B0 = rho ** (p // 2), rho ** (q // 2)

# Keep both roots and the original marked coordinate s.  These are the
# reviewed two-root orders, strengthened only as in the R2 continuation.
ua = max(5 * (p - w) // 2, 5 * d * (h - k) // 2, (5 * p + 3) // 4)
vb = max((p - w) // 2, d * (h - k) // 2, (p + 3) // 4)
N = 3 * p - 2 - ua - vb
assert (ua, vb, N) == (15, 3, 16)
A1 = p * (s - a) ** ua * (s - b) ** vb * s**N

# For k<h, direct R2 coefficient extraction gives
# A2=((h-k)/(2h))*A1^2/A0 + rho^((p-q)/2)*K, B2=(k/h)*K.
C = sp.cancel(A1**2 / A0)
R = rho ** ((p - q) // 2)
c = sp.Rational(h - k, 2 * h)
K = 42 * s ** (3 * q - 4) + 1260 * s ** (3 * q - 5)
A2 = sp.expand(c * C + R * K)
B1 = sp.cancel(sp.Rational(k, h) * rho ** ((q - p) // 2) * A1)
B2 = sp.Rational(k, h) * K


def has_negative_u_power(expr):
    for term in sp.Add.make_args(sp.expand(expr)):
        exponent = sp.sympify(sp.sympify(term).as_powers_dict().get(u, 0))
        if exponent.is_negative is True:
            return True
    return False


def top_h1(A0_, A1_, n):
    return sp.expand(
        u ** (3 * n - 3) * A1_.subs(s, 1 / u)
        - n * u ** (3 * n - 1) * A0_.subs(s, 1 / u)
    )


def top_h2(A0_, A1_, A2_, n):
    return sp.expand(
        u ** (3 * n - 6) * A2_.subs(s, 1 / u)
        - (n - 1) * u ** (3 * n - 4) * A1_.subs(s, 1 / u)
        + sp.binomial(n, 2) * u ** (3 * n - 2) * A0_.subs(s, 1 / u)
    )


lam = sp.Integer(1)
R2 = sp.expand(
    h * B0 ** (h - 1) * B2
    + sp.binomial(h, 2) * B0 ** (h - 2) * B1**2
    - lam * k * A0 ** (k - 1) * A2
    - lam * sp.binomial(k, 2) * A0 ** (k - 2) * A1**2
)
assert R2 == 0
assert not has_negative_u_power(top_h1(A0, A1, p))
assert not has_negative_u_power(top_h2(A0, A1, A2, p))
assert not has_negative_u_power(top_h1(B0, B1, q))
assert not has_negative_u_power(top_h2(B0, B1, B2, q))
assert all(sp.Poly(f, s).degree() >= 0 for f in (A0, A1, A2, B0, B1, B2))

# A one-unit mutation of K's next coefficient preserves R2, but violates
# both literal H_(p-2) and H_(q-2) rows (negative u-power survives).
K_bad = K + s ** (3 * q - 5)
A2_bad = sp.expand(c * C + R * K_bad)
B2_bad = sp.Rational(k, h) * K_bad
R2_bad = sp.expand(
    h * B0 ** (h - 1) * B2_bad
    + sp.binomial(h, 2) * B0 ** (h - 2) * B1**2
    - lam * k * A0 ** (k - 1) * A2_bad
    - lam * sp.binomial(k, 2) * A0 ** (k - 2) * A1**2
)
assert R2_bad == 0
assert has_negative_u_power(top_h2(A0, A1, A2_bad, p))
assert has_negative_u_power(top_h2(B0, B1, B2_bad, q))

print(
    f"R2 and literal H_(p-1), H_(p-2), H_(q-1), H_(q-2) pass; "
    f"mutated next coefficient preserves R2 and fails both second caps; "
    f"sample=(d,h,k,a,b)=({d},{h},{k},{a},{b}), (p,q,w)=({p},{q},{w})"
)
