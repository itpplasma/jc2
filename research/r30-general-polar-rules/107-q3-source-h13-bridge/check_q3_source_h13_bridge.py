#!/usr/bin/env python3
"""Independent exact controls for the q=3 source/H1--H3 bridge.

The controls are deliberately source-shaped but are not Keller pairs.  They
test which parts of the H1--H3 packet survive affine source translations and
triangular target shears, and separate the packet residual from submersion.
The universal source-to-packet implication is not encoded as a finite test.
"""

from __future__ import annotations

import sympy as sp


x, y, t, Z, W = sp.symbols("x y t Z W")
c, a2, a3 = sp.symbols("c a2 a3")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def jacobian(left: sp.Expr, right: sp.Expr) -> sp.Expr:
    return sp.expand(sp.diff(left, x) * sp.diff(right, y)
                     - sp.diff(left, y) * sp.diff(right, x))


def degree(f: sp.Expr, variable: sp.Symbol) -> int:
    return sp.Poly(sp.expand(f), x, y).degree(variable)


def corner(f: sp.Expr, i: int = 4, j: int = 6) -> sp.Expr:
    return sp.Poly(sp.expand(f), x, y).coeff_monomial(x**i * y**j)


def controls() -> tuple[sp.Expr, sp.Expr, sp.Expr]:
    # H is the q=3 primitive face carrier.  P_leak has constant face prefix
    # and a nonzero first direct row, while P_prefix has a nonconstant prefix.
    H = y**2 * (x**2 * y - 1)
    P_leak = sp.expand(H**2 + 2 * x)
    K = H + y + x * y
    P_prefix = sp.expand(K**2 + K + x)
    P_zero = sp.expand(H**2)
    return P_leak, P_prefix, P_zero


def check_attained_corner_and_translation_invariance() -> None:
    P_leak, _, _ = controls()
    P_drop = sp.expand(P_leak - x**4 * y**6)

    require(degree(P_leak, x) == 4 and degree(P_leak, y) == 6,
            "P rectangle degrees")
    require(corner(P_leak) == 1, "normalized P corner")
    require(degree(P_drop, x) <= 4 and degree(P_drop, y) <= 6,
            "upper rectangle without corner")
    require(corner(P_drop) == 0,
            "upper support does not imply an attained northeast corner")

    # Affine source translations preserve the top bidegree coefficient, so
    # they cannot repair a missing corner.  This is a coefficient identity,
    # not a claim that either control has a mate.
    translated = sp.expand(P_drop.subs({x: x + c, y: y + c},
                                       simultaneous=True))
    require(corner(translated) == 0,
            "source translation cannot create the missing corner")
    translated_attained = sp.expand(P_leak.subs({x: x + c, y: y + c},
                                                simultaneous=True))
    require(corner(translated_attained) == 1,
            "source translation preserves an attained corner")


def check_source_translation_prefix_law() -> None:
    _, P_prefix, _ = controls()
    H = y**2 * (x**2 * y - 1)
    K = H + y + x * y

    # A y-translation preserves the literal rectangle and the leading face,
    # but changes the lower toric rows.  The displayed factor is the exact
    # transformed face carrier, before any formal root truncation.
    K_y = sp.expand(K.subs(y, y + c, simultaneous=True))
    toric_y = sp.cancel(
        t**4 * K_y.subs({x: t * Z, y: t**-2 / Z}, simultaneous=True)
    )
    require(sp.simplify(toric_y.subs(t, 0) - (Z - 1) / Z**2) == 0,
            "y-translation preserves the q=3 leading face")
    z_prefix = 1 + a2 * t**2 + a3 * t**3
    recurrence = sp.series(toric_y.subs(Z, z_prefix), t, 0, 4)
    recurrence = sp.expand(recurrence.removeO())
    require(sp.factor(recurrence.coeff(t, 2)) == a2 + c + 1,
            "translated t^2 prefix recurrence")
    require(sp.factor(recurrence.coeff(t, 3)) == a3 + 1,
            "translated t^3 prefix recurrence")
    # The K=0 approximate branch therefore starts with
    # Z=1-(c+1)t^2-t^3+..., for every c.  The full P_prefix branch has the
    # same coefficients because P_prefix=K+K^2+x and x enters later here.
    require(sp.expand(recurrence.subs({a2: -c - 1, a3: -1})) == 0,
            "translated nonconstant prefix")
    require(degree(P_prefix.subs(y, y + c), x) == 4,
            "translated prefix x degree")
    require(degree(P_prefix.subs(y, y + c), y) == 6,
            "translated prefix y degree")

    # An x-translation is still a polynomial source automorphism and keeps
    # the bidegree, but it is not torus-compatible: its carrier acquires a
    # negative t-order.  Thus source translations do not automatically
    # preserve the literal q=3 chart.
    K_x = sp.expand(K.subs(x, x + c, simultaneous=True))
    toric_x = sp.cancel(
        t**4 * K_x.subs({x: t * Z, y: t**-2 / Z}, simultaneous=True)
    )
    require(sp.simplify(sp.limit(t**2 * toric_x, t, 0) - c**2 / Z**3) == 0,
            "x-translation creates a negative toric order")


