"""Exact checks for the boundary-direction proof and its comparison examples."""

from sympy import Poly, Rational, cancel, diff, expand, symbols


def jacobian(first, second, x, y):
    return diff(first, x) * diff(second, y) - diff(first, y) * diff(second, x)


def submersion():
    x, y, t, v, c = symbols("x y t v c")
    b = x * y**3 - 1
    h = y**8 * b**2 + 2 * y * b
    primitive = y**4 * b + y**-3
    mate = cancel(h**3 * primitive)
    assert mate.is_polynomial(x, y)
    assert expand(jacobian(h, mate, x, y) + 6 * h**3) == 0
    assert expand(jacobian(h, mate + x, x, y) + 6 * h**3) != 0
    assert diff(h, y).subs(y, 0) == -2

    chart = {x: t**3 - t**10 + t**7 * v, y: 1 / t}
    assert cancel(primitive.subs(chart, simultaneous=True) - v) == 0
    assert cancel(h.subs(chart, simultaneous=True) - (v**2 - t**6)) == 0
    branch = Poly(t**6 + c, t, domain="QQ(c)")
    assert branch.gcd(branch.diff()).degree() == 0
    assert Poly(h, x, y).total_degree() == 16

    z, w = symbols("z w")
    v_at_infinity = w * z**2
    t_sixth = v_at_infinity**2 - 1 / z
    assert cancel((1 / t_sixth) / z).subs(z, 0) == -1
    assert cancel((v_at_infinity**2 - t_sixth)**2 * v_at_infinity) == w
    orders = [-i + 12 * j for i, j in Poly(chart[x], t, v).monoms()]
    assert min(orders) == -10 and orders.count(-10) == 1


def weighted_terms():
    x, y = symbols("x y")
    root = x * y**2 - 1
    h = x * root**3
    cofactor = x * y * root
    assert expand(jacobian(cofactor, h, x, y) - h) == 0

    # Lower weight can raise the ordinary degree.
    example = Poly(h**2 + x**8 * y**16 + x**9 * y**15, x, y)
    powers = example.monoms()
    weight = max(2 * i - j for i, j in powers)
    old_degree = max(i + j for i, j in powers if 2 * i - j == weight)
    degree = example.total_degree()
    assert (weight, old_degree, degree) == (4, 20, 24)
    for i, j in powers:
        if i + j == degree:
            assert j - i >= 4 + Rational(degree - old_degree, 3)


def affine_plane_automorphisms():
    x, y, r, s = symbols("x y r s")
    for m, k in [(2, 3), (3, 4), (5, 2)]:
        p = x + y**m
        q = y + p**k
        v = s - r**k
        u = r - v**m
        assert expand(jacobian(p, q, x, y)) == 1
        for expression, wanted in [(p, r), (q, s)]:
            assert expand(expression.subs({x: u, y: v}, simultaneous=True) - wanted) == 0
        for expression, wanted in [(u, x), (v, y)]:
            assert expand(expression.subs({r: p, s: q}, simultaneous=True) - wanted) == 0


if __name__ == "__main__":
    submersion()
    weighted_terms()
    affine_plane_automorphisms()
    print("Verified the genus-two chart, the weighted degree comparison and both inverse compositions.")
