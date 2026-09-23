#!/usr/bin/env python3
"""Independent direct reversion and rational-residue checks for GI3--GI7.

The inverse series is obtained by solving 1/Z=t/u*(1+...)^(-1/6)
coefficient by coefficient. This does not use Lagrange extraction or the
candidate's residue formulas.
"""

import sympy as s

B, w, z = s.symbols("B w z")


def require(test, message):
    if not test:
        raise AssertionError(message)


def series_mul(left, right, degree):
    out = [s.S.Zero] * (degree + 1)
    for i, a in enumerate(left):
        if i > degree:
            break
        for j, b in enumerate(right):
            if i + j > degree:
                break
            out[i + j] += a * b
    return out


def series_power(series, exponent, degree):
    out = [s.S.One] + [s.S.Zero] * degree
    for _ in range(exponent):
        out = series_mul(out, series, degree)
    return out


def direct_reversion(p, u, order):
    """Solve z=t/u*(1+sum p_i t^i)^(-1/6) by finite coefficient matching."""
    out = {1: u}
    for n in range(2, order + 1):
        degree = n - 1
        t = [s.S.Zero] * (degree + 1)
        for i, value in out.items():
            if i <= degree:
                t[i] = value
        eps = [s.S.Zero] * (degree + 1)
        for i, coefficient in p.items():
            if i < n:
                power = series_power(t, i, degree)
                for k in range(1, degree + 1):
                    eps[k] += coefficient * power[k]
        phi = [s.S.Zero] * (degree + 1)
        power = [s.S.One] + [s.S.Zero] * degree
        for k in range(n):
            scalar = s.binomial(s.Rational(-1, 6), k)
            for d in range(degree + 1):
                phi[d] += scalar * power[d]
            power = series_mul(power, eps, degree)
        coefficient_n = series_mul(t, phi, n)[n]
        out[n] = s.cancel(-coefficient_n)
    return out


# Generic first three coefficients by direct coefficient matching.
p1, p2, uu = s.symbols("p1 p2 uu", nonzero=True)
v_generic = direct_reversion({1: p1, 2: p2}, uu, 3)
require(s.simplify(v_generic[1] - uu) == 0, "v1 mismatch")
require(s.simplify(v_generic[2] - uu**2 * p1 / 6) == 0, "v2 mismatch")
require(
    s.simplify(v_generic[3] - uu**3 * (p2 / 6 - p1**2 / 24)) == 0,
    "v3 mismatch",
)

# Third differential from the original c2 layer, with no cover variable left.
h0, h1, h2, h3, j0, j1 = s.symbols("h0 h1 h2 h3 j0 j1")
h = h0 + h1 * B + h2 * B**2 + h3 * B**3
j = j0 + j1 * B
p1B = h / (B**3 * (B - 1))
p2B = j / (B**4 * (B - 1)**2)
v3B = s.cancel(B**3 * (B - 1)**2 * (p2B / 6 - p1B**2 / 24))
omega3B = s.cancel(v3B / B)
expected_r3 = j1 / 6 - s.expand(h**2).coeff(B, 3) / 24
r3B = s.simplify(s.residue(omega3B, B, 0))
require(s.simplify(r3B - expected_r3) == 0, f"GI3 residue mismatch: {r3B}")

# Positive primitive and a marked mutation whose residue is nonzero.
Bofw = w**3 + 1
h_corr = -(B + 3) / 2
omega_corr_B = 1 / (6 * B**2) - h_corr**2 / (24 * B**4)
R_corr = (-5 / B + 1 / B**2 + 1 / B**3) / 32
require(s.cancel(s.diff(R_corr, B) - omega_corr_B) == 0, "GI3 positive primitive failed")
lam = s.symbols("lam")
j_bad = 1 + lam * (B - 1)
omega_bad_w = s.cancel(
    (j_bad / (6 * B**2) - h_corr**2 / (24 * B**4)).subs(B, Bofw) * 3 * w**2
)
require(s.simplify(s.residue(omega_bad_w, w, -1) - lam / 6) == 0,
        "marked GI3 mutation residue mismatch")
H3 = s.symbols("H3")
j_tuned = 1 + H3 * (B - 1) / 4
require(j_tuned.subs(B, 1) == 1, "tuned layer changed marked value")
require(s.diff(j_tuned, B).subs(B, 0) == H3 / 4, "tuned derivative mismatch")

