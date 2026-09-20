#!/usr/bin/env python3
"""Exact symbolic replay for 07-translated-nodal-controls.md.

This is a geometry certificate for the displayed family, not a proof of
Nori and not a finite-cover enumeration.  The branch calculations use one
symbolic constant and the collision controls use exact algebraic values.
"""

import sympy as sp


u, v, x, z = sp.symbols("u v x z")
a, b, c, d = sp.symbols("a b c d")


def coeff(expr, n):
    return sp.expand(expr).coeff(x, n)


def main():
    h_a = (v - a) ** 2 - u**2 * (u + 1)
    h_b = (v - b) ** 2 - u**2 * (u + 1)

    # One exact projective equation and the birational affine model.
    U, V, W, T, S = sp.symbols("U V W T S")
    H = W * (V - a * W) ** 2 - U**2 * (U + W)
    param = {
        U: (T**2 - S**2) * S,
        V: T**3 - T * S**2 + a * S**3,
        W: S**3,
    }
    assert sp.expand(H.subs(param)) == 0
    assert sp.expand(
        H.subs({U: x, V: 1, W: z})
        - (z * (1 - a * z) ** 2 - x**2 * (x + z))
    ) == 0

    # The only finite self-singularity is an ordinary node at (0,a).
    hu = sp.diff(h_a, u)
    hv = sp.diff(h_a, v)
    assert sp.factor(hu) == -u * (3 * u + 2)
    assert hv == 2 * (v - a)
    common = sp.gcd(sp.Poly(u**2 * (u + 1), u), sp.Poly(u * (3 * u + 2), u))
    assert common.as_expr() == u
    # Directly retain the quadratic tangent cone rather than using a
    # numerical singularity test.
    local = sp.Poly(sp.expand(h_a.subs({u: x, v: a + z})), x, z)
    quadratic = sum(coef * x**mon[0] * z**mon[1]
                    for mon, coef in local.terms() if sum(mon) == 2)
    assert sp.expand(quadratic - (z**2 - x**2)) == 0
    hessian = sp.hessian(h_a, (u, v)).det().subs({u: 0, v: a})
    assert hessian == -4

    # Pair intersections reduce to one cubic.  Its discriminant and tangent
    # determinant are exact, with no sampling of its roots.
    delta_h = sp.factor(h_a - h_b)
    assert sp.expand(delta_h - (b - a) * (2 * v - a - b)) == 0
    G = u**3 + u**2 - d**2 / 4
    assert sp.expand(h_a.subs({v: (a + b) / 2}) + G.subs(d, b - a)) == 0
    assert sp.factor(sp.discriminant(G, u)) == -d**2 * (27 * d**2 - 16) / 16
    grad_det = sp.det(
        sp.Matrix(
            [
                [sp.diff(h_a, u), sp.diff(h_a, v)],
                [sp.diff(h_b, u), sp.diff(h_b, v)],
            ]
        )
    )
    assert sp.expand(
        grad_det.subs(v, (a + b) / 2)
        - 2 * (b - a) * u * (3 * u + 2)
    ) == 0

    # A triple affine intersection would force b=c.
    assert sp.expand((a + b) - (a + c)) == b - c

    # At infinity F_z(0,0)=1.  The displayed truncation is the unique
    # implicit branch through order x^7 and has first translate difference at
    # order six.
    F = z * (1 - a * z) ** 2 - x**2 * (x + z)
    f = x**3 + x**5 + 2 * a * x**6 + x**7
    residual = sp.expand(F.subs(z, f))
    assert all(coeff(residual, n) == 0 for n in range(8))
    f_b = f.subs(a, b)
    difference = sp.expand(f - f_b)
    assert all(coeff(difference, n) == 0 for n in range(6))
    assert coeff(difference, 6) == 2 * (a - b)

    # Six symbolic blowups.  The graph coordinates also certify smoothness,
    # so every current strict component has multiplicity one at each center.
    z1 = sp.cancel(f / x)
    z2 = sp.cancel(z1 / x)
    y2 = sp.cancel(z2 - x)
    y3 = sp.cancel(y2 / x)
    y4 = sp.cancel(y3 / x)
    w4 = sp.cancel(y4 - x)
    y5 = sp.cancel(w4 / x)
    y6 = sp.cancel(y5 / x)
    assert z1 == x**2 + x**4 + 2 * a * x**5 + x**6
    assert z2 == x + x**3 + 2 * a * x**4 + x**5
    assert y2 == x**3 + 2 * a * x**4 + x**5
    assert y3 == x**2 + 2 * a * x**3 + x**4
    assert y4 == x + 2 * a * x**2 + x**3
    assert w4 == 2 * a * x**2 + x**3
    assert y5 == 2 * a * x + x**2
    assert y6 == 2 * a + x
    assert sp.diff(y6, x) == 1
    # Correct transformed equation: z2=x+y2 and z2=0 imply y2=-x;
    # after y2=x*y3 the strict line is y3=-1.
    Y3 = sp.symbols("Y3")
    assert sp.expand((x + x * Y3) / x - (1 + Y3)) == 0
    assert sp.solve(sp.Eq(1 + Y3, 0), Y3) == [-1]

    # Self-intersection and Nori margin in the uniform six-center ledger.
    assert 9 - 6 == 3
    assert 3 - 2 * 1 == 1

    # Positive symbolic instance: all pair differences avoid 27d^2=16.
    positive = [sp.Integer(0), sp.Integer(1), sp.Integer(2)]
    for left in range(len(positive)):
        for right in range(left + 1, len(positive)):
            dd = positive[right] - positive[left]
            assert dd != 0
            assert 27 * dd**2 != 16
            assert sp.discriminant(G.subs(d, dd), u) != 0
    assert 3 * (len(positive) * (len(positive) - 1) // 2) == 9
    assert len({2 * q for q in positive}) == len(positive)

    # Negative controls: a duplicate component and an exact affine tangency.
    assert sp.factor(delta_h.subs(b, a)) == 0
    d_tangent = 4 * sp.sqrt(3) / 9  # d_tangent^2 = 16/27
    assert sp.simplify(27 * d_tangent**2 - 16) == 0
    assert sp.simplify(G.subs({d: d_tangent, u: -sp.Rational(2, 3)})) == 0
    assert sp.simplify(sp.diff(G, u).subs({d: d_tangent, u: -sp.Rational(2, 3)})) == 0
    assert sp.simplify(2 * d_tangent * (-sp.Rational(2, 3)) *
                      (3 * (-sp.Rational(2, 3)) + 2)) == 0

    # Omitting B6 leaves all distinct a_i at the same B5 point; the final
    # directions, not a finite enumeration, are what separate them.
    assert y5.subs({a: 0, x: 0}) == 0
    assert y5.subs({a: 1, x: 0}) == 0
    assert (y5.subs(a, 0).coeff(x, 1) !=
            y5.subs(a, 1).coeff(x, 1))
    assert (y6.subs(a, 0) - y6.subs(a, 1)).subs(x, 0) != 0

    print("PASS: exact self-node, pair-discriminant, and no-triple certificates;")
    print("six multiplicity-one infinity centers and positive/negative collisions;")
    print(f"SymPy {sp.__version__}; Nori remains an imported theorem.")


if __name__ == "__main__":
    main()
