"""Exact replay for the source-width obstruction and collision witness."""

from __future__ import annotations

import sympy as sp


def width(p: int, beta: int, h: int, b: int, n: int) -> int:
    return (p - h) * n - (b * n) // beta


def check_width_steps() -> None:
    for p in range(3, 21):
        for beta in range(2, 13):
            for h in range(1, p - 1):
                for b in range(beta):
                    steps = {width(p, beta, h, b, n + 1) - width(p, beta, h, b, n) for n in range(80)}
                    assert steps <= {p - h, p - h - 1}
                    assert sum(steps) > 0
                    q = 2 * p + beta
                    n = next(n for n in range(1, 500) if width(p, beta, h, b, n) > q)
                    assert 1 <= width(p, beta, h, b, n) - q <= p - 1


def check_isolated_coefficient() -> None:
    coeff = sp.binomial(sp.Rational(7, 4), 6)
    assert coeff == sp.Rational(273, 65536)
    c2 = sp.symbols("c2")
    assert sp.factor(coeff * c2**6) == sp.Rational(273, 65536) * c2**6
    assert width(4, 3, 2, 2, 6) == 8


def check_collision() -> None:
    a7, a3, c0, c1 = sp.symbols("a7 a3 c0 c1")
    collision = -sp.Rational(7, 128) * a7 * c1**3 + sp.Rational(3, 4) * a3 * c0
    assert sp.expand(collision.subs({a7: 1, a3: sp.Rational(7, 96), c0: 1, c1: 1})) == 0
    U, x, w = sp.symbols("U x w")
    poly = U**4 + x**2 * w**2 * U**2 + x**7 * sp.Rational(1, 4)
    assert sp.expand(poly.subs({x: 1, w: 1}) - (U**2 + sp.Rational(1, 2)) ** 2) == 0


def main() -> None:
    check_width_steps()
    check_isolated_coefficient()
    check_collision()
    print("source-width isolated-carrier obstruction: exact replay passed")
    print("width first-crossing rows lie in 1..p-1; linked collision and discriminant retained")
    print("scope: isolated fibres only; universal linked-cancellation theorem remains open")


if __name__ == "__main__":
    main()