# Full marked family. First invert over C(B,u); only afterward use u^6=a
# and the local parameters B above its three unramified zeroes.
u = s.symbols("u", nonzero=True)
K, L, M, G = s.symbols("K L M G")
h_marked = -(B + 3) / 2
a = B**6 * (B - 1)**4
p = {
    1: h_marked / (B**3 * (B - 1)),
    2: 1 / (B**4 * (B - 1)**2),
    3: K / (B**4 * (B - 1)**2),
    4: -L / (B**5 * (B - 1)**2),
    5: M / (B**4 * (B - 1)**3),
    6: G / a,
}
v = direct_reversion(p, u, 7)
C = {n: s.cancel(v[n] / u**n) for n in v}


def residue_over_B0(n):
    # At w0^3=-1, use B as local parameter and
    # w=w0*(1-B)^(1/3), so u^n=B^n*w0^(2n)*(1-B)^(2n/3).
    local = s.cancel(C[n] * B**n * (1 - B) ** s.Rational(2 * n, 3))
    scalar = s.series(local, B, 0, 1).removeO().expand().coeff(B, 0)
    roots = (-1, (1 + s.sqrt(3) * s.I) / 2, (1 - s.sqrt(3) * s.I) / 2)
    return tuple(s.simplify(root ** (2 * n) * scalar) for root in roots)


def residue_at_w0(n):
    # At w=0, B=1+w^3 and dB=3w^2 dw.
    local_omega = s.cancel(
        3 * C[n].subs(B, 1 + w**3) * (1 + w**3) ** (n - 1) * w ** (2 * n + 2)
    )
    return s.simplify(s.series(local_omega, w, 0, 1).removeO().expand().coeff(w, -1))


residues = {n: (residue_over_B0(n), residue_at_w0(n)) for n in range(4, 8)}
expected = {
    4: (729 * K - 29) / 4374,
    5: (46656 * K - 839808 * L + 14027) / 5038848,
    6: s.Integer(0),
    7: -(
        4897760256 * K**2 + 39191040 * K - 612220032 * L
        + 22039921152 * M + 561100475
    ) / 528958107648,
}
for n, (branches, at_w0) in residues.items():
    require(s.simplify(branches[0] - expected[n]) == 0,
            f"GI{n} residue scalar mismatch: {branches[0]}")
    require(s.simplify(at_w0) == 0, f"GI{n} residue at w=0 is nonzero: {at_w0}")

Ksol = s.Rational(29, 729)
Lsol = s.Rational(15883, 839808)
Msol = s.Rational(-69853933, 2754990144)
solution = {K: Ksol, L: Lsol, M: Msol}
require(all(s.simplify(expected[n].subs(solution)) == 0 for n in expected),
        "triangular solution failed")
for n, (branches, at_w0) in residues.items():
    require(all(s.simplify(r.subs(solution)) == 0 for r in branches),
            f"GI{n} has a B=0 branch residue after tuning")
    require(s.simplify(at_w0.subs(solution)) == 0,
            f"GI{n} has a w=0 residue after tuning")
# There are no other finite poles: the p_i have poles only at B=0,1.
# The residue theorem on P1 then gives zero residue at infinity.

# Isolate the arbitrary t^0 coefficient's contribution at n=7.
delta_C7 = s.cancel(C[7] - C[7].subs(G, 0))
require(s.simplify(delta_C7 - G / (6 * a)) == 0, "arbitrary t^0 contribution mismatch")
# Since u^6=a, delta_v7=u*G/6; in the w-coordinate its differential is
# w^4 G(B) dw/2, a polynomial differential for every polynomial G(B).

print("direct inverse-series coefficient matching: v1, v2, v3 PASS")
print(f"GI3 general residue: {expected_r3}")
print("GI3 positive primitive, marked nonexact mutation, and tunable j(1)=1: PASS")
for n, (branches, at_w0) in residues.items():
    print(f"GI{n} residues over B=0: {branches}; at w=0: {at_w0}")
print(f"triangular solution: K={Ksol}, L={Lsol}, M={Msol}")
print("all finite residues vanish after tuning; infinity residue vanishes by sum: PASS")
print("arbitrary t^0 layer contributes a polynomial differential at GI7: PASS")
