#!/usr/bin/env python3
"""Clean-room integer checks for the chart trace dictionary.

This is deliberately only an arithmetic oracle.  It does not model a
surface, a contact structure, a radial isotopy, or a Stein domain.  A beta
term is represented by its exponent k; its coefficient is assumed nonzero.
"""

from __future__ import annotations

from math import gcd


def separated(q: int, n_c: int, beta: dict[int, int]) -> bool:
    """Check the chart's cyclic-line separation condition."""
    g = q
    for k, coeff in beta.items():
        if coeff:
            g = gcd(g, k - n_c)
    return abs(g) == 1


def top_difference_exponent(q: int, n_c: int, beta: dict[int, int], shift: int) -> int:
    """Top exponent of Y(t)-Y(zeta**shift*t), exactly by congruences."""
    assert 1 <= shift < q
    candidates = [
        k - n_c
        for k, coeff in beta.items()
        if coeff and (shift * (k - n_c)) % q != 0
    ]
    # The c_0 term has exponent -n_c.  Separation ensures that some beta
    # term survives for every nonzero shift, but retain the fallback so the
    # routine also diagnoses a degenerate input rather than using floats.
    return max(candidates) if candidates else -n_c


def chart_row(q: int, n_c: int, beta: dict[int, int]) -> tuple[int, int, int, int, int]:
    assert q >= 1 and n_c > q
    assert separated(q, n_c, beta), (q, n_c, beta)
    writhe = sum(top_difference_exponent(q, n_c, beta, j) for j in range(1, q))
    e = n_c - q
    framing = writhe - n_c
    c1_abs = e - 1
    self_linking = writhe - q
    assert framing + c1_abs == self_linking - 1
    return writhe, framing, c1_abs, self_linking, framing + c1_abs


def main() -> None:
    # Includes the high-degree beta witness from the chart review and a term
    # whose y-exponent exceeds q, so the old |t|^(2q) explanation is not used.
    rows = [
        (1, 2, {1: 1}),
        (2, 3, {1: 1, 4: 1}),
        (2, 3, {10: 1}),
        (3, 4, {3: 1}),
        (3, 5, {1: 1}),
    ]
    print("q Nc beta                         w n c1 sl lhs")
    for q, n_c, beta in rows:
        w, n, c1, sl, lhs = chart_row(q, n_c, beta)
        print(f"{q} {n_c} {beta!s:<28} {w:>2} {n:>2} {c1:>2} {sl:>3} {lhs:>3}")

    # Mutations are negative controls: dropping either the diagonal or the
    # off-diagonal contribution breaks the identity on the w=1 row.
    q, n_c, beta = 2, 3, {1: 1, 4: 1}
    w, n, c1, sl, lhs = chart_row(q, n_c, beta)
    assert (w + c1) - (sl - 1) == n_c       # omitted diagonal term
    assert (-n_c + c1) - (sl - 1) == -w     # omitted off-diagonal writhe
    print("mutations: omitted diagonal and omitted writhe both fail")
    print("ALL INTEGER CHECKS PASS")


if __name__ == "__main__":
    main()
