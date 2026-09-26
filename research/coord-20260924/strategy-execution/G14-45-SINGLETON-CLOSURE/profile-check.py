#!/usr/bin/env python3
"""Exact symbolic replay for the non-Keller quartic/quintic profile control."""

import sympy as sp

T, Z, S, R = sp.symbols("T Z S R")
p = T**4 - sp.Rational(16, 3) * T**3 + 6 * T**2
q = p + T**5

assert sp.factor(sp.diff(p, T)) == 4 * T * (T - 1) * (T - 3)
assert [p.subs(T, c) for c in (0, 1, 3)] == [0, sp.Rational(5, 3), -9]
for c, expected in ((0, T**2), (1, T - 1), (3, T - 3)):
    g = sp.gcd(sp.Poly(p - p.subs(T, c), T), sp.Poly(q - q.subs(T, c), T))
    assert sp.factor(g.as_expr()) == expected

# Equal-image equations in elementary symmetric variables s=t+z,r=tz.
A = S**3 - sp.Rational(16, 3) * S**2 + 6 * S + (sp.Rational(16, 3) - 2 * S) * R
B = A + S**4 - 3 * R * S**2 + R**2
H = 9 * S**4 - 144 * S**3 + 472 * S**2 - 288 * S - 324
assert sp.factor(sp.resultant(A, B, R) + S**2 * H / 9) == 0
assert sp.gcd(sp.Poly(H, S), sp.Poly(sp.diff(H, S), S)).as_expr() == 1
assert sp.gcd(sp.Poly(H, S), sp.Poly(S * (S - 2) * (S - 6) * (3 * S - 8), S)).as_expr() == 1

r_of_s = S * (3 * S**2 - 16 * S + 18) / (2 * (3 * S - 8))
assert sp.factor(S**2 - 4 * r_of_s + 3 * S * (S - 2) * (S - 6) / (3 * S - 8)) == 0

# The tangent determinant divided by t-z, expressed using s,r and then r(s).
pp, qq = sp.diff(p, T), sp.diff(q, T)
det = pp * qq.subs(T, Z) - pp.subs(T, Z) * qq
det = sp.factor(det)
sym, rem, _ = sp.symmetrize(det / (T - Z), [T, Z], formal=True)
assert rem == 0
s1, s2 = sp.symbols("s1 s2")
J = sp.factor(sym.subs({s1: S, s2: r_of_s}))
J_expected = -5 * S**2 * (3 * S**2 - 16 * S + 18) * (
    9 * S**5 - 168 * S**4 + 994 * S**3 - 2176 * S**2 + 1152 * S + 864
) / (2 * (3 * S - 8) ** 3)
assert sp.factor(J - J_expected) == 0
J_num = (3 * S**2 - 16 * S + 18) * (
    9 * S**5 - 168 * S**4 + 994 * S**3 - 2176 * S**2 + 1152 * S + 864
)
assert sp.gcd(sp.Poly(H, S), sp.Poly(J_num, S)).as_expr() == 1

# A triple point would give two distinct fifth-root ratios and a common root
# of the corresponding p-equality quadratics. Their exact number-field norms
# are nonzero.
W = sp.symbols("W")
Phi5 = W**4 + W**3 + W**2 + W + 1
expected_remainders = {
    2: 20 * W * (229 * W**2 + 47 * W + 229),
    3: -20 * (229 * W**2 + 182 * W + 229),
    4: -20 * (229 * W**3 + 229 * W**2 + 182),
}
for k, expected in expected_remainders.items():
    w2 = sp.rem(W**k, Phi5, W)
    A1 = (W**4 - 1) * T**2 - sp.Rational(16, 3) * (W**3 - 1) * T + 6 * (W**2 - 1)
    A2 = (w2**4 - 1) * T**2 - sp.Rational(16, 3) * (w2**3 - 1) * T + 6 * (w2**2 - 1)
    resultant = sp.resultant(A1, A2, T)
    remainder = sp.rem(sp.together(resultant).as_numer_denom()[0], Phi5, W)
    assert sp.factor(remainder - expected) == 0
    norm = sp.resultant(Phi5, remainder, W)
    assert norm == 595262404000000

print("exact profile identities, four-pair elimination, transversality, and no-triple certificates: PASS")
