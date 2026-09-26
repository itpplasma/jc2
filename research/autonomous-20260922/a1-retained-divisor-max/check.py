"""Exact scope controls for the retained-divisor handoff; no universal test."""

import sympy as sp


def jacobian(first, second, left, right):
    return sp.expand(
        sp.diff(first, left) * sp.diff(second, right)
        - sp.diff(first, right) * sp.diff(second, left)
    )


# Work in the algebraic extension z^2=1+3x, on the formal branch z(0)=1.
x, y, z, a, b = sp.symbols("x y z a b")
pf = y**2 + sp.Rational(2, 3) * (z - 1)
qf = y**3 + y * z
dz_dx = sp.Rational(3, 2) / z
formal_jac = sp.diff(pf, z) * dz_dx * sp.diff(qf, y)
formal_jac -= sp.diff(pf, y) * sp.diff(qf, z) * dz_dx
assert sp.simplify(formal_jac) == 1
h0 = b**2 - a * (a + 1) ** 2
pullback = h0.subs({a: pf, b: qf}, simultaneous=True)
remainder = -y**2 - 2 * (2 * z + 1) ** 2 / (9 * (z + 1))
assert sp.cancel(pullback - (z**2 - 1) * remainder / 3) == 0
assert remainder.subs(z, 1) == -(y**2 + 1)
assert sp.simplify(jacobian(pf, qf, z, y)) == 2 * z / 3
assert pf.subs({z: 1, y: sp.I}) == pf.subs({z: 1, y: -sp.I}) == -1
assert qf.subs({z: 1, y: sp.I}) == qf.subs({z: 1, y: -sp.I}) == 0
print("formal Keller identity and nonunit retained conductor: PASS")


v, t = sp.symbols("v t")
for pole, delay, ramification in ((1, 1, 2), (3, 2, 5)):
    c_expr = v ** (-pole) + v**delay * t
    volume = v ** (ramification - 1) * jacobian(c_expr, v, t, v)
    assert sp.simplify(volume) == v ** (ramification + delay - 1)
print("shared-prefix different comparison: PASS")


s, t, c, u, k = sp.symbols("s t c u k")
vk = k**2 * (k - 1)
alpha = sp.Rational(-4, 27)
pk = k * (3 * k - 2)
for m in (2, 3, 5):
    sm = sp.expand(
        (3 * k + 1) / 4 * sum((vk / alpha) ** j for j in range(m))
    )
    qm = sp.expand((k - 1) * sm)
    kval = 1 + s * s * t
    source_p = sp.expand(s * pk.subs(k, kval))
    source_q = sp.expand(t * sm.subs(k, kval))
    source_jac = jacobian(source_p, source_q, s, t)
    expected = 1 - (m + 1) * (vk.subs(k, kval) / alpha) ** m
    assert sp.expand(source_jac - expected) == 0
    assert source_p.subs(s, 0) == 0
    assert source_q.subs(s, 0) == t
    assert sp.Poly(source_jac - 1, s).terms()[-1][0][0] == 2 * m
    derivative = sp.diff(qm, k).subs(k, sp.Rational(1, 3))
    assert derivative == -3 * (1 - sp.Rational(m + 1, 2**m)) != 0
    assert sp.gcd(sp.diff(pk, k), sp.diff(qm, k)) == 1

    chart_a = c * (3 * c * u - 2)
    chart_b = sp.expand(u * u * qm.subs(k, c * u))
    chart_jac = jacobian(chart_a, chart_b, c, u)
    normalized_error = sp.cancel(chart_jac / u - 1)
    assert sp.Poly(normalized_error, u).terms()[-1][0][0] == 2 * m
    assert sp.expand(
        normalized_error + (m + 1) * (vk.subs(k, c * u) / alpha) ** m
    ) == 0

    if m in (2, 3):
        eliminated = sp.resultant(pk - a * u, u * u * qm - b, k)
        poly = sp.Poly(eliminated, u)
        expected_lc = {
            2: -sp.Rational(6561, 256) * a**5,
            3: sp.Rational(4782969, 4096) * a**8,
        }[m]
        assert sp.factor(poly.LC() - expected_lc) == 0
        assert poly.degree() == 3 * (m + 1)
    print(f"m={m}: exact source and chart jets, line immersion: PASS")
print("fixed-chart eliminants reject an unjustified monicity transfer: PASS")


# Actual Keller source; it fails the W16 infinity polynomiality condition.
h = sp.resultant(y**2 + x - a, y - b, y)
assert sp.expand(h - (x - a + b**2)) == 0
assert jacobian(y**2 + x, y, x, y) == 1
print("monic source retained-resultant control: PASS")
