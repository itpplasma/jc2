"""Finite exact specialization of U_a o L_b o U_c on the four charts.

The proof in result.md gives the all-chart symbolic leading terms. This
independent SymPy replay uses direct substitution at exact rational residues.
It is a calibration, not a full-stabilizer classification.
"""
import json

import sympy as sp

x, y, t, w = sp.symbols("x y t w")
a, b, c = sp.Rational(2), sp.Rational(3), sp.Rational(5)

# U_c: (x+c*y^2,y), then L_b, then U_a.
u = x + c * y**2
v = y + b * u**2
X, Y = u + a * v**2, v


def order_t(expr):
    num, den = sp.fraction(sp.cancel(expr))

    def order(poly):
        terms = sp.Poly(poly, t).terms()
        return min((mon[0] for mon, coeff in terms if coeff != 0),
                   default=10**9)

    return order(num) - order(den)


def check_chart(name, B_chart, marked_i=None):
    sub = {x: B_chart / t**2, y: t**3 / B_chart}
    Xc = sp.cancel(X.subs(sub, simultaneous=True))
    Yc = sp.cancel(Y.subs(sub, simultaneous=True))
    tnew, Bnew = sp.cancel(Xc * Yc), sp.cancel(Xc**3 * Yc**2)
    snew = sp.cancel((Bnew - 1) / tnew)
    row = {
        "ord_t_new": order_t(tnew),
        "ord_B_new": order_t(Bnew),
        "ord_s_new": order_t(snew),
        "lead_t_new": str(sp.limit(tnew * t**12, t, 0)),
        "lead_B_new": str(sp.limit(Bnew * t**32, t, 0)),
        "lead_s_new": str(sp.limit(snew * t**20, t, 0)),
    }
    assert ((row["ord_t_new"], row["ord_B_new"], row["ord_s_new"])
            == (-12, -32, -20))
    if marked_i is not None:
        wnew = sp.cancel((snew - marked_i) / tnew)
        row["ord_w_new"] = order_t(wnew)
        row["lead_w_new"] = str(sp.limit(wnew * t**8, t, 0))
        assert row["ord_w_new"] == -8
    row["chart"] = name
    return row


def main():
    jac = sp.expand(sp.diff(X, x) * sp.diff(Y, y)
                    - sp.diff(X, y) * sp.diff(Y, x))
    assert jac == 1
    rows = [
        check_chart("D0 at B=7", sp.Integer(7)),
        check_chart("E at s=2", 1 + 2 * t),
        check_chart("M0 at w=4", 1 + 4 * t**2, 0),
        check_chart("M1 at w=-1", 1 + t - t**2, 1),
    ]
    print(json.dumps({
        "word": "U_2,2 o L_3,2 o U_5,2 (rightmost applied first)",
        "jacobian": str(jac),
        "charts": rows,
        "scope": "exact rational specialization only",
    }, indent=2))


if __name__ == "__main__":
    main()
