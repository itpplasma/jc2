#!/usr/bin/env python3
"""Exact Lagrange/residue calculation for the GI8–GI10 repair control."""
import sympy as s

B, w = s.symbols("B w")
h = -(B + 3) / 2
K0 = s.Rational(29, 729)
L0 = s.Rational(15883, 839808)
M0 = s.Rational(-69853933, 2754990144)
lam = s.Rational(2087716639, 66119763456)
mu = s.Rational(9826767545, 352638738432)
nu = s.Rational(55873793751037, 1301435304104448)

base = {
    1: h / (B**3 * (B - 1)),
    2: 1 / (B**4 * (B - 1)**2),
    3: K0 / (B**4 * (B - 1)**2),
    4: -L0 / (B**5 * (B - 1)**2),
    5: M0 / (B**4 * (B - 1)**3),
}


def omega_residue(n, coeffs, point):
    alpha = s.Rational(n, 6)
    c = [s.Integer(1)]
    for q in range(1, n):
        term = sum(
            ((alpha + 1) * j - q) * pj * c[q - j]
            for j, pj in coeffs.items()
            if j <= q
        )
        c.append(s.cancel(term / q))
    C = s.cancel(c[n - 1])
    B_w = 1 + w**3
    omega = s.cancel(
        s.Rational(3, n) * B_w ** (n - 1) * w ** (2 * n + 2) * C.subs(B, B_w)
    )
    return s.factor(s.residue(omega, w, point))


# GI8: a0 is the t^0 coefficient. Its residue varies with slope -1/12.
lam0 = s.symbols("lam0")
p8 = dict(base)
p8[6] = lam0 / (B**5 * (B - 1)**3)  # a0 = lam0*B*(B-1)
r8 = omega_residue(8, p8, -1)
assert s.factor(r8 - (s.Rational(2087716639, 793437161472) - lam0 / 12)) == 0
assert omega_residue(8, dict(base), -1) == s.Rational(2087716639, 793437161472)
assert omega_residue(8, {**base, 6: lam / (B**5 * (B - 1)**3)}, -1) == 0
assert omega_residue(8, {**base, 6: lam / (B**5 * (B - 1)**3)}, 0) == 0

# GI9: a1=mu enters p7; exact residue is mu/8 plus a fixed rational.
p9 = dict(base)
p9[6] = lam / (B**5 * (B - 1)**3)
p9[7] = mu / (B**6 * (B - 1)**4)
assert omega_residue(9, p9, -1) == 0
assert omega_residue(9, p9, 0) == 0

# GI10: nu*B^2 in a1 is the remaining scalar; include the actual -y term p9.
p10 = dict(base)
p10[6] = lam / (B**5 * (B - 1)**3)
p10[7] = (mu + nu * B**2) / (B**6 * (B - 1)**4)
p10[9] = -1 / (B**7 * (B - 1)**4)
assert omega_residue(10, p10, -1) == 0
assert omega_residue(10, p10, 0) == 0

# The newest k=0 term contributes a polynomial differential at GI7.
a0 = lam * B * (B - 1)
w_contribution = s.Rational(1, 2) * w**4 * a0.subs(B, 1 + w**3)
assert w_contribution.is_polynomial(w)

print("GI8 base residue at w=-1:", s.Rational(2087716639, 793437161472))
print("GI8 residue after a0 repair: 0; GI7 correction is polynomial")
print("GI9 residue after a1=mu repair: 0")
print("GI10 residue after a1=mu+nu*B^2 and -y: 0")
