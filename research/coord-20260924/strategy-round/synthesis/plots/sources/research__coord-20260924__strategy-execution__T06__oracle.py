"""Exact finite checks for T06's marked-shear and affine-swap controls.

This is a falsification oracle only. It does not classify the polynomial
stabilizer or represent an actual split Keller source.
"""
import json
import sympy as s

x, y, t, b, z, w = s.symbols("x y t b z w")


def order_t(expr):
    """Exact t-adic order of a rational expression over Q(b,z,w)."""
    numerator, denominator = s.fraction(s.cancel(expr))

    def polynomial_order(poly):
        terms = s.Poly(poly, t).terms()
        return min((monomial[0] for monomial, coeff in terms if coeff != 0),
                   default=10**9)

    return polynomial_order(numerator) - polynomial_order(denominator)


def compose(left, right):
    """Point-map composition left after right."""
    return tuple(s.expand(component.subs(
        {x: right[0], y: right[1]}, simultaneous=True))
        for component in left)


def support_capacity(poly):
    poly = s.Poly(s.expand(poly), x, y)
    weights = [i - j for (i, j), coeff in poly.terms() if coeff != 0] + [0]
    expression = poly.as_expr()

    def degree_or_zero(restriction, variable):
        return 0 if restriction == 0 else int(s.degree(restriction, variable))

    n_plus = max(weights)
    n_minus = min(weights)
    axis_x = degree_or_zero(expression.subs(y, 0), x)
    axis_y = degree_or_zero(expression.subs(x, 0), y)
    return {"n_plus": n_plus, "n_minus": n_minus, "axis_x": axis_x,
            "axis_y": axis_y,
            "capacity": n_plus - n_minus - axis_x - axis_y}


def check_high_shear(n):
    shear = (x + y**n, y)
    inverse = (x - y**n, y)
    assert compose(shear, inverse) == (x, y)
    assert compose(inverse, shear) == (x, y)

    t_new = shear[0] * shear[1]
    b_new = shear[0]**3 * shear[1]**2

    # D0: B is a free residue coordinate.
    d0 = {x: b / t**2, y: t**3 / b}
    td = s.cancel(t_new.subs(d0))
    bd = s.cancel(b_new.subs(d0))
    assert order_t(td) == 1
    assert s.simplify(s.limit(td / t, t, 0)) == 1
    assert s.simplify(s.limit(bd, t, 0) - b) == 0

    # E: B=1+t*s.
    e_chart = {x: (1 + t*z) / t**2, y: t**3 / (1 + t*z)}
    te = s.cancel(t_new.subs(e_chart))
    be = s.cancel(b_new.subs(e_chart))
    se = s.cancel((be - 1) / te)
    assert order_t(te) == 1
    assert s.simplify(s.limit(te / t, t, 0)) == 1
    assert order_t(se - z) >= 3*n + 1

    # M_i: s=i+t*w, including the residue coordinate w.
    m_orders = []
    for i in (0, 1):
        chart = {
            x: (1 + i*t + t**2*w) / t**2,
            y: t**3 / (1 + i*t + t**2*w),
        }
        tm = s.cancel(t_new.subs(chart))
        bm = s.cancel(b_new.subs(chart))
        sm = s.cancel((bm - 1) / tm)
        wm = s.cancel((sm - i) / tm)
        assert order_t(tm) == 1
        assert s.simplify(s.limit(tm / t, t, 0)) == 1
        assert order_t(wm - w) == 3*n
        m_orders.append(order_t(wm - w))
    return {"N": n, "D0": "t and B residues fixed",
            "E_s_difference_order": order_t(se - z),
            "M_w_difference_orders": m_orders}


def main():
    # A genuine polynomial automorphism calibrates composition and full J;
    # it is not asserted to satisfy any row-8c source contract.
    p = y + (x + y**2)**3
    q = x + y**2
    jac = s.expand(s.diff(p, x)*s.diff(q, y) -
                   s.diff(p, y)*s.diff(q, x))
    assert jac == -1
    for n in (1, 2, 5):
        shear = (x + y**n, y)
        inverse = (x - y**n, y)
        pn = p.subs(x, shear[0], simultaneous=True)
        qn = q.subs(x, shear[0], simultaneous=True)
        assert s.expand(s.diff(pn, x)*s.diff(qn, y) -
                        s.diff(pn, y)*s.diff(qn, x)) == -1

    # A support-only control shows that capacity need not be invariant.
    support_poly = x**2*y**4 + y
    support_shear = support_poly.subs(x, x + y**6, simultaneous=True)
    old_capacity = support_capacity(support_poly)
    new_capacity = support_capacity(support_shear)
    assert old_capacity["capacity"] == 1
    assert new_capacity["n_plus"] == old_capacity["n_plus"]
    assert new_capacity["n_minus"] == -16
    assert new_capacity["axis_y"] == 16
    assert new_capacity["capacity"] == 0

    # A mark-changing affine swap reverses the ordered E values (-2,3).
    e_chart = {x: (1 + t*z) / t**2, y: t**3 / (1 + t*z)}
    assert (order_t(y.subs(e_chart)), order_t(x.subs(e_chart))) == (3, -2)

    # Conjugating an upper shear by the swap gives a lower shear.
    # Its second coordinate has E order -2N, so this word does not stabilize E.
    n = 2
    lower_y = y + x**n
    assert order_t(lower_y.subs(e_chart)) == -2*n

    print(json.dumps({
        "full_J_example": int(jac),
        "high_shears": [check_high_shear(n) for n in (1, 2, 5)],
        "support_only_capacity_control": {
            "before": old_capacity, "after": new_capacity,
        },
        "swap_E_values": [3, -2],
        "swap_conjugate_lower_shear_E_y_order": -2*n,
        "scope": "finite falsification only; no stabilizer completeness or JC2 claim",
    }, indent=2))


if __name__ == "__main__":
    main()
