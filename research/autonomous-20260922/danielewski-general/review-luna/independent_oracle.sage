"""Independent exact behavioral oracle for the all-exponent construction.

This is deliberately organized differently from the author checker.  It
builds the antiderivatives by coefficient expansion, uses a different factor
of the root polynomial when possible, checks all three pulled-back brackets,
and exercises the two exceptional fibres.  The final block contains negative
and mutation controls: those must fail for the expected algebraic reasons.

The computation is finite evidence only.  The universal argument is audited
in review.md.
"""

from sage.all import *


def expanded_antiderivative(R, b, ell):
    """Integral of x^ell (x-b)^ell, assembled without integrate()."""
    x = R.gen()
    return sum(
        binomial(ell, j) * (-b) ** (ell - j) * x ** (ell + j + 1)
        / (ell + j + 1)
        for j in range(ell + 1)
    )


def expect_assertion_failure(label, thunk):
    try:
        thunk()
    except AssertionError:
        print("negative control caught: %s" % label)
        return
    raise AssertionError("mutation unexpectedly passed: %s" % label)


def check_positive(ell):
    # Construct F and choose the last irreducible factor, unlike the author
    # checker, which chooses the first factor returned by factor().
    Qx = PolynomialRing(QQ, names="x")
    x = Qx.gen()
    F = expanded_antiderivative(Qx, QQ(1), ell)
    G, rem = F.quo_rem(x ** (ell + 1))
    assert rem == 0 and G(0) != 0 and G.degree() == ell
    factors = [q for q, e in G.factor() if q.degree() > 0]
    assert factors
    fac = factors[-1]
    K = NumberField(fac, names="r")
    r = K.gen()
    b = K(1) / r

    Rk = PolynomialRing(K, names="k")
    k = Rk.gen()
    p = k * (k - b)
    f = expanded_antiderivative(Rk, b, ell)
    n = ell + 1
    a = f(b)

    # Root choice and exact orders at the two cancelled points.
    assert F(r) == 0 and r != 0 and r != 1
    assert f(0) == 0 and f(1) == 0 and a != 0
    assert f.derivative() == p ** ell
    assert (f // k ** n)(0) != 0
    fma, rem = (f - a).quo_rem((k - b) ** n)
    assert rem == 0 and fma(b) != 0

    H, rem = (f * (f - a)).quo_rem(p ** n)
    assert rem == 0 and H(0) != 0 and H(b) != 0
    Q, rem = H.quo_rem(k - 1)
    assert rem == 0 and Q(1) != 0

    Rst = PolynomialRing(K, names=("s", "t"))
    s, t = Rst.gens()
    kk = s ** n * t + 1
    pp = kk * (kk - b)
    P = s * pp
    V = f(kk)
    W = t * Q(kk)

    # Surface equation and all three brackets, not just J(P,V).
    assert P ** n * W == V * (V - a)

    def bracket(u, v):
        return u.derivative(s) * v.derivative(t) - u.derivative(t) * v.derivative(s)

    assert bracket(P, V) == P ** n
    assert bracket(P, W) == 2 * V - a
    assert bracket(V, W) == n * P ** (n - 1) * W

    # Critical-point certificate for f and the non-Galois divisibility test.
    assert f.degree() == 2 * ell + 1
    assert gcd(f, f.derivative()) == k ** ell
    assert gcd(f - a, f.derivative()) == (k - b) ** ell
    assert (2 * ell + 1) % (ell + 1) != 0

    # Directly exercise the two nonempty P=0 fibres and the omitted point.
    def image_value(poly, s0, t0):
        return poly(s0, t0)

    # (P,V)=(0,0): Q(1) is nonzero, so all W values are attained.
    for w0 in [K(0), K(1), K(2)]:
        s0 = K(0)
        t0 = w0 / Q(1)
        assert image_value(P, s0, t0) == 0
        assert image_value(V, s0, t0) == 0
        assert image_value(W, s0, t0) == w0

    # (P,V)=(0,a): s=1, t=b-1 gives the nonzero value H(b).
    assert image_value(P, K(1), b - 1) == 0
    assert image_value(V, K(1), b - 1) == a
    assert image_value(W, K(1), b - 1) == H(b)

    # The bad roots over V=a are exactly b; this is the algebraic core of the
    # exceptional-point argument.  A direct generic source point also checks
    # the rational inverse identities k=s^n t+1 and s=P/p(k).
    assert gcd(p, f - a) == k - b
    s0, t0 = K(2), K(3)
    k0 = image_value(kk, s0, t0)
    assert image_value(P, s0, t0) / (k0 * (k0 - b)) == s0
    assert (k0 - 1) / s0 ** n == t0

    # Negative/mutation controls are exact and must be caught.
    b_bad = K(2)
    f_bad = expanded_antiderivative(Rk, b_bad, ell)
    def wrong_root_assert():
        assert f_bad(1) == 0
    expect_assertion_failure("non-root b destroys f(1)=0", wrong_root_assert)

    # Changing the exponent in k while retaining n in P changes the surface
    # equation by a nonzero factor of s.
    kk_bad = s ** (n + 1) * t + 1
    pp_bad = kk_bad * (kk_bad - b)
    P_bad = s * pp_bad
    V_bad = f(kk_bad)
    W_bad = t * Q(kk_bad)
    def wrong_exponent_assert():
        assert P_bad ** n * W_bad == V_bad * (V_bad - a)
    expect_assertion_failure(
        "mutation k=s^(n+1)t+1 breaks surface equation",
        wrong_exponent_assert,
    )

    # Adding a constant to W is a simple wrong-coordinate mutation caught by
    # the relation itself.
    def wrong_W_assert():
        assert P ** n * (W + 1) == V * (V - a)
    expect_assertion_failure(
        "mutation W -> W+1 breaks surface equation",
        wrong_W_assert,
    )

    # The excluded ell=0 case has no root of G at all.
    Q0 = PolynomialRing(QQ, names="u")
    u = Q0.gen()
    F0 = expanded_antiderivative(Q0, QQ(1), 0)
    G0, rem0 = F0.quo_rem(u)
    assert rem0 == 0 and G0 == 1 and G0.degree() == 0

    print("positive exact family passed: ell=%d, degree=%d" % (ell, 2 * ell + 1))


for ell in [1, 2, 3, 4, 5, 6]:
    check_positive(ell)

print("PASS: independent positive/negative/mutation controls")
