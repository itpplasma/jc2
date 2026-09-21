#!/usr/bin/env python3
"""Independent exact controls for the rank-zero/rank-one packet.

This file deliberately reconstructs the finite arithmetic from the displayed
claims.  It does not import the packet checker or any packet implementation.
It is not a verifier for the topological source adapter.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb, gcd


MUTATIONS = (
    "local-exponent",
    "delta-factor",
    "omit-contact",
    "boundary-count",
    "cap-sign",
    "discard-exception",
    "erase-integrality",
    "rank-zero-as-one",
    "wrong-normal-index",
    "central-subset",
)


class OracleFailure(AssertionError):
    pass


CHECKS = 0


def check(condition: bool, message: str) -> None:
    global CHECKS
    CHECKS += 1
    if not condition:
        raise OracleFailure(message)


def semigroup_delta(m: int, n: int) -> int:
    """Count gaps of <m,n> below its known conductor."""
    conductor = (m - 1) * (n - 1)
    represented = set()
    for a in range(conductor // m + 2):
        for b in range(conductor // n + 2):
            value = a * m + b * n
            if value < conductor:
                represented.add(value)
    return sum(value not in represented for value in range(conductor))


def integral_leading_coefficient(m: int, e: int) -> Fraction:
    return sum(
        (Fraction((-1) ** j * comb(e - 1, j), m * j + 1)
         for j in range(e)),
        Fraction(0),
    )


def local_controls(mutation: str | None) -> None:
    for m in range(1, 11):
        for e in range(2, 13):
            n = m * (e - 1) + 1
            displayed_n = n + m if mutation == "local-exponent" else n
            expected_delta = (
                m * (m - 1) * e // 2
                if mutation == "delta-factor"
                else m * (m - 1) * (e - 1) // 2
            )
            check(displayed_n == n, "integrated rank-one exponent")
            coefficient = integral_leading_coefficient(m, e)
            beta_product = Fraction(1)
            for j in range(1, e):
                beta_product *= Fraction(m * j, m * j + 1)
            check(coefficient == beta_product and coefficient > 0,
                  "nonzero integrated leading coefficient")
            check(gcd(m, n) == 1, "primitive local exponents")
            check(semigroup_delta(m, n) == expected_delta,
                  "branch delta against exact semigroup gaps")
            determinant_order = sum((i * n) // m for i in range(m))
            check(determinant_order == m * (m - 1) * (e - 1) // 2,
                  "DVR determinant order")
            check(m * (e - 1) - n + 1 == 0,
                  "local source-index surplus")

    for contact in range(1, 21):
        delta = 0 if mutation == "omit-contact" else contact
        check(delta == len(range(contact)), "smooth-branch contact length")


def filling_identity(r: int, s: int, mu: int, e: int,
                     cones: tuple[int, ...], mutation: str | None) -> None:
    length = r + s
    a = Fraction(length - 1, e)
    boundary = (e if mutation == "boundary-count" else mu - e) + 1
    sign = 1 if mutation == "cap-sign" else -1
    e_fill = Fraction(mu, r * s) + sign / a
    orbifold_lhs = Fraction(2 - boundary - len(cones))
    orbifold_lhs += sum((Fraction(1, c) for c in cones), Fraction(0))
    orbifold_rhs = mu * (Fraction(1, r) + Fraction(1, s) - 1)
    check(orbifold_lhs == orbifold_rhs, "orbifold covering Euler equation")
    degree_free = Fraction(1 - len(cones))
    degree_free += sum((Fraction(1, c) for c in cones), Fraction(0))
    degree_free -= Fraction(1, 1) / a
    check(length * e_fill == degree_free, "degree-free signed cap identity")
    determinant = a * abs(e_fill)
    for c in cones:
        determinant *= c
    check(determinant == 1, "integral Seifert determinant")


def end_controls(mutation: str | None) -> None:
    # Both cone-origin placements, with all parameters in a finite exact box.
    exceptional = []
    cross_rows = same_rows = 0
    for A in range(2, 31):
        for B in range(A + 1, 36):
            if gcd(A, B) != 1:
                continue

            r0, s0 = A * (B - 1), B * (A - 1)
            r, s = sorted((r0, s0))
            mu = (A - 1) * (B - 1) * (A * B - 1)
            e = r + s - 1
            filling_identity(r, s, mu, e, (A, B), mutation)
            t = 2 * mu - r * s - r - s - 1
            formula = ((A * B - 2) * (A - 1) * (B - 1)
                       - (2 * A * B - A - B) - 1)
            check(t == formula, "one-lift placement subtraction")
            if {A, B} == {2, 3}:
                expected_zero = t == 0
                if mutation == "discard-exception":
                    expected_zero = False
                check(expected_zero, "retain the unique equality exception")
                excess = Fraction(mu - e - 1, e - 1)
                integral = excess.denominator == 1
                if mutation == "erase-integrality":
                    integral = True
                check(not integral, "integer intrinsic excess at exception")
                exceptional.append((r, s, mu, e))
            else:
                check(t > 0, "one-lift genus contradiction")
            cross_rows += 1

            R, S = A * B, A * B - A - B
            if S < 2:
                continue
            r, s = sorted((R, S))
            mu = S * (A * B - 1)
            e = r + s - 1
            filling_identity(r, s, mu, e, (A, B), mutation)
            t = 2 * mu - r * s - r - s - 1
            check(t == (A * B - 3) * S - A * B - 1,
                  "same-cone placement subtraction")
            check(t > 0, "same-cone genus contradiction")
            same_rows += 1

    check(exceptional == [(3, 4, 10, 6)],
          "the sole all-parameter equality exception")


def poly_add(*terms: dict[tuple[int, int], Fraction]) -> dict[tuple[int, int], Fraction]:
    result: dict[tuple[int, int], Fraction] = {}
    for term in terms:
        for monomial, coefficient in term.items():
            result[monomial] = result.get(monomial, Fraction(0)) + coefficient
    return {m: c for m, c in result.items() if c}


def poly_scale(term: dict[tuple[int, int], Fraction], scalar: Fraction) -> dict[tuple[int, int], Fraction]:
    return {m: scalar * c for m, c in term.items() if scalar * c}


def poly_mul(left: dict[tuple[int, int], Fraction],
             right: dict[tuple[int, int], Fraction]) -> dict[tuple[int, int], Fraction]:
    result: dict[tuple[int, int], Fraction] = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            monomial = (i + k, j + l)
            result[monomial] = result.get(monomial, Fraction(0)) + a * b
    return {m: c for m, c in result.items() if c}


def poly_derivative(term: dict[tuple[int, int], Fraction], coordinate: int) -> dict[tuple[int, int], Fraction]:
    result: dict[tuple[int, int], Fraction] = {}
    for monomial, coefficient in term.items():
        power = monomial[coordinate]
        if power:
            reduced = list(monomial)
            reduced[coordinate] -= 1
            result[tuple(reduced)] = coefficient * power
    return result


def jacobian(p: dict[tuple[int, int], Fraction],
             q: dict[tuple[int, int], Fraction]) -> dict[tuple[int, int], Fraction]:
    return poly_add(
        poly_mul(poly_derivative(p, 0), poly_derivative(q, 1)),
        poly_scale(poly_mul(poly_derivative(p, 1), poly_derivative(q, 0)), Fraction(-1)),
    )


def rank_zero_controls(mutation: str | None) -> None:
    for k in range(2, 16):
        x2 = {(2, 0): Fraction(1)}
        x3 = {(3, 0): Fraction(1)}
        yk = {(0, k): Fraction(1)}
        p = poly_add(x2, yk)
        q = poly_add(x3, {(1, k): Fraction(3, 2)})
        expected_power = k - 1 if mutation == "wrong-normal-index" else 2 * k - 1
        check(jacobian(p, q) == {(0, expected_power): Fraction(-3 * k, 2)},
              "rank-zero control Jacobian and normal index")
        check(all(poly_derivative(f, coordinate).get((0, 0), 0) == 0
                  for f in (p, q) for coordinate in (0, 1)),
              "rank-zero differential at the origin")
        # The two monic relations obtained by elimination.
        check(poly_add(x3, poly_scale(poly_mul(p, {(1, 0): Fraction(1)}), Fraction(-3)),
                       poly_scale(q, Fraction(2))) == {},
              "monic cubic elimination relation")
        check(poly_add(yk, poly_scale(p, Fraction(-1)), x2) == {},
              "monic kth-power elimination relation")
        fibre_length = 1 if mutation == "rank-zero-as-one" else 3 * k
        check(fibre_length == len([(i, j) for i in range(3) for j in range(k)]),
              "local fibre length 3k")
        check(2 * (2 * k - 1) - fibre_length + 1 == k - 1 > 0,
              "positive rank-zero local surplus")
        check(semigroup_delta(2, 3) == 1, "cusp image delta")


def central_controls(mutation: str | None) -> None:
    # A central permutation is semiregular in a transitive action, but it
    # does not preserve an arbitrary selected subset unless actual geometry
    # supplies invariance.
    cycle = tuple((i + 1) % 4 for i in range(4))
    chosen = {0}
    invariant = {cycle[i] for i in chosen} == chosen
    if mutation == "central-subset":
        invariant = True
    check(not invariant, "centrality alone does not preserve a selected subset")
    for order in range(2, 13):
        for cycles in range(1, 6):
            universe = order * cycles
            for kept in range(cycles + 1):
                check((kept * order) % order == 0,
                      "invariant semiregular subset divisibility")
                check(universe % order == 0,
                      "semiregular orbit divisibility")


def run(mutation: str | None) -> dict[str, int | str]:
    global CHECKS
    CHECKS = 0
    central_controls(mutation)
    local_controls(mutation)
    end_controls(mutation)
    rank_zero_controls(mutation)
    return {"status": "PASS", "checks": CHECKS,
            "mutation": mutation or "none"}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mutate", choices=MUTATIONS)
    args = parser.parse_args()
    print(run(args.mutate))


if __name__ == "__main__":
    main()
