"""Exact small checks for the bottom-pair capsule review; integer Laurent algebra only."""

from math import comb


def add(a, b):
    out = dict(a)
    for i, c in b.items():
        out[i] = out.get(i, 0) + c
    return {i: c for i, c in out.items() if c}


def scale(c, a):
    return {i: c * v for i, v in a.items() if c * v}


def mul(a, b):
    out = {}
    for i, c in a.items():
        for j, d in b.items():
            out[i + j] = out.get(i + j, 0) + c * d
    return {i: c for i, c in out.items() if c}


def power(a, n):
    out = {0: 1}
    for _ in range(n):
        out = mul(out, a)
    return out


def deriv(a):
    return {i - 1: i * c for i, c in a.items() if i and i * c}


def h0(coefficients):
    """H_0(u)=sum_l (-1)^l u^(2l) f_l(1/u), Laurent coefficients."""
    out = {}
    for ell, f in coefficients.items():
        for degree, coefficient in f.items():
            exponent = 2 * ell - degree
            out[exponent] = out.get(exponent, 0) + (-1) ** ell * coefficient
    return {e: c for e, c in out.items() if c}


s = {1: 1}
S = add({4: 1}, {3: -1})  # s^3(s-1)
rho = power(S, 2)
rho2, rho3 = power(rho, 2), power(rho, 3)

# L=s-s^13*t^6 makes the common lower part a polynomial in chart generators.
L_coefficients = {0: s, 6: {13: -1}}
one_minus_u = {0: 1, 1: -1}
# Original orientation: P=L+rho^2*t^8, Q=L+t+rho^3*t^12.
original = {
    "P": {**L_coefficients, 8: rho2},
    "Q": {**L_coefficients, 1: {0: 1}, 12: rho3},
}
# Swapping outputs is the (h,k)=(3,2) orientation.
swapped = {"P": original["Q"], "Q": original["P"]}
for orientation, pair in (("(2,3)", original), ("(3,2)", swapped)):
    p_h0 = h0(pair["P"])
    q_h0 = h0(pair["Q"])
    expected_p = power(one_minus_u, 4)
    expected_q = add(scale(-1, {2: 1}), power(one_minus_u, 6))
    if orientation == "(3,2)":
        expected_p, expected_q = expected_q, expected_p
    assert p_h0 == expected_p, (orientation, p_h0)
    assert q_h0 == expected_q, (orientation, q_h0)
    assert all(exponent >= 0 for expression in (p_h0, q_h0) for exponent in expression)
    print(f"{orientation}: both displayed outputs pass H_0")

# The listed bottom identities and n=2 equations do hold in both orientations.
cases = (
    # h,k, a0,b0,a1,b1, kappa, c2, r, ell2, g2
    (2, 3, s, s, {}, {0: 1}, 1, {1: -1}, {2: 1, 3: -1}, 1, 1),
    (3, 2, s, s, {0: 1}, {}, -1, {1: 1}, {3: 1, 2: -1}, -1, -1),
)
for h, k, a0, b0, a1, b1, kappa, c2, r, ell2, g2 in cases:
    a0p, b0p = deriv(a0), deriv(b0)
    assert add(mul(a0p, b1), scale(-1, mul(a1, b0p))) == {0: kappa}
    assert add(scale(h, mul(a0, b0p)), scale(-k, mul(b0, a0p))) == c2
    rp = deriv(r)
    assert mul(power(b0, h - 1), c2) == add(mul(a0, rp), scale(-k, mul(r, a0p)))
    assert mul(power(a0, k - 1), c2) == add(mul(b0, rp), scale(-h, mul(r, b0p)))
    computed_ell2 = add(
        scale(comb(h, 2), mul(power(b0, h - 2), power(b1, 2))),
        scale(-comb(k, 2), mul(power(a0, k - 2), power(a1, 2))),
    )
    assert computed_ell2 == {0: ell2}
    assert g2 == ell2
    assert add({0: g2}, scale(-1, {0: ell2})) == {}
print("both orientations: endpoint identities and n=2 power/Jacobian rows check")
