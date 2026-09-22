#!/usr/bin/env python3
"""Independent exact controls for the mu=6 nodal-descent packet.

This oracle is deliberately self-contained.  It does not import the author
packet or its scripts.  It checks the three explicit parametrized curves,
their finite double points and tangent determinants, the conductor arithmetic,
and the elementary target-shear descent on the high-degree one-node control.
"""

from __future__ import annotations

import sympy as sp


t, z = sp.symbols("t z")

FAILS: list[str] = []


def check(label: str, condition: bool, detail: str = "") -> None:
    if not condition:
        FAILS.append(f"{label}: {detail}" if detail else label)


def degree(expr: sp.Expr) -> int:
    return int(sp.Poly(sp.expand(expr), t).degree())


def scalar_ratio(a: sp.Expr, b: sp.Expr) -> sp.Expr:
    """Return a/b after asserting that it is independent of t."""

    ratio = sp.cancel(a / b)
    check("constant ratio", not ratio.has(t), f"ratio={ratio}")
    return ratio


def poly_gcd_is_one(a: sp.Expr, b: sp.Expr) -> bool:
    return sp.Poly(sp.expand(a), t).gcd(sp.Poly(sp.expand(b), t)).degree() == 0


def verify_control(
    name: str,
    p: sp.Expr,
    q: sp.Expr,
    expected_pair_factor: sp.Expr,
    expected_nodes: int,
) -> int:
    """Certify the finite ordinary nodes of an even/odd control.

    For p(t)=p(-t), the divided equations have a factor t+z.  We verify that
    the residual factor has resultant one with the second divided equation,
    so every nontrivial double point is exactly the displayed pair (t,-t).
    """

    dp = sp.diff(p, t)
    dq = sp.diff(q, t)
    check(f"{name}: immersion", poly_gcd_is_one(dp, dq), f"gcd={sp.gcd(dp, dq)}")

    A = sp.factor(sp.cancel((p - p.subs(t, z)) / (t - z)))
    B = sp.factor(sp.cancel((q - q.subs(t, z)) / (t - z)))
    check(f"{name}: p even factor", sp.rem(A, t + z, z) == 0)
    residual = sp.factor(sp.cancel(A / (t + z)))
    residual_resultant = sp.factor(sp.resultant(residual, B, z))
    check(
        f"{name}: no other double-point branch",
        residual_resultant == 1,
        f"resultant={residual_resultant}",
    )

    pair_factor = sp.factor(B.subs(z, -t))
    check(
        f"{name}: pair factor",
        sp.factor(pair_factor / expected_pair_factor).has(t) is False,
        f"actual={pair_factor}, expected={expected_pair_factor}",
    )
    pair_factor = sp.factor(expected_pair_factor)
    check(
        f"{name}: pair factor squarefree",
        poly_gcd_is_one(pair_factor, sp.diff(pair_factor, t)),
    )
    check(f"{name}: no cusp at paired roots", sp.rem(pair_factor, t, domain=sp.QQ) != 0)

    tangent_det = sp.factor(
        dp * dq.subs(t, -t) - dp.subs(t, -t) * dq
    )
    check(
        f"{name}: ordinary paired nodes",
        poly_gcd_is_one(tangent_det, pair_factor),
        f"det={tangent_det}",
    )
    check(
        f"{name}: node count",
        degree(pair_factor) % 2 == 0 and degree(pair_factor) // 2 == expected_nodes,
        f"factor degree={degree(pair_factor)}",
    )
    return degree(pair_factor) // 2


