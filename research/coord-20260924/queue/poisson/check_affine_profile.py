#!/usr/bin/env python3
"""Exact replay for the B_2 affine-profile Poisson no-go packet."""

from functools import lru_cache

from sympy import Poly, Rational, Symbol, expand, simplify

q, w, r = Symbol("q"), Symbol("w"), Symbol("r")
x, y = Symbol("x"), Symbol("y")
alpha, beta = Symbol("alpha"), Symbol("beta")
T = w * (w - 1)
Tp = 2 * w - 1


@lru_cache(maxsize=None)
def w_power(k):
    """Return A,B with w**k = A + w*B modulo w**2-w-q**2*r."""
    if k == 0:
        return (1, 0)
    if k == 1:
        return (0, 1)
    a0, b0 = w_power(k - 2)
    a1, b1 = w_power(k - 1)
    return (
        expand(a1 + q**2 * r * a0),
        expand(b1 + q**2 * r * b0),
    )


def normal_form(expr):
    """Reduce a polynomial to its unique A(q,r)+w*B(q,r) representative."""
    poly = Poly(expr, q, w, r, domain="EX")
    a, b = 0, 0
    for (iq, iw, ir), coefficient in poly.terms():
        ak, bk = w_power(iw)
        factor = coefficient * q**iq * r**ir
        a += factor * ak
        b += factor * bk
    return expand(a), expand(b)


def bracket(f, g):
    """Use {q,w}=q^2, {q,r}=2w-1, {w,r}=2rq and reduce."""
    fq, fw, fr = (f.diff(v) for v in (q, w, r))
    gq, gw, gr = (g.diff(v) for v in (q, w, r))
    raw = (
        q**2 * (fq * gw - fw * gq)
        + (2 * w - 1) * (fq * gr - fr * gq)
        + 2 * r * q * (fw * gr - fr * gw)
    )
    a, b = normal_form(raw)
    return expand(a + w * b), (a, b)


def jacobian(f, g):
    return expand(f.diff(x) * g.diff(y) - f.diff(y) * g.diff(x))


def decoded(expr):
    d = 1 + x**2 * y
    return expand(expr.subs({q: x * d, w: d**2, r: 2 * y + x**2 * y**2}, simultaneous=True))


def check():
    # The reducer is a membership/normal-form checker for the literal surface ring.
    f = r**2 + r + q * (alpha * w + beta)
    f0, f1 = normal_form(f)
    assert expand(f0 - (r**2 + r + beta * q)) == 0
    assert expand(f1 - alpha * q) == 0
    assert normal_form(w**2) == (q**2 * r, 1)

    # Recover each defining Poisson bracket from the reducer.
    assert bracket(q, w)[1] == (q**2, 0)
    assert bracket(q, r)[1] == (-1, 2)
    assert bracket(w, r)[1] == (2 * r * q, 0)

    # Verify the exact native decoder and the three generator Jacobians.
    d = 1 + x**2 * y
    qx, wx, rx = x * d, d**2, 2 * y + x**2 * y**2
    assert expand(qx**2 * rx - wx * (wx - 1)) == 0
    assert jacobian(qx, wx) == expand(2 * qx**2)
    assert jacobian(qx, rx) == expand(2 * (2 * wx - 1))
    assert jacobian(wx, rx) == expand(4 * rx * qx)

    # A sample normal-form mate exercises the full bracket and native decoder.
    g = r**3 + q * r * w + w**2 + 2 * q
    g0, g1 = normal_form(g)
    g = expand(g0 + w * g1)
    f = expand(f0 + w * f1)
    surface_bracket, _ = bracket(f, g)
    p, q_native = expand(decoded(f) / 2), decoded(g)
    assert expand(jacobian(p, q_native) - decoded(surface_bracket)) == 0

    # Verify the symbolic critical equations used in the universal proof.
    K = alpha * w + beta
    X = 2 * T + q**2
    chart_f = T**2 / q**4 + T / q**2 + q * K
    assert simplify(q**5 * chart_f.diff(q) - (-2 * T * X + q**5 * K)) == 0
    assert simplify(q**4 * chart_f.diff(w) - (X * Tp + alpha * q**5)) == 0
    s = 2 * alpha * T + Tp * K
    assert expand(s - (4 * alpha * w**2 + (-3 * alpha + 2 * beta) * w - beta)) == 0
    e1 = -2 * T * X + q**5 * K
    e2 = X * Tp + alpha * q**5
    assert expand(alpha * e1 - K * e2 + X * s) == 0
    assert expand(alpha * q**5 + Tp * q**2 + 2 * T * Tp - e2) == 0
    center_equation = beta * q**5 + q**2 / 2 - Rational(1, 4)
    assert simplify(e1.subs({alpha: 0, w: Rational(1, 2)}) - center_equation) == 0
    assert simplify(e2.subs({alpha: 0, w: Rational(1, 2)})) == 0

    # Deliberately reject a rational-only fixed-q control at the polynomial gate.
    try:
        Poly(w / q**2, q, w, r, domain="QQ")
    except Exception:
        pass
    else:
        raise AssertionError("rational control w/q^2 was incorrectly admitted")

    # Exact concrete branch: alpha=1,beta=0,z=3/4 gives this nonzero-root equation.
    z = Rational(3, 4)
    critical_q_poly = expand(16 * (q**5 + Rational(1, 2) * q**2 - Rational(3, 16)))
    assert critical_q_poly == 16 * q**5 + 8 * q**2 - 3
    assert critical_q_poly.subs(q, 0) == -3
    assert s.subs({alpha: 1, beta: 0, w: z}) == 0
    assert T.subs(w, z) * Tp.subs(w, z) != 0

    print("B2 normal form: PASS")
    print("native decoder and generator Jacobians: PASS")
    print("surface bracket/native chain rule: PASS")
    print("critical-equation identities: PASS")
    print("rational-only control rejection: PASS")
    print("alpha=1,beta=0 exact critical polynomial: 16*q^5+8*q^2-3")
    print("Identity replay only; the universal root-existence proof is in the note.")


if __name__ == "__main__":
    check()
