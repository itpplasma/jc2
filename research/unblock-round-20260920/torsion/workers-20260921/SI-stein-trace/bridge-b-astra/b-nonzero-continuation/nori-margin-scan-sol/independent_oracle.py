#!/usr/bin/env python3
"""Independent integer oracle for the two-block multiplicity formulas."""

from math import gcd


def division_block(a: int, b: int, scale: int) -> list[int]:
    """Quotient-form Euclidean list (independent of subtractive implementation)."""
    out = []
    while b:
        q, rem = divmod(a, b)
        out.extend([scale * b] * q)
        a, b = b, rem
    return out


def sequence(m: int, r: int, s: int, beta: int) -> list[int]:
    delta = m * s - beta
    # division_block starts with larger entry; its last quotient includes the
    # final equal-order blowup exactly once.
    return division_block(s, s - r, m) + division_block(delta, m, 1)


def main() -> None:
    count = 0
    digest = 0
    for m in range(2, 13):
        for r in range(2, 18):
            for s in range(r + 1, 23):
                if gcd(r, s) != 1:
                    continue
                for beta in range(-75, m * s):
                    if gcd(m, beta) != 1 or m * s * (r - 1) + beta <= 0:
                        continue
                    seq = sequence(m, r, s, beta)
                    linear = 3*m*s - m*r - beta - 1
                    square = m*m*s*(s-r) + m*(m*s-beta)
                    assert sum(seq) == linear
                    assert sum(x*x for x in seq) == square
                    digest = (digest * 1000003 + sum((i + 1) * x for i, x in enumerate(seq))) % 1000000007
                    count += 1
    assert sequence(4, 3, 4, -9) == [4] * 10 + [1] * 4
    assert sequence(2, 2, 3, 1) == [2] * 5 + [1] * 2
    print(f"PASS independent quotient-Euclid oracle: rows={count}, digest={digest}")


if __name__ == "__main__":
    main()