def conductor_data(m: int, n: int, delta_fin: int) -> tuple[int, int, int, int]:
    """Return d, c_infinity, AM upper bound, and the base inequality LHS."""

    d = sp.gcd(m, n)
    d = int(d)
    nprime = n - m
    c_inf = (n - 1) * (n - 2) - 2 * delta_fin
    # Corollary 6.5 subtracts (n/d-1)*(n-n')=(n/d-1)*m.
    upper = (n - 1) ** 2 - (n // d - 1) * m
    lhs = (n // d - 1) * m
    return d, c_inf, upper, lhs


def assert_conductor_case(
    label: str,
    m: int,
    n: int,
    delta_fin: int,
    *,
    allowed: bool,
    strict_non_coprime: bool = False,
) -> None:
    d, c_inf, upper, lhs = conductor_data(m, n, delta_fin)
    base_ok = c_inf <= upper
    strict_ok = c_inf < upper if d > 1 else base_ok
    check(
        f"{label}: conductor arithmetic",
        base_ok is allowed,
        f"d={d}, c_inf={c_inf}, upper={upper}, lhs={lhs}",
    )
    if strict_non_coprime and d > 1:
        check(
            f"{label}: strict gcd>1 arithmetic",
            strict_ok is allowed,
            f"d={d}, c_inf={c_inf}, upper={upper}",
        )


def degree_descent(p: sp.Expr, q: sp.Expr) -> tuple[tuple[int, int], list[tuple[str, tuple[int, int]]]]:
    """Perform the permitted linear/triangular target shears exactly."""

    steps: list[tuple[str, tuple[int, int]]] = []
    for _ in range(20):
        mp, mq = degree(p), degree(q)
        if mp > mq:
            p, q = q, p
            mp, mq = mq, mp
            steps.append(("swap", (mp, mq)))
        if mp == mq:
            lam = sp.LC(sp.Poly(q, t)) / sp.LC(sp.Poly(p, t))
            q = sp.expand(q - lam * p)
            steps.append(("equal-degree shear", (degree(p), degree(q))))
            continue
        if mq % mp != 0:
            return (mp, mq), steps
        k = mq // mp
        coeff = sp.LC(sp.Poly(q, t)) / sp.LC(sp.Poly(p, t)) ** k
        q = sp.expand(q - coeff * p**k)
        steps.append((f"triangular shear k={k}", (degree(p), degree(q))))
    raise AssertionError("descent did not terminate")


def main() -> None:
    # Positive high-degree one-node control and its exact target descent.
    u = t**2
    v = t**3 - t
    high_x = sp.expand(u + v**2)
    high_y = sp.expand(v + high_x**2)
    check("high-degree control degrees", (degree(high_x), degree(high_y)) == (6, 12))
    check("high-degree inverse first shear", sp.expand(high_y - high_x**2) == v)
    check("high-degree inverse second shear", sp.expand(high_x - v**2) == u)
    final_pair, descent_steps = degree_descent(high_x, high_y)
    check("high-degree control descends to (2,3)", final_pair == (2, 3), str(descent_steps))
    one_nodes = verify_control(
        "one-node positive control", u, v, (t - 1) * (t + 1), 1
    )
    check("one-node positive node count", one_nodes == 1)

    # Two-node control requested by the extension.
    two_p = t**2
    two_q = t * (t**2 - 1) * (t**2 - 2)
    two_nodes = verify_control(
        "two-node control", two_p, two_q, (t - 1) * (t + 1) * (t**2 - 2), 2
    )
    check("two-node control degrees", (degree(two_p), degree(two_q)) == (2, 5))
    check("two-node node count", two_nodes == 2)

    # The four-node (6,9) hostile control, reconstructed directly.
    four_p = t**6 - 2 * t**2
    four_q = 2 * t**9 + t**6 - 6 * t**5 - 2 * t**2 + 3 * t
    four_factor = 2 * t**8 - 6 * t**4 + 3
    four_nodes = verify_control("four-node hostile control", four_p, four_q, four_factor, 4)
    check("four-node hostile degrees", (degree(four_p), degree(four_q)) == (6, 9))
    check("four-node node count", four_nodes == 4)

    # Conductor/AM controls.  c_inf=(n-1)(n-2)-2D is independently computed
    # from the plane arithmetic genus and the certified finite node count.
    assert_conductor_case(
        "one-node (6,12) positive", 6, 12, one_nodes, allowed=True
    )
    assert_conductor_case(
        "one-node (6,9) mutation", 6, 9, 1, allowed=False
    )
    assert_conductor_case(
        "two-node (2,5) positive", 2, 5, two_nodes, allowed=True, strict_non_coprime=True
    )
    d_fake, c_fake, upper_fake, lhs_fake = conductor_data(6, 9, 2)
    check(
        "two-node (6,9) dropped-strictness mutation is equality",
        (d_fake, c_fake, upper_fake, lhs_fake) == (3, 52, 52, 12),
        f"got={(d_fake, c_fake, upper_fake, lhs_fake)}",
    )
    check(
        "two-node (6,9) strict gcd>1 mutation fails",
        c_fake >= upper_fake,
        f"c_inf={c_fake}, upper={upper_fake}",
    )
    assert_conductor_case(
        "four-node (6,9) hostile", 6, 9, four_nodes, allowed=True, strict_non_coprime=True
    )

    # Terminal-pair arithmetic for D=2: only (2,3), (2,5), (4,6).
    terminals: list[tuple[int, int]] = []
    for d in range(1, 8):
        for a in range(2, 12):
            for b in range(a + 1, 16):
                if sp.gcd(a, b) != 1:
                    continue
                m, n = d * a, d * b
                semigroup_lhs = d * (a * b - a - b)
                if semigroup_lhs <= 3 and (d == 1 or semigroup_lhs <= 2):
                    terminals.append((m, n))
    check(
        "two-node strict terminal list",
        sorted(set(terminals)) == [(2, 3), (2, 5), (4, 6)],
        f"got={sorted(set(terminals))}",
    )
    check(
        "two-node terminal projection bound",
        terminals and max(min(m, n) for m, n in terminals) <= 4,
    )

    print("FAILS", len(FAILS), FAILS)
    if FAILS:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
