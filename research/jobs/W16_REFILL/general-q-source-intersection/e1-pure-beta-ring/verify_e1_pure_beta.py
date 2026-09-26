#!/usr/bin/env python3
"""Direct exact embedding checks for the q>=3 pure-beta ring theorem."""
import sympy as sp

X, Y, u, c = sp.symbols("X Y u c")


def check_q(q):
    sigma = (-1) ** q
    x_image = u ** (-q)
    y_image = u ** (q + 1) * c - u
    z_source = X * Y**q
    b_source = X * (z_source - sigma)
    z_chart = (u**q * c - 1) ** q
    b_chart = sum(
        sp.binomial(q, j) * (-1) ** (q - j) * u ** (q * (j - 1)) * c**j
        for j in range(1, q + 1)
    )

    sub = {X: x_image, Y: y_image}
    assert sp.expand(z_source.subs(sub, simultaneous=True) - z_chart) == 0
    assert sp.expand(b_source.subs(sub, simultaneous=True) - b_chart) == 0
    assert sp.Poly(y_image**q * b_chart - z_chart * (z_chart - sigma), u, c).is_zero
    assert sp.Poly(y_image, u, c)
    assert sp.Poly(z_chart, u, c)
    assert sp.Poly(b_chart, u, c)

    # Exercise each exact weight class on source polynomials, checking by the
    # actual embedding (X,Y)=(u^-q,u^(q+1)c-u), not by the divisibility rule.
    for m in range(3):
        for a in range(3):
            expr = Y**m * z_source**a
            assert sp.Poly(sp.expand(expr.subs(sub, simultaneous=True)), u, c)
    for k in range(1, 4):
        for a in range(2):
            expr = b_source**k * z_source**a
            assert sp.Poly(sp.expand(expr.subs(sub, simultaneous=True)), u, c)
    for r in range(1, q):
        for k in range(3):
            expr = Y ** (q - r) * b_source ** (k + 1)
            assert sp.Poly(sp.expand(expr.subs(sub, simultaneous=True)), u, c)
    return True


if __name__ == "__main__":
    qs = range(3, 9)
    for q in qs:
        check_q(q)
    print(f"PASS: exact embedding, relation, and all q weight classes for q={list(qs)}")