def check_lambda_and_submersion_are_separate() -> None:
    P_leak, _, P_zero = controls()
    H = y**2 * (x**2 * y - 1)

    # P_leak has the normalized square face, constant prefix, and a direct
    # scalar 2: exactly t^8 P(tZ,t^-2/Z), followed by Z=1+t^4 W, starts
    # W^2+2t.  It nevertheless has an affine critical point.
    F = sp.cancel(
        t**8 * P_leak.subs({x: t * Z, y: t**-2 / Z}, simultaneous=True)
    )
    terminal = sp.cancel(F.subs(Z, 1 + t**4 * W) / t**8)
    terminal_series = sp.series(terminal, t, 0, 2).removeO().expand()
    require(terminal_series.coeff(t, 0) == W**2,
            "normalized zeroth terminal row")
    require(terminal_series.coeff(t, 1) == 2,
            "nonzero direct residual row")

    critical = sp.groebner(
        [sp.diff(P_leak, x), sp.diff(P_leak, y)], x, y, order="lex"
    )
    remainder = critical.reduce(sp.Integer(1))[1]
    require(remainder != 0, "P_leak critical ideal is proper")
    basis = [sp.expand(poly.as_expr()) for poly in critical.polys]
    require(any(not q.has(x) and sp.Poly(q, y).degree() > 0 for q in basis),
            "P_leak critical ideal is zero-dimensional in y")
    require(any(sp.Poly(q, x, y).degree(x) == 1 for q in basis),
            "P_leak critical ideal supplies a finite x coordinate")

    # The packet's literal first scalar is lambda=b1+d0.  Its zero member is
    # exactly H^2, whose gradient ideal has H as a nonconstant common factor.
    b1, d0 = sp.symbols("b1 d0")
    lam = b1 + d0
    require(lam.subs({b1: 0, d0: 0}) == 0, "packet lambda zero member")
    require(sp.expand(P_zero - H**2) == 0, "lambda-zero packet polynomial")
    gcd_grad = sp.factor(sp.gcd(sp.diff(P_zero, x), sp.diff(P_zero, y)))
    quotient = sp.cancel(gcd_grad / H)
    require(sp.denom(quotient) == 1 and quotient != 0,
            "lambda-zero gradient has the face factor")


def check_target_shear_preservation_boundary() -> None:
    P_leak, _, _ = controls()

    # Q -> Q-beta P^r is a legal target shear: J and the generated algebra
    # are preserved.  It can, however, cancel the northeast Q corner and
    # invalidate the old actual rectangle, so H2/H3 must be re-established.
    beta = sp.Integer(3)
    for r in (1, 2):
        R_drop = x**(4 * r - 1) * y**(6 * r - 1)
        Q = sp.expand(beta * P_leak**r + R_drop)
        Q_new = sp.expand(Q - beta * P_leak**r)
        require(Q_new == R_drop, f"target shear cancellation r={r}")
        require(jacobian(P_leak, Q_new) == jacobian(P_leak, Q),
                f"target shear preserves Jacobian r={r}")
        require(sp.expand(Q - (Q_new + beta * P_leak**r)) == 0,
                f"target shear inverse r={r}")
        require(degree(Q, x) == 4 * r and degree(Q, y) == 6 * r,
                f"even advertised Q rectangle r={r}")
        require(sp.Poly(Q, x, y).coeff_monomial(
                    x**(4 * r) * y**(6 * r)) == beta,
                f"even Q corner r={r}")
        require(degree(Q_new, x) == 4 * r - 1
                and degree(Q_new, y) == 6 * r - 1,
                f"cancelled Q has lower actual degrees r={r}")
        require(sp.Poly(Q_new, x, y).coeff_monomial(
                    x**(4 * r) * y**(6 * r)) == 0,
                f"cancelled Q corner vanishes r={r}")

    # A selected remainder can land on the odd rectangle, but that is extra
    # data, not a consequence of the shear itself.
    r = 2
    R_odd = x**(4 * r - 2) * y**(6 * r - 3)
    Q_odd = sp.expand(beta * P_leak**r + R_odd)
    Q_odd_new = sp.expand(Q_odd - beta * P_leak**r)
    require(degree(Q_odd_new, x) == 2 * (2 * r - 1)
            and degree(Q_odd_new, y) == 3 * (2 * r - 1),
            "selected odd remainder has a fresh odd rectangle")
    require(jacobian(P_leak, Q_odd_new) == jacobian(P_leak, Q_odd),
            "odd target shear preserves Jacobian")

    # Conversely, an arbitrary legal target shear need not preserve an
    # advertised box at all.
    Q_small = x**2 * y**3
    Q_large = sp.expand(Q_small + P_leak**2)
    require(degree(Q_large, x) > 2 and degree(Q_large, y) > 3,
            "target shear can leave a declared Q rectangle")
    require(jacobian(P_leak, Q_large) == jacobian(P_leak, Q_small),
            "large target shear still preserves J")


def main() -> None:
    check_attained_corner_and_translation_invariance()
    print("PASS attained-corner boundary and affine source translation")
    check_source_translation_prefix_law()
    print("PASS source translation prefix law and q=3 chart boundary")
    check_lambda_and_submersion_are_separate()
    print("PASS lambda/residual and submersion are independent conditions")
    check_target_shear_preservation_boundary()
    print("PASS target-shear J/algebra preservation versus H2/H3 support loss")
    print("scope: exact non-Keller controls; no universal source-to-H1--H3 bridge")


if __name__ == "__main__":
    main()
