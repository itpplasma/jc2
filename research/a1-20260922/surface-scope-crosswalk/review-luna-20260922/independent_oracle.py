#!/usr/bin/env python3
"""Small exact checks for the frozen B2/Cassou scope audit.

This is an independent identity oracle, not a proof of either old exclusion or
of Cassou-Nogues' quantified theorem.  It uses only exact rational arithmetic
and direct substitutions.
"""

from math import gcd
import sympy as sp


q, w, r = sp.symbols("q w r")


def old_bracket(f, g):
    # B_2: {q,w}=q^2, {q,r}=2w-1, {w,r}=2qr.
    return sp.expand(
        q**2 * (sp.diff(f, q) * sp.diff(g, w) - sp.diff(f, w) * sp.diff(g, q))
        + (2 * w - 1) * (sp.diff(f, q) * sp.diff(g, r) - sp.diff(f, r) * sp.diff(g, q))
        + 2 * q * r * (sp.diff(f, w) * sp.diff(g, r) - sp.diff(f, r) * sp.diff(g, w))
    )


def current_bracket(f, g, a):
    # B: {P,v}=P^2, {P,W}=2v-a, {v,W}=2PW.
    P, v, W = sp.symbols("P v W")
    return sp.expand(
        P**2 * (sp.diff(f, P) * sp.diff(g, v) - sp.diff(f, v) * sp.diff(g, P))
        + (2 * v - a) * (sp.diff(f, P) * sp.diff(g, W) - sp.diff(f, W) * sp.diff(g, P))
        + 2 * P * W * (sp.diff(f, v) * sp.diff(g, W) - sp.diff(f, W) * sp.diff(g, v))
    )


def check_surface_identification():
    a = sp.Rational(-4, 27)
    P, v, W = sp.symbols("P v W")
    q_old, w_old, r_old = P, v / a, W / a**2
    assert sp.expand(P**2 * W / a**2 - (v / a) * (v / a - 1)) == (
        sp.expand((P**2 * W - v * (v - a)) / a**2)
    )
    old_images = (q_old, w_old, r_old)
    current_images = (P, v / a, W / a**2)
    for f, g in ((q, w), (q, r), (w, r)):
        old_value = old_bracket(f, g).subs({q: q_old, w: w_old, r: r_old})
        P0, v0, W0 = sp.symbols("P v W")
        ff = f.subs({q: P0, w: v0 / a, r: W0 / a**2})
        gg = g.subs({q: P0, w: v0 / a, r: W0 / a**2})
        new_value = current_bracket(ff, gg, a).subs({P0: P, v0: v, W0: W})
        assert sp.expand(old_value - a * new_value) == 0
    assert old_images == current_images


def check_coframe_and_charts():
    n = 2
    t = q**n
    relation = q**2 * r - w * (w - 1)
    assert sp.expand((2 * w - 1) ** 2 - 4 * q**2 * r - 1 + 4 * relation) == 0

    # Coefficient calculations in the basis dq^dw, dq^dr, dw^dr.
    eta = (2 * w - 1, -4 * r, 0)  # dq, dw, dr coefficients
    dq_wedge_eta = (2 * w - 1, -4 * r)  # dq^dr and dq^dw
    assert sp.expand(dq_wedge_eta[0] * (2 * w - 1) + dq_wedge_eta[1] * q**2 - 1 + 4 * relation) == 0

    # alpha=-6wr*dq+2qr*dw+q(-4w-1)*dr.
    A, B, C = -6 * w * r, 2 * q * r, q * (-4 * w - 1)
    c_qw = sp.diff(B, q) - sp.diff(A, w)
    c_qr = sp.diff(C, q) - sp.diff(A, r)
    c_wr = sp.diff(C, w) - sp.diff(B, r)
    d_alpha_times_q2 = sp.expand(
        q**2 * c_qw + c_qr * (2 * w - 1) + c_wr * (2 * q * r)
    )
    assert sp.expand(d_alpha_times_q2 - 1 + 4 * relation) == 0

    # Directly pull eta back to both actual affine charts.
    v0, v1 = sp.symbols("v0 v1")
    for e, ve in ((0, v0), (1, v1)):
        sigma = 2 * e - 1
        we = e + t * ve
        re = sigma * ve + t * ve**2
        assert sp.expand(q**2 * re - we * (we - 1)) == 0
        eta_q = sp.expand((2 * we - 1) * sp.diff(re, q) - 4 * re * sp.diff(we, q))
        eta_v = sp.expand((2 * we - 1) * sp.diff(re, ve) - 4 * re * sp.diff(we, ve))
        assert sp.expand(eta_v - 1) == 0
        expected_q = -n * q ** (n - 1) * (3 * sigma * ve**2 + 2 * t * ve**3)
        assert sp.expand(eta_q - expected_q) == 0

    transition = v0 - q ** (-n)
    particular_1 = n * q ** (n - 1) * (3 * transition**2 + 2 * t * transition**3)
    particular_0 = n * q ** (n - 1) * (-3 * v0**2 + 2 * t * v0**3)
    assert sp.simplify(particular_1 - particular_0 - n * q ** (-n - 1)) == 0


def check_cassou_support_and_gcd_guard():
    def support(q0, e0):
        s0 = (e0 + q0 - 1) // q0
        m0, k0 = s0 + 1, s0 * q0 - e0
        exponents = [e0 - j * q0 for j in range(s0)]
        assert 0 <= k0 < q0
        assert all(x > 0 for x in exponents)
        assert q0 * m0 - k0 == q0 + e0
        return m0, k0, exponents

    assert support(2, 1) == (2, 1, [1])
    assert support(2, 2) == (2, 0, [2])
    assert support(5, 7) == (3, 3, [7, 2])

    # In y=u^(q+e)(c-beta(u^-1)), beta coefficient b_j at the listed
    # exponent contributes -b_j*u^(q*j); Cassou's A_j is therefore -b_j.
    u, c, b1, b2 = sp.symbols("u c b1 b2")
    beta = b1 * sp.Symbol("z") ** 7 + b2 * sp.Symbol("z") ** 2
    y = sp.expand(u**12 * (c - beta.subs(sp.Symbol("z"), u**-1)))
    assert y == sp.expand(u**12 * c - b1 * u**5 - b2 * u**10)

    # The frozen note's degree-only gcd is not the deck-stabilizer gcd.
    q0, n0 = 3, 4
    degree_gcd = gcd(q0, 1)  # beta=t
    deck_gcd = gcd(q0, n0 - 1)
    assert degree_gcd == 1 and deck_gcd == 3


if __name__ == "__main__":
    check_surface_identification()
    check_coframe_and_charts()
    check_cassou_support_and_gcd_guard()
    print("PASS: surface, coframe, chart, Cassou support, and gcd-direction checks")
